/* AI WORKS プロンプトライブラリ Web アプリ（単一コードベース・多言語）
 * データ: window.AIW（scripts/build_content.py が言語ごとに生成）
 * 状態: localStorage（お気に入り・進捗・フィードバック・利用ログ）。サーバー不要、AI API 呼び出しなし。
 */
(function () {
  "use strict";
  const D = window.AIW;
  const LANG = D.lang;
  const UI = {
    ja: {
      brand: "AI WORKS", tagline: "AIの知識がなくても、コピペで実務が終わる。", home: "ホーム", prompts: "プロンプト", course: "28日講座",
      samples: "サンプルファイル", favorites: "お気に入り", progress: "学習進捗", feedback: "ご意見", search: "キーワードで検索（例：銀行、メール、要約）",
      job: "職種", task: "業務", level: "難易度", all: "すべて", copy: "コピー", copied: "コピーしました", build: "プロンプトを作る",
      form: "フォームで作る（レベル2）", full: "完成プロンプト（レベル1）", input_ex: "入力例", output_ex: "出力例", verify: "出力の検証方法",
      cautions: "注意事項", needs: "必要な入力", ai: "対応AI", plan: "必要な契約プラン", fav_add: "☆ お気に入り", fav_on: "★ お気に入り済み",
      free: "無料", paid: "有料", locked: "この教材は有料コンテンツです（現在は販売開始前のため購入できません）。", locked_prompt: "このプロンプトは有料版に収録されています（現在は販売開始前のため購入できません）。", lesson: "教材",
      done: "完了にする", undone: "未完了に戻す", completed: "完了", steps: "操作手順", checklist: "検証チェックリスト", mistakes: "よくある失敗と直し方",
      advanced: "応用プロンプト", quiz: "理解度テスト", answer: "答え合わせ", correct: "正解", wrong: "不正解", video: "解説動画", short: "ショート動画",
      before: "使う前", after: "使った後", deliverable: "完成する成果物", tools: "必要なAIツール", glossary: "用語の説明", keypoints: "ポイント",
      fillreq: "必須項目を入力してください", version: "バージョン", verified: "最終検証日", status: "検証状況", fb_ph: "使いにくい点・ほしいプロンプトなど",
      send: "送信", fb_saved: "ありがとうございます。この端末に保存しました（送信機能は販売開始時に接続します）。", nofav: "まだお気に入りはありません。",
      demo_note: "画面・データはすべて架空のデモです。", difficulty: ["", "かんたん", "ふつう", "応用"], region: "地域依存度",
      not_ready: "この言語版は現地の専門家による確認待ちのため、参考用として表示しています。", recover: "困ったときは", privacy: "入力してはいけない情報",
      lang_label: "言語", min: "分", day: "Day", buy: "購入（準備中）", openlp: "商品案内を見る", sample_dl: "ダウンロード", noresult: "該当するプロンプトがありません。",
      data_title: "データの扱い", consent: "利用状況の匿名集計に協力する（件数のみ。検索語・ご意見の本文・端末IDは含みません）",
      not_connected: "現在は送信先が未接続のため、どの情報も外部へ送信されません（この端末にだけ保存されます）。", connected: "同意した場合だけ、1日1回、下の内容を送信します。",
      preview: "送信される内容を見る", fb_share: "このご意見を匿名で送る（メールアドレス・電話番号・URL・長い数字は自動で伏せ字になります）", fb_noid: "お名前・会社名・顧客情報は書かないでください。"
    },
    en: {
      brand: "AI WORKS", tagline: "No AI expertise needed. Copy, paste, get the work done.", home: "Home", prompts: "Prompts", course: "28-day course",
      samples: "Sample files", favorites: "Favorites", progress: "Progress", feedback: "Feedback", search: "Search (e.g. bank, email, summary)",
      job: "Role", task: "Task", level: "Level", all: "All", copy: "Copy", copied: "Copied", build: "Build prompt",
      form: "Fill in a form (Level 2)", full: "Ready-made prompt (Level 1)", input_ex: "Example input", output_ex: "Example output", verify: "How to check the output",
      cautions: "Cautions", needs: "What you need", ai: "Works with", plan: "Plan needed", fav_add: "☆ Favorite", fav_on: "★ Favorited",
      free: "Free", paid: "Paid", locked: "This lesson is paid content (not on sale yet).", locked_prompt: "This prompt is included in the paid edition (not on sale yet).", lesson: "Lesson",
      done: "Mark as done", undone: "Mark as not done", completed: "Done", steps: "Step by step", checklist: "Output checklist", mistakes: "Common mistakes and fixes",
      advanced: "Advanced prompts", quiz: "Quick quiz", answer: "Check answers", correct: "Correct", wrong: "Not quite", video: "Explainer video", short: "Short video",
      before: "Before", after: "After", deliverable: "What you'll make", tools: "AI tools needed", glossary: "Key terms", keypoints: "Key points",
      fillreq: "Please fill in the required fields", version: "Version", verified: "Last checked", status: "Check status", fb_ph: "What was hard to use? Which prompts do you want?",
      send: "Send", fb_saved: "Thank you. Saved on this device (sending will be connected at launch).", nofav: "No favorites yet.",
      demo_note: "All screens and data are fictional demos.", difficulty: ["", "Easy", "Medium", "Advanced"], region: "Depends on local rules",
      not_ready: "This language version is waiting for review by a local expert and is shown for reference only.", recover: "If something goes wrong", privacy: "Never enter",
      lang_label: "Language", min: "min", day: "Day", buy: "Buy (coming soon)", openlp: "See the product page", sample_dl: "Download", noresult: "No prompts found.",
      data_title: "How your data is handled", consent: "Help us with anonymous usage counts (counts only; no search words, feedback text or device ID)",
      not_connected: "No destination is connected yet, so nothing is sent anywhere (data stays on this device only).", connected: "Only if you agree, the content below is sent once a day.",
      preview: "See exactly what would be sent", fb_share: "Send this feedback anonymously (emails, phone numbers, URLs and long numbers are masked automatically)", fb_noid: "Please do not include names, company names or client details."
    }
  };
  const T = UI[LANG] || UI.en;
  const $ = (s, el) => (el || document).querySelector(s);
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const store = {
    get(k, d) { try { return JSON.parse(localStorage.getItem("aiw:" + k)) ?? d; } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem("aiw:" + k, JSON.stringify(v)); } catch (e) { /* storage full or disabled */ } }
  };
  // ---- 利用状況ログ（言語別）: 端末内に保存。admin.html で集計 ----
  function track(ev, data) {
    const log = store.get("events", []);
    log.push({ t: new Date().toISOString(), lang: LANG, ev, ...(data || {}) });
    store.set("events", log.slice(-2000));
  }
  function md(s) { // 最小限の Markdown 表示（表・見出し・改行）
    const lines = String(s || "").split("\n");
    let out = "", tbl = [];
    const flush = () => {
      if (!tbl.length) return;
      const rows = tbl.filter((r) => !/^\|\s*-/.test(r)).map((r) => r.replace(/^\||\|$/g, "").split("|").map((c) => c.trim()));
      out += '<div class="tbl"><table>' + rows.map((r, i) => "<tr>" + r.map((c) => (i ? "<td>" : "<th>") + esc(c) + (i ? "</td>" : "</th>")).join("") + "</tr>").join("") + "</table></div>";
      tbl = [];
    };
    for (const l of lines) {
      if (/^\|/.test(l.trim())) { tbl.push(l.trim()); continue; }
      flush();
      out += l.trim() === "" ? "<br>" : "<div>" + esc(l) + "</div>";
    }
    flush();
    return out;
  }
  function copyText(txt, btn, meta) {
    const ok = () => { if (btn) { const o = btn.textContent; btn.textContent = T.copied; setTimeout(() => (btn.textContent = o), 1500); } track("copy", meta); };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(txt).then(ok, () => fallback());
    else fallback();
    function fallback() { const ta = document.createElement("textarea"); ta.value = txt; document.body.appendChild(ta); ta.select(); try { document.execCommand("copy"); } catch (e) { /* ignore */ } ta.remove(); ok(); }
  }
  const favs = () => store.get("fav", []);
  const prog = () => store.get("progress", {});
  const fill = (tpl, vals, keepEmpty) => tpl.replace(/\{\{(\w+)\}\}/g, (_, k) => (vals[k] != null && vals[k] !== "" ? vals[k] : keepEmpty ? (LANG === "ja" ? "【ここに入力】" : "[PASTE HERE]") : ""));
  const level1 = (p) => fill(p.template, {}, true);

  // ---- 画面 ----
  function nav() {
    const r = location.hash || "#/";
    const items = [["#/", T.home], ["#/prompts", T.prompts], ["#/course", T.course], ["#/samples", T.samples], ["#/favorites", T.favorites], ["#/feedback", T.feedback]];
    const langs = D.langs.map((l) => `<a href="../${l.code}/${location.hash}" hreflang="${l.code}" ${l.code === LANG ? 'aria-current="true"' : ""}>${esc(l.name)}</a>`).join(" ");
    return `<header><a class="logo" href="#/">${T.brand}</a><nav>${items.map(([h, t]) => `<a href="${h}" ${r.startsWith(h) && (h !== "#/" || r === "#/") ? 'class="on"' : ""}>${t}</a>`).join("")}</nav><div class="langs" aria-label="${T.lang_label}">${langs}</div></header>`;
  }
  function home() {
    const p = prog(), done = Object.keys(p).filter((k) => p[k]).length;
    return `<section class="hero"><h1>${esc(D.curriculum.title)}</h1><p>${T.tagline}</p>
      <div class="cta"><a class="btn" href="#/course">${T.course}</a><a class="btn ghost" href="#/prompts">${T.prompts}</a><a class="btn ghost" href="../../landing-page/${LANG}/index.html">${T.openlp}</a></div>
      <p class="muted">${T.progress}: ${done} / 28 ・ ${T.demo_note}</p></section>
      <h2>${T.prompts}</h2><div class="cards">${D.prompts.slice(0, 6).map(card).join("")}</div>`;
  }
  function card(p) {
    const f = favs().includes(p.id);
    return `<a class="card" href="#/p/${p.id}"><div class="row"><span class="id">${p.id}</span><span class="tag ${p.free ? "free" : "paid"}">${p.free ? T.free : T.paid}</span><span class="tag">${T.difficulty[p.difficulty]}</span>${f ? "★" : ""}</div><h3>${esc(p.title)}</h3><p>${esc(p.purpose)}</p><div class="muted">${esc(p.job.join(" / "))} ・ ${esc(p.task)}</div></a>`;
  }
  function promptsView(q) {
    const jobs = [...new Set(D.prompts.flatMap((p) => p.job))], tasks = [...new Set(D.prompts.map((p) => p.category))];
    const sel = (name, opts, cur) => `<select data-f="${name}"><option value="">${T.all}</option>${opts.map((o) => `<option ${o == cur ? "selected" : ""} value="${esc(o)}">${esc(name === "level" ? T.difficulty[o] : o)}</option>`).join("")}</select>`;
    const kw = (q.get("q") || "").toLowerCase();
    const list = D.prompts.filter((p) => (!q.get("job") || p.job.includes(q.get("job"))) && (!q.get("cat") || p.category === q.get("cat")) && (!q.get("level") || String(p.difficulty) === q.get("level")) &&
      (!kw || [p.id, p.title, p.purpose, p.task, p.category, p.job.join(" "), p.template || ""].join(" ").toLowerCase().includes(kw)));
    if (kw) track("search", { q: kw, hits: list.length });
    return `<h1>${T.prompts}</h1><div class="filters"><input type="search" data-f="q" placeholder="${T.search}" value="${esc(q.get("q") || "")}">${sel("job", jobs, q.get("job"))}${sel("cat", tasks, q.get("cat"))}${sel("level", [1, 2, 3], q.get("level"))}</div>
      <div class="cards">${list.map(card).join("") || `<p>${T.noresult}</p>`}</div>`;
  }
  function promptView(id) {
    const p = D.prompts.find((x) => x.id === id);
    if (!p) return "<p>Not found</p>";
    track("view_prompt", { id });
    const f = favs().includes(id);
    if (p._stub) return `<article class="prompt"><div class="row"><span class="id">${p.id}</span><span class="tag paid">${T.paid}</span><span class="tag">${T.difficulty[p.difficulty]}</span></div><h1>${esc(p.title)}</h1><p>${esc(p.purpose)}</p><p class="notice">${T.locked_prompt}</p></article>`;
    const fields = p.form_fields.map((ff) => {
      const lab = `<label for="f_${ff.key}">${esc(ff.label)}${ff.required ? " *" : ""}</label>`;
      const ex = p.input_example[ff.key] || "";
      if (ff.type === "select") return lab + `<select id="f_${ff.key}" data-k="${ff.key}">${ff.options.map((o) => `<option>${esc(o)}</option>`).join("")}</select>`;
      if (ff.type === "textarea") return lab + `<textarea id="f_${ff.key}" data-k="${ff.key}" rows="5" placeholder="${esc(ff.placeholder)}"></textarea><button class="link" data-ex="${ff.key}" data-val="${esc(ex)}">${T.input_ex}</button>`;
      return lab + `<input id="f_${ff.key}" data-k="${ff.key}" type="${ff.type === "number" ? "number" : "text"}" placeholder="${esc(ff.placeholder)}">`;
    }).join("");
    const lesson = D.lessons.find((l) => l.main_prompt === id || (l.related_prompts || []).includes(id));
    return `<article class="prompt"><div class="row"><span class="id">${p.id}</span><span class="tag ${p.free ? "free" : "paid"}">${p.free ? T.free : T.paid}</span><span class="tag">${T.difficulty[p.difficulty]}</span>${p.region_dependency !== "low" ? `<span class="tag warn">${T.region}: ${p.region_dependency}</span>` : ""}</div>
      <h1>${esc(p.title)}</h1><p>${esc(p.purpose)}</p>${!p.sale_ready ? `<p class="notice">${T.not_ready}</p>` : ""}
      <button class="btn ghost" id="fav">${f ? T.fav_on : T.fav_add}</button>
      <dl class="meta"><dt>${T.job}</dt><dd>${esc(p.job.join(" / "))}</dd><dt>${T.needs}</dt><dd>${esc(p.inputs.join(" / "))}</dd><dt>${T.ai}</dt><dd>${esc(p.ai.join(" / "))}</dd><dt>${T.plan}</dt><dd>${esc(p.plan)}</dd>
      <dt>${T.version}</dt><dd>${esc(p.version)}</dd><dt>${T.verified}</dt><dd>${esc(p.last_verified)}</dd><dt>${T.status}</dt><dd>${esc(p.verification_status)}</dd></dl>
      ${lesson ? `<p><a href="#/lesson/${lesson.day}">${T.lesson}: ${T.day} ${lesson.day} ${esc(lesson.title)}</a></p>` : ""}
      <h2>${T.form}</h2><form id="pf">${fields}<button class="btn" type="submit">${T.build}</button></form>
      <div id="built" hidden><pre class="code" id="builtText"></pre><button class="btn" id="copyBuilt">${T.copy}</button></div>
      <h2>${T.full}</h2><pre class="code">${esc(level1(p))}</pre><button class="btn" id="copyL1">${T.copy}</button>
      <h2>${T.output_ex}</h2><div class="out">${md(p.output_example)}</div>
      <h2>${T.verify}</h2><ul>${p.verification.map((v) => `<li><label><input type="checkbox"> ${esc(v)}</label></li>`).join("")}</ul>
      <h2>${T.cautions}</h2><ul>${p.cautions.map((v) => `<li>${esc(v)}</li>`).join("")}</ul></article>`;
  }
  function bindPrompt(id) {
    const p = D.prompts.find((x) => x.id === id);
    if (!p || p._stub) return;
    $("#copyL1").onclick = (e) => copyText(level1(p), e.target, { id, level: 1 });
    $("#fav").onclick = (e) => { let f = favs(); f = f.includes(id) ? f.filter((x) => x !== id) : f.concat(id); store.set("fav", f); e.target.textContent = f.includes(id) ? T.fav_on : T.fav_add; track("favorite", { id }); };
    document.querySelectorAll("[data-ex]").forEach((b) => (b.onclick = (e) => { e.preventDefault(); $("#f_" + b.dataset.ex).value = b.dataset.val; }));
    $("#pf").onsubmit = (e) => {
      e.preventDefault();
      const vals = {};
      let miss = false;
      p.form_fields.forEach((ff) => { const v = $("#f_" + ff.key).value.trim(); vals[ff.key] = v; if (ff.required && !v) { miss = true; $("#f_" + ff.key).classList.add("err"); } });
      if (miss) { alertBox(T.fillreq); return; }
      $("#builtText").textContent = fill(p.template, vals, false);
      $("#built").hidden = false;
      track("build_prompt", { id });
    };
    $("#copyBuilt").onclick = (e) => copyText($("#builtText").textContent, e.target, { id, level: 2 });
  }
  function alertBox(msg) { const d = document.createElement("div"); d.className = "toast"; d.textContent = msg; document.body.appendChild(d); setTimeout(() => d.remove(), 2500); }
  function courseView() {
    const p = prog();
    const ready = new Set(D.lessons.map((l) => l.day));
    return `<h1>${esc(D.curriculum.title)}</h1><p>${esc(D.curriculum.audience)} ・ ${esc(D.curriculum.time_per_day)}</p>` +
      D.curriculum.weeks.map((w) => `<h2>Week ${w.week}｜${esc(w.title)}</h2><ol class="days">` + D.curriculum.days.filter((d) => d.week === w.week).map((d) =>
        `<li class="${p[d.day] ? "done" : ""}">${ready.has(d.day) ? `<a href="#/lesson/${d.day}">` : "<span>"}<b>${T.day} ${d.day}</b> ${esc(d.title)}${ready.has(d.day) ? "</a>" : "</span>"} <span class="muted">→ ${esc(d.deliverable)}</span>${p[d.day] ? ` <span class="tag free">${T.completed}</span>` : ""}${!ready.has(d.day) ? ' <span class="tag">coming soon</span>' : ""}</li>`).join("") + "</ol>").join("");
  }
  function videoTag(id, kind) {
    const v = D.video_files[id];
    if (!v) return "";
    return `<h2>${kind === "short" ? T.short : T.video}</h2><video controls preload="none" playsinline poster="${v.poster}" class="${kind}"><source src="${v.src}" type="video/mp4">${v.vtt ? `<track kind="subtitles" src="${v.vtt}" srclang="${LANG}" default>` : ""}</video>`;
  }
  function lessonView(day) {
    const l = D.lessons.find((x) => x.day === +day);
    if (!l) return "<p>Not found</p>";
    track("view_lesson", { day: l.day });
    const unlocked = (l.access === "free" || store.get("unlock", false)) && !l._stub; // _stub: 公開用ビルドで本文を除いた有料Day
    const st = D.common_steps;
    const head = `<div class="row"><span class="tag ${l.access === "free" ? "free" : "paid"}">${l.access === "free" ? T.free : T.paid}</span><span class="tag">${l.minutes}${T.min}</span><span class="muted">${T.version} ${esc(l.version)}</span></div>
      <h1>${T.day} ${l.day}｜${esc(l.title)}</h1><p>${esc(l.problem)}</p>
      <div class="ba"><div><h3>${T.before}</h3><p>${esc(l.before)}</p></div><div><h3>${T.after}</h3><p>${esc(l.after)}</p></div></div>
      <dl class="meta"><dt>${T.deliverable}</dt><dd>${esc(l.deliverable)}</dd><dt>${T.tools}</dt><dd>${esc(l.tools.join(" / "))}</dd><dt>${T.plan}</dt><dd>${esc(l.plan)}</dd></dl>`;
    if (!unlocked) return head + `<p class="notice">${T.locked}</p><a class="btn ghost" href="../../landing-page/${LANG}/index.html">${T.openlp}</a>`;
    const mp = D.prompts.find((p) => p.id === l.main_prompt);
    const done = !!prog()[l.day];
    return head + videoTag(l.videos.explainer, "explainer") +
      `<h2>${T.glossary}</h2><dl class="gl">${l.glossary.map((g) => `<dt>${esc(g.term)}</dt><dd>${esc(g.plain)}</dd>`).join("")}</dl>
      <h2>${T.keypoints}</h2><ul>${l.key_points.map((k) => `<li>${esc(k)}</li>`).join("")}</ul>
      <h2>${T.steps}</h2><ol class="steps">${[...st.open_ai, ...l.steps, ...st.paste_and_send].map((s) => `<li><b>${esc(s.action)}</b><br><span>${esc(s.detail)}</span></li>`).join("")}</ol>
      <p class="muted">${esc(st.ui_note)}</p><p class="notice">${T.privacy}: ${esc(st.privacy)}</p>
      ${mp && !mp._stub ? `<h2>${T.full}｜${mp.id}</h2><pre class="code">${esc(level1(mp))}</pre><button class="btn" id="copyMain">${T.copy}</button> <a href="#/p/${mp.id}">${T.form} →</a>
      <h2>${T.output_ex}</h2><div class="out">${md(mp.output_example)}</div>` : ""}
      <h2>${T.samples}</h2><ul>${l.sample_data.map((f) => `<li><a href="${D.sample_base}${f}" download>${esc(f)}</a></li>`).join("")}</ul>
      <h2>${T.checklist}</h2><ul>${l.checklist.map((c) => `<li><label><input type="checkbox"> ${esc(c)}</label></li>`).join("")}</ul>
      <h2>${T.mistakes}</h2><dl class="gl">${[...l.mistakes, ...st.recover].map((m) => `<dt>${esc(m.problem)}</dt><dd>${esc(m.fix)}</dd>`).join("")}</dl>
      <h2>${T.advanced}</h2>${l.advanced_prompts.map((a, i) => `<h3>${esc(a.title)}</h3><pre class="code">${esc(a.prompt)}</pre><button class="btn ghost" data-adv="${i}">${T.copy}</button>`).join("")}
      ${videoTag(l.videos.short, "short")}
      <h2>${T.quiz}</h2><form id="quiz">${l.quiz.map((q, i) => `<fieldset><legend>${i + 1}. ${esc(q.q)}</legend>${q.choices.map((c, j) => `<label><input type="radio" name="q${i}" value="${j}"> ${esc(c)}</label>`).join("<br>")}<p class="res" id="r${i}"></p></fieldset>`).join("")}<button class="btn" type="submit">${T.answer}</button></form>
      <p><button class="btn" id="done">${done ? T.undone : T.done}</button></p>`;
  }
  function bindLesson(day) {
    const l = D.lessons.find((x) => x.day === +day);
    if (!l || !$("#done")) return;
    const mp = D.prompts.find((p) => p.id === l.main_prompt);
    if ($("#copyMain")) $("#copyMain").onclick = (e) => copyText(level1(mp), e.target, { id: mp.id, level: 1, day: l.day });
    document.querySelectorAll("[data-adv]").forEach((b) => (b.onclick = (e) => copyText(l.advanced_prompts[+b.dataset.adv].prompt, e.target, { day: l.day, adv: b.dataset.adv })));
    $("#done").onclick = () => { const p = prog(); p[l.day] = !p[l.day]; store.set("progress", p); track("progress", { day: l.day, done: p[l.day] }); route(); };
    $("#quiz").onsubmit = (e) => {
      e.preventDefault();
      let score = 0;
      l.quiz.forEach((q, i) => { const v = (document.querySelector(`input[name=q${i}]:checked`) || {}).value; const ok = +v === q.answer; score += ok; $("#r" + i).textContent = (ok ? "✓ " + T.correct : "✗ " + T.wrong) + "：" + q.explain; $("#r" + i).className = "res " + (ok ? "ok" : "ng"); });
      track("quiz", { day: l.day, score, total: l.quiz.length });
    };
  }
  function samplesView() {
    return `<h1>${T.samples}</h1><p class="muted">${T.demo_note}</p><ul>${D.sample_files.map((f) => `<li><a href="${D.sample_base}${f}" download>${esc(f)}</a></li>`).join("")}</ul>`;
  }
  function favView() {
    const f = favs();
    return `<h1>${T.favorites}</h1><div class="cards">${D.prompts.filter((p) => f.includes(p.id)).map(card).join("") || `<p>${T.nofav}</p>`}</div>`;
  }
  function fbView() {
    const P = window.AIWPrivacy, on = !!(P && P.endpoint());
    return `<h1>${T.feedback}</h1><form id="fb"><p class="muted">${T.fb_noid}</p><textarea id="fbt" rows="6" placeholder="${T.fb_ph}"></textarea>
      <label class="chk"><input type="checkbox" id="fbshare"> ${T.fb_share}</label><button class="btn" type="submit">${T.send}</button></form>
      <h2>${T.data_title}</h2><p class="notice" id="collectStatus">${on ? T.connected : T.not_connected}</p>
      <label class="chk"><input type="checkbox" id="consent" ${P && P.consent() ? "checked" : ""}> ${T.consent}</label>
      <details><summary>${T.preview}</summary><pre class="code" id="sendPreview"></pre></details>`;
  }
  function bindFeedback() {
    const P = window.AIWPrivacy;
    const preview = () => { if (P) $("#sendPreview").textContent = JSON.stringify(P.summarize(store.get("events", []), LANG, store.get("sent_until", null)), null, 1); };
    preview();
    $("#consent").onchange = (e) => { if (P) P.setConsent(e.target.checked); preview(); };
    $("#fb").onsubmit = (e) => {
      e.preventDefault();
      const text = $("#fbt").value, share = $("#fbshare").checked;
      if (!text.trim()) return;
      const fb = store.get("feedback", []); fb.push({ t: new Date().toISOString(), lang: LANG, text, share }); store.set("feedback", fb);
      if (share && P) P.sendFeedback(LANG, text);
      track("feedback"); $("#fbt").value = ""; $("#fbshare").checked = false; alertBox(T.fb_saved); preview();
    };
  }
  function route() {
    const h = location.hash || "#/";
    const [path, qs] = h.slice(1).split("?");
    const q = new URLSearchParams(qs || "");
    const parts = path.split("/").filter(Boolean);
    let html;
    if (!parts.length) html = home();
    else if (parts[0] === "prompts") html = promptsView(q);
    else if (parts[0] === "p") html = promptView(parts[1]);
    else if (parts[0] === "course") html = courseView();
    else if (parts[0] === "lesson") html = lessonView(parts[1]);
    else if (parts[0] === "samples") html = samplesView();
    else if (parts[0] === "favorites") html = favView();
    else if (parts[0] === "feedback") html = fbView();
    else html = home();
    $("#app").innerHTML = nav() + `<main>${html}</main><footer>${esc(D.footer)}</footer>`;
    track("page", { path: path || "/" });
    if (parts[0] === "p") bindPrompt(parts[1]);
    if (parts[0] === "lesson") bindLesson(parts[1]);
    if (parts[0] === "prompts") document.querySelectorAll("[data-f]").forEach((el) => (el.onchange = el.oninput = () => {
      const nq = new URLSearchParams();
      document.querySelectorAll("[data-f]").forEach((x) => x.value && nq.set(x.dataset.f, x.value));
      history.replaceState(null, "", "#/prompts?" + nq.toString());
      const pos = el.selectionStart;
      route();
      const ne = document.querySelector(`[data-f="${el.dataset.f}"]`);
      if (ne && ne.tagName === "INPUT") { ne.focus(); try { ne.setSelectionRange(pos, pos); } catch (e) { /* ignore */ } }
    }));
    if (parts[0] === "feedback") bindFeedback();
    window.scrollTo(0, 0);
  }
  if (new URLSearchParams(location.search).get("demo") === "1") store.set("unlock", true); // QA 用（本番の購入判定はサーバー側で実装予定）
  window.addEventListener("hashchange", route);
  route();
  if (window.AIWPrivacy) window.AIWPrivacy.flush(LANG); // 同意かつ送信先設定時のみ。未接続なら何もしない
})();
