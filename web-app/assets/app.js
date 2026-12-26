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
      done: "完了にする", undone: "未完了に戻す", completed: "完了", steps: "操作手順", send_how: "貼り付けて送信のくわしい操作（共通手順）", checklist: "検証チェックリスト", mistakes: "よくある失敗と直し方",
      advanced: "応用プロンプト", quiz: "理解度テスト", answer: "答え合わせ", correct: "正解", wrong: "不正解", video: "解説動画", short: "ショート動画",
      before: "使う前", after: "使った後", deliverable: "完成する成果物", tools: "必要なAIツール", glossary: "用語の説明", keypoints: "ポイント",
      fillreq: "必須項目を入力してください", version: "バージョン", verified: "最終検証日", status: "検証状況", fb_ph: "使いにくい点・ほしいプロンプトなど",
      send: "送信", fb_saved: "ありがとうございます。この端末に保存しました（送信機能は販売開始時に接続します）。", nofav: "まだお気に入りはありません。",
      demo_note: "画面・データはすべて架空のデモです。", difficulty: ["", "かんたん", "ふつう", "応用"], region: "地域依存度",
      not_ready: "この言語版は現地の専門家による確認待ちのため、参考用として表示しています。", recover: "困ったときは", privacy: "入力してはいけない情報",
      lang_label: "言語", min: "分", day: "Day", buy: "購入（準備中）", openlp: "商品案内を見る", sample_dl: "ダウンロード", noresult: "該当するプロンプトがありません。",
      data_title: "データの扱い", consent: "利用状況の匿名集計に協力する（件数のみ。検索語・ご意見の本文・端末IDは含みません）",
      not_connected: "現在は送信先が未接続のため、どの情報も外部へ送信されません（この端末にだけ保存されます）。", connected: "同意した場合だけ、1日1回、下の内容を送信します。",
      preview: "送信される内容を見る", fb_share: "このご意見を匿名で送る（メールアドレス・電話番号・URL・長い数字は自動で伏せ字になります）", fb_noid: "お名前・会社名・顧客情報は書かないでください。",
      mydata: "学習データ", md_intro: "学習の記録はこの端末のブラウザにだけ保存されています。機種変更・ブラウザの履歴削除の前に「書き出す」でファイルに保存し、新しい端末で「読み込む」と続きから再開できます。",
      md_has: "この端末の記録", md_fb: "ご意見", md_export: "ファイルに書き出す", md_import: "ファイルから読み込む",
      md_import_note: "読み込むと今の記録に追加されます（完了済み・お気に入りは消えません）。購入状態・利用状況ログ・同意設定は読み込みません。",
      md_ok: "読み込みました：完了 {p} 件・お気に入り {f} 件・ご意見 {b} 件を追加しました。", md_bad: "読み込めませんでした。AI WORKS で書き出したファイル（.json）を選んでください。この端末の記録は変更していません。",
      md_skip: "（不明な項目 {n} 件は読み飛ばしました）", md_reset: "この端末の記録を消す", md_reset_q: "完了・チェック・理解度テストの結果・お気に入り・ご意見・利用状況ログを消します。先に書き出すことをおすすめします。本当に消しますか？",
      md_reset_yes: "消す", md_reset_no: "やめる", md_reset_done: "この端末の記録を消しました。", md_file_note: "書き出したファイルにはご意見の本文が含まれます。他人に送らないでください。",
      qz_score: "{N} 問中 {n} 問正解", qz_all: "全問正解です。", qz_review: "間違えた問題は、解説を読んでからもう一度答えてみましょう。", qz_left: "未回答が {n} 問あります。すべて答えると点数が出ます。", qz_un: "未回答です", qz_retry: "もう一度解く", qz_last: "前回の結果：{N} 問中 {n} 問正解", qz_tag: "テスト {n}/{N}", qz_note: "結果はこの端末にだけ保存されます。教材が改訂されると結果は消えます。",
      rs_title: "続きから学ぶ", rs_start: "Day 1 から始める", rs_next: "次の教材", rs_go: "この教材を開く", rs_ck: "検証チェック {n} / {N} 項目済み",
      rs_locked: "この Day は有料版に収録されています（販売開始前のため現在は購入できません）。", rs_alldone: "公開中の {n} 日分はすべて完了しました。続きの Day は準備中です。", rs_bar: "28日講座の進捗",
      ck_count: "{n} / {N} 項目を確認済み", ck_all: "すべて確認できました。問題がなければ下の「完了にする」で記録しましょう。", ck_note: "チェックはこの端末に保存され、あとで続きから確認できます。教材が改訂されるとチェックは外れます。", ck_reset: "チェックを外す", md_ck: "チェックのある日",
      sm_intro: "教材で使う練習用のファイルです。「中身をコピー」を押すと、そのままAIに貼り付けられます。Excelで開くときは「ダウンロード」を使ってください。", sm_show: "中身を見る", sm_copy: "中身をコピー", sm_used: "使う教材", sm_unused: "使う教材は準備中です。",
      sc_title: "販売予定の国", sc_link: "お住まいの国で販売予定があるか確認する", sc_intro: "有料版を購入する前に、お住まいの国・地域が販売の対象になる予定かを確認できます。", sc_draft: "まだどの国でも販売していません。この一覧は準備中の案で、販売開始時に変わることがあります。",
      sc_search: "国・地域の名前で検索（例：日本、ブラジル、US）", sc_count: "{n} 件", sc_yes: "販売予定", sc_no: "販売予定なし", sc_no_why: "「販売予定なし」の国・地域は、現地の税の手続きにまだ対応できないため、有料版を販売しない予定です。無料の教材とPDFは、そのままお使いいただけます。",
      sc_none: "該当する国・地域がありません。英語名か、2文字の国コード（例：JP）でもお試しください。", sc_list: "販売予定の国・地域をすべて見る（{n}）", sc_priv: "入力した国名は保存も送信もしません。",
      nf_title: "ページが見つかりません", nf_text: "アドレスが古いか、途中で切れている可能性があります。下から選び直してください。学習の記録は消えていません。", nf_soon: "Day {d} の教材は準備中です", nf_soon_text: "公開済みの教材は「28日講座」の一覧から選べます。", pl_used: "このプロンプトを使う教材",
      tc_title: "このページの目次", tc_back: "↑ 目次へ",
      ln_label: "教材の移動", ln_prev: "前の教材", ln_next: "次の教材", ln_soon: "Day {d} は準備中です。", ln_last: "28日講座の最終日です。", ln_course: "28日講座の一覧へ", ln_paid: "有料",
      cr_summary: "完了 {n} / {N} 日（公開中 {m} 日）", cr_soon: "準備中", cr_next: "次はここ", cr_ck: "チェック {n}/{N}", cr_week: "{n} / {N} 日完了",
      ps_count: "{n} 件 / 全 {N} 件", ps_clear: "条件をクリア", pf_example: "入力例をすべて入れる", pf_clear: "入力をクリア", pf_missing: "次の必須項目が未入力です：{f}", pf_draft: "入力中の内容は、このタブを閉じるまで一時保存されます（他の画面に移っても消えません）。社名・個人名・顧客情報は入力しないでください。", pf_restored: "前回の入力内容を戻しました。", pf_cleared: "入力をクリアしました。", gl_nav: "用語集", gl_intro: "教材に出てくる専門用語を、教材の順にまとめています。「出てくる教材」の Day を押すと、その教材を開けます。", gl_search: "用語を検索（例：仕訳、ハルシネーション）",
      gl_count: "{n} 語 / 全 {N} 語", gl_from: "出てくる教材", gl_none: "該当する用語がありません。", gl_hint: "言葉を短くするか、ひらがな・カタカナを変えてお試しください。スペースで区切ると、すべての言葉を含む用語を探します。",
      gl_locked: "有料の教材（{d}）の用語は、購入後にここへ追加されます（現在は販売開始前のため購入できません）。", gl_all: "用語集をすべて見る", ps_hint: "言葉を短くする・言い換える（例：「照合」「メール」）か、条件をクリアしてお試しください。スペースで区切ると、すべての言葉を含むプロンプトを探します。"
    },
    en: {
      brand: "AI WORKS", tagline: "No AI expertise needed. Copy, paste, get the work done.", home: "Home", prompts: "Prompts", course: "28-day course",
      samples: "Sample files", favorites: "Favorites", progress: "Progress", feedback: "Feedback", search: "Search (e.g. bank, email, summary)",
      job: "Role", task: "Task", level: "Level", all: "All", copy: "Copy", copied: "Copied", build: "Build prompt",
      form: "Fill in a form (Level 2)", full: "Ready-made prompt (Level 1)", input_ex: "Example input", output_ex: "Example output", verify: "How to check the output",
      cautions: "Cautions", needs: "What you need", ai: "Works with", plan: "Plan needed", fav_add: "☆ Favorite", fav_on: "★ Favorited",
      free: "Free", paid: "Paid", locked: "This lesson is paid content (not on sale yet).", locked_prompt: "This prompt is included in the paid edition (not on sale yet).", lesson: "Lesson",
      done: "Mark as done", undone: "Mark as not done", completed: "Done", steps: "Step by step", send_how: "How to paste and send (common steps)", checklist: "Output checklist", mistakes: "Common mistakes and fixes",
      advanced: "Advanced prompts", quiz: "Quick quiz", answer: "Check answers", correct: "Correct", wrong: "Not quite", video: "Explainer video", short: "Short video",
      before: "Before", after: "After", deliverable: "What you'll make", tools: "AI tools needed", glossary: "Key terms", keypoints: "Key points",
      fillreq: "Please fill in the required fields", version: "Version", verified: "Last checked", status: "Check status", fb_ph: "What was hard to use? Which prompts do you want?",
      send: "Send", fb_saved: "Thank you. Saved on this device (sending will be connected at launch).", nofav: "No favorites yet.",
      demo_note: "All screens and data are fictional demos.", difficulty: ["", "Easy", "Medium", "Advanced"], region: "Depends on local rules",
      not_ready: "This language version is waiting for review by a local expert and is shown for reference only.", recover: "If something goes wrong", privacy: "Never enter",
      lang_label: "Language", min: "min", day: "Day", buy: "Buy (coming soon)", openlp: "See the product page", sample_dl: "Download", noresult: "No prompts found.",
      data_title: "How your data is handled", consent: "Help us with anonymous usage counts (counts only; no search words, feedback text or device ID)",
      not_connected: "No destination is connected yet, so nothing is sent anywhere (data stays on this device only).", connected: "Only if you agree, the content below is sent once a day.",
      preview: "See exactly what would be sent", fb_share: "Send this feedback anonymously (emails, phone numbers, URLs and long numbers are masked automatically)", fb_noid: "Please do not include names, company names or client details.",
      mydata: "My data", md_intro: "Your learning record is saved only in this browser on this device. Before changing devices or clearing your browser history, use Export to save it to a file, then Import it on the new device to continue where you left off.",
      md_has: "Saved on this device", md_fb: "Feedback", md_export: "Export to a file", md_import: "Import from a file",
      md_import_note: "Importing adds to your current record (finished days and favorites are kept). Purchase status, usage logs and consent settings are never imported.",
      md_ok: "Imported: added {p} finished days, {f} favorites and {b} feedback notes.", md_bad: "Could not import. Please choose a file (.json) exported from AI WORKS. Nothing on this device was changed.",
      md_skip: "({n} unknown items were skipped)", md_reset: "Delete the record on this device", md_reset_q: "This deletes finished days, checklist ticks, quiz results, favorites, feedback and usage logs. We recommend exporting first. Delete now?",
      md_reset_yes: "Delete", md_reset_no: "Cancel", md_reset_done: "The record on this device was deleted.", md_file_note: "The exported file includes your feedback text. Do not send it to other people.",
      qz_score: "{n} of {N} correct", qz_all: "All correct.", qz_review: "For the ones you missed, read the explanation and try again.", qz_left: "Unanswered questions: {n}. Answer them all to see your score.", qz_un: "Not answered yet", qz_retry: "Try again", qz_last: "Last result: {n} of {N} correct", qz_tag: "Quiz {n}/{N}", qz_note: "Your result is saved only on this device. It is cleared when the lesson is revised.",
      rs_title: "Continue learning", rs_start: "Start with Day 1", rs_next: "Next lesson", rs_go: "Open this lesson", rs_ck: "Checklist: {n} / {N} items checked",
      rs_locked: "This day is in the paid edition (not on sale yet).", rs_alldone: "You have finished all {n} days available so far. The next days are coming soon.", rs_bar: "28-day course progress",
      ck_count: "{n} / {N} items checked", ck_all: "All items checked. If everything looks right, record it with \"Mark as done\" below.", ck_note: "Your ticks are saved on this device so you can continue later. They are cleared when the lesson is revised.", ck_reset: "Clear ticks", md_ck: "Days with ticks",
      sm_intro: "Practice files used in the lessons. Press \"Copy contents\" to paste a file straight into your AI. To open it in Excel, use Download.", sm_show: "See contents", sm_copy: "Copy contents", sm_used: "Used in", sm_unused: "The lesson that uses this file is coming soon.",
      sc_title: "Where we plan to sell", sc_link: "Check whether we plan to sell in your country", sc_intro: "Before buying the paid edition, check whether we plan to offer it in your country or region.", sc_draft: "The paid edition is not on sale in any country yet. This list is a draft and may change at launch.",
      sc_search: "Search by country or region (e.g. Japan, Brazil, US)", sc_count: "Matches: {n}", sc_yes: "Planned", sc_no: "Not planned", sc_no_why: "We do not plan to sell the paid edition in places marked \"Not planned\" because we cannot handle the local tax procedures yet. You can still use the free lessons and PDF.",
      sc_none: "No matching country or region. Try the English name or the two-letter country code (e.g. JP).", sc_list: "See all countries and regions where we plan to sell ({n})", sc_priv: "What you type here is not saved or sent.",
      nf_title: "Page not found", nf_text: "The address may be old or cut off. Please choose again below. Your learning record has not been deleted.", nf_soon: "Day {d} is coming soon", nf_soon_text: "You can pick any lesson that is ready from the 28-day course list.", pl_used: "Lessons that use this prompt",
      tc_title: "On this page", tc_back: "↑ Contents",
      ln_label: "Lesson navigation", ln_prev: "Previous lesson", ln_next: "Next lesson", ln_soon: "Day {d} is coming soon.", ln_last: "This is the last day of the 28-day course.", ln_course: "All 28 days", ln_paid: "Paid",
      cr_summary: "Finished {n} / {N} days ({m} days available)", cr_soon: "Coming soon", cr_next: "Start here", cr_ck: "Checklist {n}/{N}", cr_week: "{n} / {N} days done",
      ps_count: "{n} of {N} prompts", ps_clear: "Clear filters", pf_example: "Fill in all examples", pf_clear: "Clear form", pf_missing: "Please fill in these required fields: {f}", pf_draft: "What you type is kept temporarily until you close this tab (it stays if you visit other pages). Do not enter company names, personal names or client details.", pf_restored: "Your previous entries have been restored.", pf_cleared: "Form cleared.", gl_nav: "Glossary", gl_intro: "Key terms from the lessons, in course order. Tap a Day under \"Appears in\" to open that lesson.", gl_search: "Search terms (e.g. journal entry, hallucination)",
      gl_count: "{n} of {N} terms", gl_from: "Appears in", gl_none: "No terms found.", gl_hint: "Try a shorter or different word. Words separated by spaces must all appear in the term or its explanation.",
      gl_locked: "Terms from paid lessons ({d}) will be added here after purchase (not on sale yet).", gl_all: "See the full glossary", ps_hint: "Try a shorter or different word (e.g. \"reconcile\", \"email\"), or clear the filters. Words separated by spaces must all appear in the prompt."
    }
  };
  const T = UI[LANG] || UI.en;
  const $ = (s, el) => (el || document).querySelector(s);
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const store = {
    get(k, d) { try { return JSON.parse(localStorage.getItem("aiw:" + k)) ?? d; } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem("aiw:" + k, JSON.stringify(v)); } catch (e) { /* storage full or disabled */ } }
  };
  // T-027 フォームの下書き：sessionStorage（タブを閉じると消える）。学習データの書き出し・利用ログには含めない
  const draft = {
    get(id) { try { const v = JSON.parse(sessionStorage.getItem("aiw:draft:" + id)); return v && typeof v === "object" ? v : null; } catch (e) { return null; } },
    set(id, v) { try { if (v) sessionStorage.setItem("aiw:draft:" + id, JSON.stringify(v)); else sessionStorage.removeItem("aiw:draft:" + id); } catch (e) { /* storage disabled */ } }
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
  // T-018 検証チェックリストの保存：{ day: { v: 教材バージョン, c: [チェック済みの番号] } }。版が変われば外す
  const MAX_CK = 50;
  const checks = () => store.get("checks", {});
  function ckOf(l) { const e = checks()[l.day]; return e && e.v === l.version && Array.isArray(e.c) ? e.c.filter((i) => Number.isInteger(i) && i >= 0 && i < l.checklist.length) : []; }
  function ckSave(l, c) { const all = checks(); if (c.length) all[l.day] = { v: l.version, c: [...new Set(c)].sort((a, b) => a - b) }; else delete all[l.day]; store.set("checks", all); }
  // T-030 理解度テストの結果：{ day: { v: 教材バージョン, s: 正解数, n: 問題数 } }。全問に答えたときだけ保存。版が変われば無効
  const MAX_QZ = 50;
  const quizzes = () => store.get("quiz", {});
  function qzOf(l) { const e = quizzes()[l.day]; return e && e.v === l.version && e.n === l.quiz.length && Number.isInteger(e.s) && e.s >= 0 && e.s <= e.n ? e : null; }
  // 本文を表示できる教材か（無料、または解除済みの有料。_stub＝公開用ビルドで本文を除いた有料Dayは常に不可）
  const lessonOpen = (l) => (l.access === "free" || store.get("unlock", false)) && !l._stub;
  const fill = (tpl, vals, keepEmpty) => tpl.replace(/\{\{(\w+)\}\}/g, (_, k) => (vals[k] != null && vals[k] !== "" ? vals[k] : keepEmpty ? (LANG === "ja" ? "【ここに入力】" : "[PASTE HERE]") : ""));
  const level1 = (p) => fill(p.template, {}, true);

  // ---- 画面 ----
  function nav() {
    const r = location.hash || "#/";
    const items = [["#/", T.home], ["#/prompts", T.prompts], ["#/course", T.course], ["#/glossary", T.gl_nav], ["#/samples", T.samples], ["#/favorites", T.favorites], ["#/feedback", T.feedback], ["#/mydata", T.mydata]];
    const langs = D.langs.map((l) => `<a href="../${l.code}/${location.hash}" hreflang="${l.code}" ${l.code === LANG ? 'aria-current="true"' : ""}>${esc(l.name)}</a>`).join(" ");
    // T-036 教材ページは「28日講座」、プロンプトの詳細は「プロンプト」を現在地として示す（読み上げにも伝わるよう aria-current を付ける）
    const cur = r.startsWith("#/lesson/") ? "#/course" : r.startsWith("#/p/") ? "#/prompts" : r.split("?")[0];
    return `<header><a class="logo" href="#/">${T.brand}</a><nav>${items.map(([h, t]) => `<a href="${h}" ${h === cur ? 'class="on" aria-current="page"' : ""}>${t}</a>`).join("")}</nav><div class="langs" aria-label="${T.lang_label}">${langs}</div></header>`;
  }
  // T-020 ホームの「続きから学ぶ」：次の未完了Day・チェック途中の数・28日の進捗バー（端末内の記録だけを使う）
  const doneDays = () => { const p = prog(); return D.curriculum.days.filter((d) => p[d.day] === true).length; };
  function resumeBox() {
    const p = prog(), done = doneDays(), total = D.curriculum.days.length;
    const ls = [...D.lessons].sort((a, b) => a.day - b.day);
    const next = ls.find((l) => p[l.day] !== true);
    const bar = `<p class="rs-bar"><label for="rsBar">${T.rs_bar}: ${done} / ${total}</label> <progress id="rsBar" max="${total}" value="${done}">${done} / ${total}</progress></p>`;
    if (!next) return `<section class="resume" id="resume"><h2>${T.rs_title}</h2>${bar}<p class="res ok">${T.rs_alldone.replace("{n}", ls.length)}</p></section>`;
    const open = (next.access === "free" || store.get("unlock", false)) && !next._stub;
    const c = ckOf(next).length, N = (next.checklist || []).length;
    return `<section class="resume" id="resume"><h2>${done ? T.rs_title : T.rs_start}</h2>${bar}
      <div class="row"><span class="muted">${T.rs_next}</span><span class="tag ${next.access === "free" ? "free" : "paid"}">${next.access === "free" ? T.free : T.paid}</span><span class="tag">${next.minutes}${T.min}</span></div>
      <h3>${T.day} ${next.day}｜${esc(next.title)}</h3><p class="muted">${T.deliverable}: ${esc(next.deliverable)}</p>
      ${open && c ? `<p class="muted" id="rsCk">${T.rs_ck.replace("{n}", c).replace("{N}", N)}</p>` : ""}
      ${open ? "" : `<p class="notice">${T.rs_locked}</p>`}
      <a class="btn" id="rsGo" href="#/lesson/${next.day}">${T.rs_go}</a></section>`;
  }
  function home() {
    const done = doneDays();
    return `<section class="hero"><h1>${esc(D.curriculum.title)}</h1><p>${T.tagline}</p>
      <div class="cta"><a class="btn" href="#/course">${T.course}</a><a class="btn ghost" href="#/prompts">${T.prompts}</a><a class="btn ghost" href="../../landing-page/${LANG}/index.html">${T.openlp}</a></div>
      <p class="muted">${T.progress}: ${done} / ${D.curriculum.days.length} ・ ${T.demo_note}</p></section>${resumeBox()}
      <h2>${T.prompts}</h2><div class="cards">${D.prompts.slice(0, 6).map(card).join("")}</div>`;
  }
  function card(p) {
    const f = favs().includes(p.id);
    return `<a class="card" href="#/p/${p.id}"><div class="row"><span class="id">${p.id}</span><span class="tag ${p.free ? "free" : "paid"}">${p.free ? T.free : T.paid}</span><span class="tag">${T.difficulty[p.difficulty]}</span>${f ? "★" : ""}</div><h3>${esc(p.title)}</h3><p>${esc(p.purpose)}</p><div class="muted">${esc(p.job.join(" / "))} ・ ${esc(p.task)}</div></a>`;
  }
  const norm = (s) => String(s || "").normalize("NFKC").toLowerCase().trim(); // 全角英数・半角カナ・大文字小文字のゆれを吸収
  function promptsView(q) {
    const jobs = [...new Set(D.prompts.flatMap((p) => p.job))], tasks = [...new Set(D.prompts.map((p) => p.category))];
    const sel = (name, opts, cur) => `<select data-f="${name}"><option value="">${T.all}</option>${opts.map((o) => `<option ${o == cur ? "selected" : ""} value="${esc(o)}">${esc(name === "level" ? T.difficulty[o] : o)}</option>`).join("")}</select>`;
    // T-026 検索：全角/半角・大文字/小文字を同一視（NFKC）し、スペース（全角含む）区切りの語はすべて含むもの（AND）を表示
    const words = norm(q.get("q")).split(/\s+/).filter(Boolean), kw = words.join(" ");
    const list = D.prompts.filter((p) => (!q.get("job") || p.job.includes(q.get("job"))) && (!q.get("cat") || p.category === q.get("cat")) && (!q.get("level") || String(p.difficulty) === q.get("level")) &&
      (!words.length || ((h) => words.every((w) => h.includes(w)))(norm([p.id, p.title, p.purpose, p.task, p.category, p.job.join(" "), p.template || ""].join(" ")))));
    if (kw) track("search", { q: kw, hits: list.length });
    const active = ["q", "job", "cat", "level"].some((k) => (q.get(k) || "").trim());
    return `<h1>${T.prompts}</h1><div class="filters"><input type="search" data-f="q" placeholder="${T.search}" value="${esc(q.get("q") || "")}">${sel("job", jobs, q.get("job"))}${sel("cat", tasks, q.get("cat"))}${sel("level", [1, 2, 3], q.get("level"))}</div>
      <p class="muted" id="psCount" aria-live="polite">${T.ps_count.replace("{n}", list.length).replace("{N}", D.prompts.length)}${active ? ` <a href="#/prompts" id="psClear">${T.ps_clear}</a>` : ""}</p>
      <div class="cards">${list.map(card).join("") || `<div id="psNone"><p>${T.noresult}</p><p class="muted">${T.ps_hint}</p></div>`}</div>`;
  }
  // T-036 見つからない画面：理由と戻り先を示す。28日講座の未作成Dayは「準備中」と伝える
  function notFoundView(day) {
    const d = D.curriculum.days.find((x) => String(x.day) === day);
    return `<section id="nf"><h1>${d ? T.nf_soon.replace("{d}", d.day) : T.nf_title}</h1><p>${d ? T.nf_soon_text : T.nf_text}</p>
      <div class="cta"><a class="btn" href="#/course">${T.course}</a><a class="btn ghost" href="#/prompts">${T.prompts}</a><a class="btn ghost" href="#/">${T.home}</a></div></section>`;
  }
  // T-036 プロンプトを使う教材：主教材（main_prompt）を先に、関連として使う教材を後に、すべて並べる
  function lessonsUsing(id) {
    const ls = [...D.lessons].sort((a, b) => a.day - b.day), main = ls.filter((l) => l.main_prompt === id);
    const all = main.concat(ls.filter((l) => l.main_prompt !== id && (l.related_prompts || []).includes(id)));
    return all.length ? `<div id="plUsed"><b>${T.pl_used}</b><ul>${all.map((l) => `<li><a href="#/lesson/${l.day}">${T.day} ${l.day}｜${esc(l.title)}</a> <span class="tag ${l.access === "free" ? "free" : "paid"}">${l.access === "free" ? T.free : T.paid}</span></li>`).join("")}</ul></div>` : "";
  }
  function promptView(id) {
    const p = D.prompts.find((x) => x.id === id);
    if (!p) return notFoundView();
    track("view_prompt", { id });
    const f = favs().includes(id);
    if (p._stub) return `<article class="prompt"><div class="row"><span class="id">${p.id}</span><span class="tag paid">${T.paid}</span><span class="tag">${T.difficulty[p.difficulty]}</span></div><h1>${esc(p.title)}</h1><p>${esc(p.purpose)}</p><p class="notice">${T.locked_prompt}</p><p><a class="sc-link" href="#/countries">${T.sc_link}</a></p>${lessonsUsing(id)}</article>`;
    const fields = p.form_fields.map((ff) => {
      const lab = `<label for="f_${ff.key}">${esc(ff.label)}${ff.required ? " *" : ""}</label>`;
      const ex = p.input_example[ff.key] || "";
      if (ff.type === "select") return lab + `<select id="f_${ff.key}" data-k="${ff.key}">${ff.options.map((o) => `<option>${esc(o)}</option>`).join("")}</select>`;
      if (ff.type === "textarea") return lab + `<textarea id="f_${ff.key}" data-k="${ff.key}" rows="5" placeholder="${esc(ff.placeholder)}"></textarea><button class="link" data-ex="${ff.key}" data-val="${esc(ex)}">${T.input_ex}</button>`;
      return lab + `<input id="f_${ff.key}" data-k="${ff.key}" type="${ff.type === "number" ? "number" : "text"}" placeholder="${esc(ff.placeholder)}">`;
    }).join("");
    return `<article class="prompt"><div class="row"><span class="id">${p.id}</span><span class="tag ${p.free ? "free" : "paid"}">${p.free ? T.free : T.paid}</span><span class="tag">${T.difficulty[p.difficulty]}</span>${p.region_dependency !== "low" ? `<span class="tag warn">${T.region}: ${p.region_dependency}</span>` : ""}</div>
      <h1>${esc(p.title)}</h1><p>${esc(p.purpose)}</p>${!p.sale_ready ? `<p class="notice">${T.not_ready}</p>` : ""}
      <button class="btn ghost" id="fav">${f ? T.fav_on : T.fav_add}</button>
      <dl class="meta"><dt>${T.job}</dt><dd>${esc(p.job.join(" / "))}</dd><dt>${T.needs}</dt><dd>${esc(p.inputs.join(" / "))}</dd><dt>${T.ai}</dt><dd>${esc(p.ai.join(" / "))}</dd><dt>${T.plan}</dt><dd>${esc(p.plan)}</dd>
      <dt>${T.version}</dt><dd>${esc(p.version)}</dd><dt>${T.verified}</dt><dd>${esc(p.last_verified)}</dd><dt>${T.status}</dt><dd>${esc(p.verification_status)}</dd></dl>
      ${lessonsUsing(id)}
      <h2>${T.form}</h2><p class="muted" id="pfNote">${T.pf_draft}</p><p><button class="btn ghost" type="button" id="pfExample">${T.pf_example}</button> <button class="btn ghost" type="button" id="pfClear">${T.pf_clear}</button></p>
      <form id="pf" novalidate>${fields}<p id="pfErr" class="res ng" role="alert" hidden></p><p id="pfMsg" class="muted" role="status" aria-live="polite"></p><button class="btn" type="submit">${T.build}</button></form>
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
    // T-027 フォーム入力支援：入力例の一括入力・クリア・未入力項目の明示・下書き（sessionStorage＝タブを閉じると消える。書き出し対象外）
    const el = (k) => $("#f_" + k);
    const setVal = (ff, v) => {
      const x = el(ff.key); if (!x) return;
      if (ff.type === "select") { const i = ff.options.indexOf(v); x.selectedIndex = i >= 0 ? i : 0; } else x.value = v == null ? "" : String(v);
    };
    const okField = (x) => { x.classList.remove("err"); x.removeAttribute("aria-invalid"); };
    const saveDraft = () => {
      const v = {}; let any = false;
      p.form_fields.forEach((ff) => { const x = el(ff.key); if (x && ff.type !== "select" && x.value !== "") any = true; v[ff.key] = x ? x.value : ""; });
      draft.set(id, any ? v : null);
    };
    const hideErr = () => { if (!p.form_fields.some((ff) => el(ff.key).classList.contains("err"))) $("#pfErr").hidden = true; };
    document.querySelectorAll("[data-ex]").forEach((b) => (b.onclick = (e) => { e.preventDefault(); const x = el(b.dataset.ex); x.value = b.dataset.val; okField(x); hideErr(); saveDraft(); }));
    p.form_fields.forEach((ff) => { const x = el(ff.key); x.oninput = x.onchange = () => { if (x.value.trim()) { okField(x); hideErr(); } saveDraft(); }; });
    const prev = draft.get(id);
    if (prev) { p.form_fields.forEach((ff) => { if (prev[ff.key] != null) setVal(ff, prev[ff.key]); }); $("#pfMsg").textContent = T.pf_restored; }
    $("#pfExample").onclick = () => {
      p.form_fields.forEach((ff) => { if (p.input_example[ff.key] != null) { setVal(ff, p.input_example[ff.key]); okField(el(ff.key)); } });
      $("#pfErr").hidden = true; $("#pfMsg").textContent = ""; saveDraft(); track("form_example", { id });
    };
    $("#pfClear").onclick = () => {
      p.form_fields.forEach((ff) => { setVal(ff, ""); okField(el(ff.key)); });
      $("#pfErr").hidden = true; $("#built").hidden = true; $("#builtText").textContent = "";
      draft.set(id, null); $("#pfMsg").textContent = T.pf_cleared; el(p.form_fields[0].key).focus();
    };
    $("#pf").onsubmit = (e) => {
      e.preventDefault();
      const vals = {}, miss = [];
      p.form_fields.forEach((ff) => { const x = el(ff.key), v = x.value.trim(); vals[ff.key] = v; if (ff.required && !v) { miss.push(ff); x.classList.add("err"); x.setAttribute("aria-invalid", "true"); } else okField(x); });
      if (miss.length) {
        const er = $("#pfErr"); er.textContent = T.pf_missing.replace("{f}", miss.map((ff) => ff.label).join(LANG === "ja" ? "、" : ", ")); er.hidden = false;
        $("#built").hidden = true; el(miss[0].key).focus(); return;
      }
      $("#pfErr").hidden = true;
      $("#builtText").textContent = fill(p.template, vals, false);
      $("#built").hidden = false;
      track("build_prompt", { id });
    };
    $("#copyBuilt").onclick = (e) => copyText($("#builtText").textContent, e.target, { id, level: 2 });
  }
  function alertBox(msg) { const d = document.createElement("div"); d.className = "toast"; d.textContent = msg; document.body.appendChild(d); setTimeout(() => d.remove(), 2500); }
  // T-025 講座一覧：全体と週ごとの完了数・有料/無料・準備中（言語別）・次の未完了Dayを強調・チェック途中の数（端末内の記録だけ）
  function courseView() {
    const p = prog(), total = D.curriculum.days.length, done = doneDays();
    const ready = new Map(D.lessons.map((l) => [l.day, l]));
    const next = [...D.lessons].sort((a, b) => a.day - b.day).find((l) => p[l.day] !== true);
    const sum = T.cr_summary.replace("{n}", done).replace("{N}", total).replace("{m}", ready.size);
    const item = (d) => {
      const l = ready.get(d.day), fin = p[d.day] === true, isNext = next && next.day === d.day;
      const c = l && !l._stub && !fin ? ckOf(l).length : 0, N = l ? (l.checklist || []).length : 0;
      const qz = l && lessonOpen(l) ? qzOf(l) : null;
      const cls = [fin ? "done" : "", isNext ? "next" : "", l ? "" : "soon"].filter(Boolean).join(" ");
      const tags = (l ? `<span class="tag ${l.access === "free" ? "free" : "paid"}">${l.access === "free" ? T.free : T.paid}</span>` : `<span class="tag">${T.cr_soon}</span>`) +
        (fin ? ` <span class="tag free">${T.completed}</span>` : "") + (c ? ` <span class="tag ck">${T.cr_ck.replace("{n}", c).replace("{N}", N)}</span>` : "") +
        (qz ? ` <span class="tag qz">${T.qz_tag.replace("{n}", qz.s).replace("{N}", qz.n)}</span>` : "") +
        (isNext ? ` <span class="tag nx" id="crNext">${T.cr_next}</span>` : "");
      return `<li class="${cls}" data-day="${d.day}">${l ? `<a href="#/lesson/${d.day}">` : "<span>"}<b>${T.day} ${d.day}</b> ${esc(d.title)}${l ? "</a>" : "</span>"} <span class="muted">→ ${esc(d.deliverable)}</span> ${tags}</li>`;
    };
    return `<h1>${esc(D.curriculum.title)}</h1><p>${esc(D.curriculum.audience)} ・ ${esc(D.curriculum.time_per_day)}</p>
      <p class="rs-bar"><label for="crBar" id="crSum">${sum}</label> <progress id="crBar" max="${total}" value="${done}">${done} / ${total}</progress></p>` +
      D.curriculum.weeks.map((w) => {
        const ds = D.curriculum.days.filter((d) => d.week === w.week), wd = ds.filter((d) => p[d.day] === true).length;
        return `<h2>Week ${w.week}｜${esc(w.title)} <span class="muted wk" data-week="${w.week}">${T.cr_week.replace("{n}", wd).replace("{N}", ds.length)}</span></h2><ol class="days">` + ds.map(item).join("") + "</ol>";
      }).join("");
  }
  function videoTag(id, kind) {
    const v = D.video_files[id];
    if (!v) return "";
    return `<h2>${kind === "short" ? T.short : T.video}</h2><video controls preload="none" playsinline poster="${v.poster}" class="${kind}"><source src="${v.src}" type="video/mp4">${v.vtt ? `<track kind="subtitles" src="${v.vtt}" srclang="${LANG}" default>` : ""}</video>`;
  }
  // T-023 教材ページの前後移動：前の教材・次の教材（有料Dayは表示を付ける）・未作成Dayは準備中・講座一覧へ。完了済みなら「次の教材」を強調
  function lessonNav(l) {
    const ls = [...D.lessons].sort((a, b) => a.day - b.day), i = ls.findIndex((x) => x.day === l.day);
    const prev = ls[i - 1], next = ls[i + 1], total = D.curriculum.days.length;
    const paid = (x) => x.access === "free" ? "" : ` <span class="tag paid">${T.ln_paid}</span>`;
    const link = (x, id, label, cls) => `<a class="btn ${cls}" id="${id}" href="#/lesson/${x.day}" rel="${id === "lnPrev" ? "prev" : "next"}"><small>${label}</small><br>${T.day} ${x.day}｜${esc(x.title)}${paid(x)}</a>`;
    return `<nav class="lnav" id="lnav" aria-label="${T.ln_label}">
      ${prev ? link(prev, "lnPrev", "← " + T.ln_prev, "ghost") : "<span></span>"}
      ${next ? link(next, "lnNext", T.ln_next + " →", prog()[l.day] === true ? "" : "ghost")
        : `<p class="muted" id="lnSoon">${l.day < total ? T.ln_soon.replace("{d}", l.day + 1) : T.ln_last}</p>`}
      <a class="lnc" id="lnCourse" href="#/course">${T.ln_course}</a></nav>`;
  }
  function lessonView(day) {
    const l = D.lessons.find((x) => String(x.day) === day);
    if (!l) return notFoundView(day);
    track("view_lesson", { day: l.day });
    const unlocked = lessonOpen(l);
    const st = D.common_steps;
    const head = `<div class="row"><span class="tag ${l.access === "free" ? "free" : "paid"}">${l.access === "free" ? T.free : T.paid}</span><span class="tag">${l.minutes}${T.min}</span><span class="muted">${T.version} ${esc(l.version)}</span></div>
      <h1>${T.day} ${l.day}｜${esc(l.title)}</h1><p>${esc(l.problem)}</p>
      <div class="ba"><div><h3>${T.before}</h3><p>${esc(l.before)}</p></div><div><h3>${T.after}</h3><p>${esc(l.after)}</p></div></div>
      <dl class="meta"><dt>${T.deliverable}</dt><dd>${esc(l.deliverable)}</dd><dt>${T.tools}</dt><dd>${esc(l.tools.join(" / "))}</dd><dt>${T.plan}</dt><dd>${esc(l.plan)}</dd></dl>`;
    if (!unlocked) return head + `<p class="notice">${T.locked}</p><p><a class="sc-link" href="#/countries">${T.sc_link}</a></p><a class="btn ghost" href="../../landing-page/${LANG}/index.html">${T.openlp}</a>` + lessonNav(l);
    const mp = D.prompts.find((p) => p.id === l.main_prompt);
    const done = !!prog()[l.day];
    return head + `<details class="toc" id="toc"><summary>${T.tc_title}</summary><ol id="tocList"></ol></details><button class="btn" type="button" id="tocBack" hidden>${T.tc_back}</button>` + videoTag(l.videos.explainer, "explainer") +
      `<h2>${T.glossary}</h2><dl class="gl">${l.glossary.map((g) => `<dt>${esc(g.term)}</dt><dd>${esc(g.plain)}</dd>`).join("")}</dl><p><a href="#/glossary" id="glAll">${T.gl_all} →</a></p>
      <h2>${T.keypoints}</h2><ul>${l.key_points.map((k) => `<li>${esc(k)}</li>`).join("")}</ul>
      <h2>${T.steps}</h2><ol class="steps">${[...st.open_ai, ...l.steps].map((s) => `<li><b>${esc(s.action)}</b><br><span>${esc(s.detail)}</span>${s.send ? `<div class="sub"><b>${T.send_how}</b><ol type="a">${st.paste_and_send.map((x) => `<li><b>${esc(x.action)}</b><br><span>${esc(x.detail)}</span></li>`).join("")}</ol></div>` : ""}</li>`).join("")}</ol>
      <p class="muted">${esc(st.ui_note)}</p><p class="notice">${T.privacy}: ${esc(st.privacy)}</p>
      ${mp && !mp._stub ? `<h2>${T.full}｜${mp.id}</h2><pre class="code">${esc(level1(mp))}</pre><button class="btn" id="copyMain">${T.copy}</button> <a href="#/p/${mp.id}">${T.form} →</a>
      <h2>${T.output_ex}</h2><div class="out">${md(mp.output_example)}</div>` : ""}
      <h2>${T.samples}</h2><p class="muted">${T.sm_intro}</p>${l.sample_data.map((f) => sampleBox(f, false)).join("")}
      <h2>${T.checklist}</h2>${(() => { const c = ckOf(l); return `<p class="muted">${T.ck_note}</p><ul class="ck" id="ck">${l.checklist.map((x, i) => `<li><label><input type="checkbox" data-ck="${i}"${c.includes(i) ? " checked" : ""}> ${esc(x)}</label></li>`).join("")}</ul>
      <p id="ckCount" role="status" aria-live="polite"></p><p><button class="btn ghost" id="ckReset" type="button">${T.ck_reset}</button></p>`; })()}
      <h2>${T.mistakes}</h2><dl class="gl">${[...l.mistakes, ...st.recover].map((m) => `<dt>${esc(m.problem)}</dt><dd>${esc(m.fix)}</dd>`).join("")}</dl>
      <h2>${T.advanced}</h2>${l.advanced_prompts.map((a, i) => `<h3>${esc(a.title)}</h3><pre class="code">${esc(a.prompt)}</pre><button class="btn ghost" data-adv="${i}">${T.copy}</button>`).join("")}
      ${videoTag(l.videos.short, "short")}
      <h2>${T.quiz}</h2><p class="muted">${T.qz_note}</p><p class="muted" id="qzLast" hidden></p><form id="quiz">${l.quiz.map((q, i) => `<fieldset><legend>${i + 1}. ${esc(q.q)}</legend>${q.choices.map((c, j) => `<label><input type="radio" name="q${i}" value="${j}"> ${esc(c)}</label>`).join("<br>")}<p class="res" id="r${i}"></p></fieldset>`).join("")}<p id="qzScore" role="status" aria-live="polite"></p><button class="btn" type="submit">${T.answer}</button> <button class="btn ghost" type="button" id="qzRetry" hidden>${T.qz_retry}</button></form>
      <p><button class="btn" id="done">${done ? T.undone : T.done}</button></p>` + lessonNav(l);
  }
  // T-033 教材ページの目次：見出し（h2）から自動で作り、押すとその見出しへ移動。目次が画面の上に隠れたら「目次へ」を出す。
  // URL の # は画面の切り替えに使っているため、リンクではなくボタンで移動する（端末内のみ・通信なし）
  let tocScroll = null;
  function bindToc() {
    if (tocScroll) { window.removeEventListener("scroll", tocScroll); tocScroll = null; }
    const toc = $("#toc"), back = $("#tocBack");
    if (!toc) return;
    const go = (el, focusEl) => {
      const hd = $("header"), off = hd && getComputedStyle(hd).position === "sticky" ? hd.offsetHeight : 0; // PC は上部メニューが固定表示
      window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - off - 8);
      focusEl.focus({ preventScroll: true });
    };
    document.querySelectorAll("main h2").forEach((h) => {
      const li = document.createElement("li"), b = document.createElement("button");
      b.type = "button"; b.className = "link"; b.textContent = h.textContent;
      h.tabIndex = -1;
      b.onclick = () => go(h, h);
      li.appendChild(b); $("#tocList").appendChild(li);
    });
    toc.open = window.innerWidth > 600; // スマホでは閉じておき、本文を先に見せる
    back.onclick = () => { toc.open = true; go(toc, $("summary", toc)); };
    tocScroll = () => { back.hidden = toc.getBoundingClientRect().bottom > 0; };
    window.addEventListener("scroll", tocScroll, { passive: true });
    tocScroll();
  }
  function bindLesson(day) {
    const l = D.lessons.find((x) => String(x.day) === day);
    if (!l || !$("#done")) return;
    const mp = D.prompts.find((p) => p.id === l.main_prompt);
    if ($("#copyMain")) $("#copyMain").onclick = (e) => copyText(level1(mp), e.target, { id: mp.id, level: 1, day: l.day });
    document.querySelectorAll("[data-adv]").forEach((b) => (b.onclick = (e) => copyText(l.advanced_prompts[+b.dataset.adv].prompt, e.target, { day: l.day, adv: b.dataset.adv })));
    const ckUpd = () => {
      const c = ckOf(l), n = c.length, N = l.checklist.length, el = $("#ckCount");
      el.textContent = T.ck_count.replace("{n}", n).replace("{N}", N) + (n === N && !prog()[l.day] ? " " + T.ck_all : "");
      el.className = n === N ? "res ok" : "muted";
    };
    document.querySelectorAll("[data-ck]").forEach((b) => (b.onchange = () => {
      const i = +b.dataset.ck, c = ckOf(l).filter((x) => x !== i);
      if (b.checked) c.push(i);
      ckSave(l, c); ckUpd();
      if (c.length === l.checklist.length) track("checklist_all", { day: l.day });
    }));
    $("#ckReset").onclick = () => { ckSave(l, []); document.querySelectorAll("[data-ck]").forEach((b) => (b.checked = false)); ckUpd(); };
    ckUpd();
    $("#done").onclick = () => { const p = prog(); p[l.day] = !p[l.day]; store.set("progress", p); track("progress", { day: l.day, done: p[l.day] });
      const open = $("#toc").open, top = $("#done").getBoundingClientRect().top; // 再描画で目次や採点結果の高さが変わっても、押したボタンの位置を保つ
      route(); $("#toc").open = open;
      window.scrollBy(0, $("#done").getBoundingClientRect().top - top); $("#done").focus({ preventScroll: true });
    };
    // T-030 理解度テスト：未回答は答えを見せずに知らせる・全問回答で点数を表示して保存・もう一度解く・前回の結果を表示
    const showLast = () => { const e = qzOf(l), x = $("#qzLast"); x.hidden = !e; x.textContent = e ? T.qz_last.replace("{n}", e.s).replace("{N}", e.n) : ""; };
    const setRes = (i, text, cls) => { $("#r" + i).textContent = text; $("#r" + i).className = "res" + (cls ? " " + cls : ""); };
    const setScore = (text, cls) => { $("#qzScore").textContent = text; $("#qzScore").className = cls || ""; };
    showLast();
    $("#quiz").onsubmit = (e) => {
      e.preventDefault();
      let score = 0;
      const left = [], N = l.quiz.length;
      l.quiz.forEach((q, i) => {
        const x = document.querySelector(`input[name=q${i}]:checked`);
        if (!x) { left.push(i); setRes(i, T.qz_un, "ng"); return; }
        const ok = +x.value === q.answer; score += ok;
        setRes(i, (ok ? "✓ " + T.correct : "✗ " + T.wrong) + "：" + q.explain, ok ? "ok" : "ng");
      });
      $("#qzRetry").hidden = false;
      if (left.length) { setScore(T.qz_left.replace("{n}", left.length), "res ng"); $(`input[name=q${left[0]}]`).focus(); return; }
      setScore(T.qz_score.replace("{n}", score).replace("{N}", N) + (LANG === "ja" ? "。" : ". ") + (score === N ? T.qz_all : T.qz_review), "res " + (score === N ? "ok" : "ng"));
      const all = quizzes(); all[l.day] = { v: l.version, s: score, n: N }; store.set("quiz", all); showLast();
      track("quiz", { day: l.day, score, total: N });
    };
    // 答えを選び直したら、その問題の古い判定と点数を消す（判定と選択の食い違いを防ぐ）
    $("#quiz").onchange = (e) => { const m = /^q(\d+)$/.exec(e.target.name || ""); if (m) { setRes(m[1], ""); setScore(""); } };
    $("#qzRetry").onclick = () => { $("#quiz").reset(); l.quiz.forEach((_, i) => setRes(i, "")); setScore(""); $("#qzRetry").hidden = true; $("input[name=q0]").focus(); };
  }
  // T-028 用語集（#/glossary）：表示できる教材の「用語の説明」を教材の順に集約。同じ用語（NFKC・大小文字のゆれを同一視）は1つにまとめ、
  // 説明が同じなら出てくるDayを並べ、違えば説明ごとに表示。検索は全角/半角・大小文字を同一視しスペース区切りはAND。有料で未解除の教材の用語は出さない（端末内のみ・通信なし）
  function glossaryEntries() {
    const m = new Map();
    [...D.lessons].sort((a, b) => a.day - b.day).filter(lessonOpen).forEach((l) => (l.glossary || []).forEach((g) => {
      const k = norm(g.term); if (!k) return;
      let e = m.get(k); if (!e) m.set(k, (e = { term: g.term, defs: [] }));
      let d = e.defs.find((x) => norm(x.plain) === norm(g.plain)); if (!d) e.defs.push((d = { plain: g.plain, days: [] }));
      if (!d.days.includes(l.day)) d.days.push(l.day);
    }));
    return [...m.values()];
  }
  const dayRanges = (ds) => { // [3,4,5,7] → "Day 3〜5, Day 7"
    const out = []; let a = null, b = null;
    const push = () => { if (a != null) out.push(a === b ? `${T.day} ${a}` : `${T.day} ${a}${LANG === "ja" ? "〜" : "–"}${b}`); };
    ds.forEach((d) => { if (b != null && d === b + 1) b = d; else { push(); a = b = d; } }); push();
    return out.join(LANG === "ja" ? "・" : ", ");
  };
  function glossaryView(q) {
    const all = glossaryEntries(), words = norm(q.get("q")).split(/\s+/).filter(Boolean);
    const list = all.filter((e) => !words.length || ((h) => words.every((w) => h.includes(w)))(norm(e.term + " " + e.defs.map((d) => d.plain).join(" "))));
    const locked = D.lessons.filter((l) => !lessonOpen(l)).map((l) => l.day).sort((a, b) => a - b);
    const item = (e) => `<dt>${esc(e.term)}</dt>` + e.defs.map((d) => `<dd>${esc(d.plain)}<br><span class="muted">${T.gl_from}: ${d.days.map((n) => `<a href="#/lesson/${n}">${T.day} ${n}</a>`).join(" ")}</span></dd>`).join("");
    return `<h1>${T.gl_nav}</h1><p class="muted">${T.gl_intro}</p>
      <div class="filters"><input type="search" data-f="q" placeholder="${T.gl_search}" aria-label="${T.gl_search}" value="${esc(q.get("q") || "")}"></div>
      <p class="muted" id="glCount" aria-live="polite">${T.gl_count.replace("{n}", list.length).replace("{N}", all.length)}${words.length ? ` <a href="#/glossary" id="glClear">${T.ps_clear}</a>` : ""}</p>
      ${list.length ? `<dl class="gl glx" id="gl">${list.map(item).join("")}</dl>` : `<div id="glNone"><p>${T.gl_none}</p><p class="muted">${T.gl_hint}</p></div>`}
      ${locked.length ? `<p class="notice" id="glLocked">${T.gl_locked.replace("{d}", dayRanges(locked))}</p>` : ""}`;
  }
  // T-038 販売予定の国の確認（#/countries）：許可リスト方式（data/sales_countries.json）。一覧にない国はすべて「販売予定なし」。
  // 国名は Intl.DisplayNames で表示言語に合わせる。英語名・国コード・別名でも検索でき、ひらがなはカタカナとして探す。入力は保存・送信・記録しない
  const kana = (s) => norm(s).replace(/[\u3041-\u3096]/g, (c) => String.fromCharCode(c.charCodeAt(0) + 0x60));
  const canSell = (code) => D.sales.allow.includes(code);
  let countryCache = null;
  function countries() {
    if (countryCache) return countryCache;
    const names = (l) => { try { const dn = new Intl.DisplayNames([l], { type: "region" }); return (c) => dn.of(c); } catch (e) { return (c) => c; } };
    const own = names(LANG), eng = names("en");
    return (countryCache = D.sales.all.map((c) => ({ code: c, name: own(c), keys: [own(c), eng(c), ...(D.sales.aliases[c] || [])].map(kana) }))
      .sort((a, b) => a.name.localeCompare(b.name, LANG)));
  }
  function countryResult(text) {
    const kw = kana(text), all = countries();
    // 2文字の英字は国コードを優先（「US」で Australia などを出さない）。該当コードがなければ名前で探す
    const byCode = /^[a-z]{2}$/.test(kw) ? all.filter((c) => c.code.toLowerCase() === kw || c.keys.includes(kw)) : [];
    const hit = byCode.length ? byCode : all.filter((c) => c.keys.some((k) => k.includes(kw)));
    const row = (c) => `<li data-cc="${c.code}"><span>${esc(c.name)}</span> <span class="tag ${canSell(c.code) ? "free" : "paid"}">${canSell(c.code) ? T.sc_yes : T.sc_no}</span></li>`;
    if (!kw) return "";
    return hit.length ? `<p class="muted" id="scCount">${T.sc_count.replace("{n}", hit.length)}</p><ul class="cc">${hit.map(row).join("")}</ul>${hit.some((c) => !canSell(c.code)) ? `<p id="scWhy">${T.sc_no_why}</p>` : ""}` : `<p id="scNone">${T.sc_none}</p>`;
  }
  function countriesView() {
    const plan = countries().filter((c) => canSell(c.code));
    return `<h1>${T.sc_title}</h1><p>${T.sc_intro}</p><p class="notice" id="scDraft">${T.sc_draft}</p>
      <div class="filters"><input type="search" id="scQ" placeholder="${T.sc_search}" aria-label="${T.sc_search}" autocomplete="off"></div>
      <p class="muted">${T.sc_priv}</p>
      <div id="scResult" aria-live="polite"></div>
      <details id="scAll"><summary>${T.sc_list.replace("{n}", plan.length)}</summary><ul class="cc cols">${plan.map((c) => `<li>${esc(c.name)}</li>`).join("")}</ul></details>
      <p><a class="btn ghost" href="../../landing-page/${LANG}/index.html">${T.openlp}</a></p>`;
  }
  function bindCountries() { // 結果だけを書き換える（URL にも残さない・日本語変換中の入力を壊さない）
    $("#scQ").oninput = (e) => { $("#scResult").innerHTML = countryResult(e.target.value); };
  }
  // T-034 サンプルファイル：説明・使う教材・中身の表示（CSVは表）・中身のコピー・ダウンロード。教材ページでも同じ表示を使う（端末内のみ・通信なし）
  function parseCsv(text) { // 引用符（"a,b" と ""）に対応した最小限の CSV 読み取り
    const rows = [[]]; let cell = "", quoted = false;
    for (let i = 0; i < text.length; i++) {
      const c = text[i];
      if (quoted) { if (c !== '"') cell += c; else if (text[i + 1] === '"') { cell += c; i++; } else quoted = false; }
      else if (c === '"') quoted = true;
      else if (c === ",") { rows[rows.length - 1].push(cell); cell = ""; }
      else if (c === "\n") { rows[rows.length - 1].push(cell); cell = ""; rows.push([]); }
      else if (c !== "\r") cell += c;
    }
    rows[rows.length - 1].push(cell);
    return rows.filter((r) => r.length > 1 || r[0] !== "");
  }
  function sampleBox(f, showDays) {
    const s = D.samples[f];
    const body = /\.csv$/.test(f)
      ? `<div class="tbl" tabindex="0"><table>${parseCsv(s.text).map((r, i) => `<tr>${r.map((c) => (i ? `<td>${esc(c)}</td>` : `<th scope="col">${esc(c)}</th>`)).join("")}</tr>`).join("")}</table></div>`
      : `<pre class="code" tabindex="0">${esc(s.text)}</pre>`;
    const days = D.lessons.filter((l) => l.sample_data && l.sample_data.includes(f)).map((l) => l.day).sort((a, b) => a - b);
    const used = days.length ? `${T.sm_used}: ${days.map((n) => `<a href="#/lesson/${n}">${T.day} ${n}</a>`).join(" ")}` : T.sm_unused;
    return `<section class="smp" data-file="${esc(f)}"><h3>${esc(s.title)}</h3><p class="id">${esc(f)}</p><p>${esc(s.note)}</p>${showDays ? `<p class="muted">${used}</p>` : ""}
      <details><summary>${T.sm_show}</summary>${body}</details>
      <div class="cta"><button class="btn" type="button" data-smp="${esc(f)}" aria-label="${T.sm_copy}: ${esc(s.title)}">${T.sm_copy}</button><a class="btn ghost" href="${D.sample_base}${f}" download aria-label="${T.sample_dl}: ${esc(s.title)}">${T.sample_dl}</a></div></section>`;
  }
  function bindSamples() {
    document.querySelectorAll("[data-smp]").forEach((b) => (b.onclick = () => copyText(D.samples[b.dataset.smp].text, b, { sample: b.dataset.smp })));
  }
  function samplesView() {
    return `<h1>${T.samples}</h1><p>${T.sm_intro}</p><p class="muted">${T.demo_note}</p>${D.sample_files.map((f) => sampleBox(f, true)).join("")}`;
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
  // ---- T-017 学習データの書き出し・読み込み・消去（端末内だけで完結。通信なし） ----
  // 書き出すもの：進捗・お気に入り・ご意見。購入状態（unlock）・利用ログ・同意は対象外（読み込みでも無視）
  const BK_SCHEMA = "aiw-backup/1", MAX_DAY = 28, MAX_FB = 500, MAX_FB_LEN = 4000;
  function exportData() {
    return { schema: BK_SCHEMA, exported_at: new Date().toISOString(), lang: LANG, progress: prog(), checks: checks(), quiz: quizzes(), favorites: favs(), feedback: store.get("feedback", []) };
  }
  // 検査してから取り込む。1つでも形が違えば何も変更しない（null を返す）。中身の個別要素は不正なら読み飛ばす
  function importData(obj) {
    if (!obj || typeof obj !== "object" || Array.isArray(obj) || obj.schema !== BK_SCHEMA) return null;
    const ck = obj.checks == null ? {} : obj.checks;
    if (typeof ck !== "object" || Array.isArray(ck)) return null;
    const qz = obj.quiz == null ? {} : obj.quiz; // T-030 以前に書き出したファイルには無い
    if (typeof qz !== "object" || Array.isArray(qz)) return null;
    const pr = obj.progress == null ? {} : obj.progress, fv = obj.favorites == null ? [] : obj.favorites, fb = obj.feedback == null ? [] : obj.feedback;
    if (typeof pr !== "object" || Array.isArray(pr) || !Array.isArray(fv) || !Array.isArray(fb)) return null;
    const ids = new Set(D.prompts.map((p) => p.id));
    let skipped = 0;
    const p = prog(), f = favs(), cur = store.get("feedback", []), seen = new Set(cur.map((x) => x.t + "|" + x.text));
    const add = { p: 0, f: 0, b: 0 };
    Object.keys(pr).forEach((k) => {
      const d = Number(k);
      if (!(Number.isInteger(d) && d >= 1 && d <= MAX_DAY && String(d) === k) || typeof pr[k] !== "boolean") { skipped++; return; }
      if (pr[k] && !p[d]) { p[d] = true; add.p++; }
    });
    const cks = checks(); // チェックは同じ版どうしなら和集合、版が違えば読み込んだ側（新しい端末の記録がない場合のみ）
    Object.keys(ck).forEach((k) => {
      const d = Number(k), e = ck[k];
      if (!(Number.isInteger(d) && d >= 1 && d <= MAX_DAY && String(d) === k) || !e || typeof e.v !== "string" || e.v.length > 20 || !Array.isArray(e.c)
        || !e.c.every((i) => Number.isInteger(i) && i >= 0 && i < MAX_CK)) { skipped++; return; }
      const cur0 = cks[d], base = cur0 && cur0.v === e.v ? cur0.c : cur0 ? null : [];
      if (base === null) return;
      cks[d] = { v: e.v, c: [...new Set([...base, ...e.c])].sort((a, b) => a - b) };
    });
    const qzs = quizzes(); // この端末に結果がある日はそのまま残す
    Object.keys(qz).forEach((k) => {
      const d = Number(k), e = qz[k];
      if (!(Number.isInteger(d) && d >= 1 && d <= MAX_DAY && String(d) === k) || !e || typeof e.v !== "string" || e.v.length > 20
        || !Number.isInteger(e.n) || e.n < 1 || e.n > MAX_QZ || !Number.isInteger(e.s) || e.s < 0 || e.s > e.n) { skipped++; return; }
      if (!qzs[d]) qzs[d] = { v: e.v, s: e.s, n: e.n };
    });
    fv.forEach((id) => { if (typeof id !== "string" || !ids.has(id)) { skipped++; return; } if (!f.includes(id)) { f.push(id); add.f++; } });
    fb.slice(0, MAX_FB).forEach((x) => {
      if (!x || typeof x.text !== "string" || !x.text.trim() || x.text.length > MAX_FB_LEN || typeof x.t !== "string" || isNaN(Date.parse(x.t))) { skipped++; return; }
      const key = x.t + "|" + x.text;
      if (seen.has(key)) return;
      seen.add(key); cur.push({ t: x.t, lang: typeof x.lang === "string" ? x.lang.slice(0, 8) : LANG, text: x.text, share: false }); add.b++;
    });
    skipped += Math.max(0, fb.length - MAX_FB);
    store.set("progress", p); store.set("checks", cks); store.set("quiz", qzs); store.set("fav", f); store.set("feedback", cur);
    track("import", { added: add.p + add.f + add.b });
    return { ...add, skipped };
  }
  function resetData() {
    ["progress", "checks", "quiz", "fav", "feedback", "events", "sent_until"].forEach((k) => { try { localStorage.removeItem("aiw:" + k); } catch (e) { /* ignore */ } });
    try { Object.keys(sessionStorage).filter((k) => k.startsWith("aiw:draft:")).forEach((k) => sessionStorage.removeItem(k)); } catch (e) { /* ignore */ }
  }
  function myDataView() {
    const p = prog(), done = Object.keys(p).filter((k) => p[k]).length;
    return `<h1>${T.mydata}</h1><p>${T.md_intro}</p>
      <dl class="meta" id="mdCounts"><dt>${T.md_has}</dt><dd>${T.progress} ${done} / ${MAX_DAY} ・ ${T.md_ck} ${Object.keys(checks()).length} ・ ${T.favorites} ${favs().length} ・ ${T.md_fb} ${store.get("feedback", []).length}</dd></dl>
      <p><button class="btn" id="mdExport">${T.md_export}</button></p><p class="muted">${T.md_file_note}</p>
      <h2>${T.md_import}</h2><p class="muted">${T.md_import_note}</p>
      <label class="btn ghost" for="mdFile">${T.md_import}</label><input type="file" id="mdFile" accept="application/json,.json" class="vh">
      <p id="mdMsg" role="status" aria-live="polite"></p>
      <h2>${T.md_reset}</h2><p><button class="btn ghost" id="mdReset">${T.md_reset}</button></p>
      <div id="mdConfirm" class="notice" hidden><p>${T.md_reset_q}</p><button class="btn" id="mdResetYes">${T.md_reset_yes}</button> <button class="btn ghost" id="mdResetNo">${T.md_reset_no}</button></div>`;
  }
  function bindMyData() {
    const msg = (t, ok) => { const m = $("#mdMsg"); m.textContent = t; m.className = ok ? "res ok" : "res ng"; };
    $("#mdExport").onclick = () => {
      const blob = new Blob([JSON.stringify(exportData(), null, 1)], { type: "application/json" });
      const a = document.createElement("a"); a.href = URL.createObjectURL(blob);
      a.download = `aiworks-backup-${new Date().toISOString().slice(0, 10)}.json`;
      document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
      track("export");
    };
    $("#mdFile").onchange = (e) => {
      const file = e.target.files && e.target.files[0];
      if (!file) return;
      if (file.size > 2 * 1024 * 1024) { msg(T.md_bad, false); return; }
      const rd = new FileReader();
      rd.onload = () => {
        let r = null;
        try { r = importData(JSON.parse(rd.result)); } catch (err) { r = null; }
        const keep = r ? T.md_ok.replace("{p}", r.p).replace("{f}", r.f).replace("{b}", r.b) + (r.skipped ? " " + T.md_skip.replace("{n}", r.skipped) : "") : T.md_bad;
        if (r) { route(); }
        msg(keep, !!r);
      };
      rd.readAsText(file);
    };
    $("#mdReset").onclick = () => { $("#mdConfirm").hidden = false; $("#mdResetYes").focus(); };
    $("#mdResetNo").onclick = () => { $("#mdConfirm").hidden = true; $("#mdReset").focus(); };
    $("#mdResetYes").onclick = () => { resetData(); route(); msg(T.md_reset_done, true); };
  }
  const homeTitle = document.title;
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
    else if (parts[0] === "glossary") html = glossaryView(q);
    else if (parts[0] === "lesson") html = lessonView(parts[1]);
    else if (parts[0] === "countries") html = countriesView();
    else if (parts[0] === "samples") html = samplesView();
    else if (parts[0] === "favorites") html = favView();
    else if (parts[0] === "feedback") html = fbView();
    else if (parts[0] === "mydata") html = myDataView();
    else html = notFoundView();
    $("#app").innerHTML = nav() + `<main>${html}</main><footer>${esc(D.footer)}</footer>`;
    // T-036 画面ごとのタイトル：タブ・閲覧履歴・ブックマークで見分けられるようにする。ホームは商品名のまま
    const h1 = $("main h1");
    document.title = parts.length && h1 ? `${parts[0] === "course" ? T.course + "｜" : ""}${h1.textContent} | ${T.brand}` : homeTitle; // 講座一覧の見出しはホームのタイトルと同じ商品名のため、先に画面名を付ける
    track("page", { path: path || "/" });
    if (parts[0] === "p") bindPrompt(parts[1]);
    bindToc(); // 教材以外の画面では前の監視を外すだけ
    bindSamples(); // サンプルファイル画面と教材ページ
    if (parts[0] === "lesson") bindLesson(parts[1]);
    if (parts[0] === "prompts" || parts[0] === "glossary") document.querySelectorAll("[data-f]").forEach((el) => {
      const apply = (ev) => {
        if (ev.isComposing) return; // T-038 日本語変換の途中で画面を描き直すと「gぎぎn…」のように文字が重複するため、確定（compositionend）まで待つ
        const nq = new URLSearchParams();
        document.querySelectorAll("[data-f]").forEach((x) => x.value && nq.set(x.dataset.f, x.value));
        history.replaceState(null, "", `#/${parts[0]}` + (nq.toString() ? "?" + nq.toString() : ""));
        const pos = el.selectionStart;
        route();
        const ne = document.querySelector(`[data-f="${el.dataset.f}"]`);
        if (ne && ne.tagName === "INPUT") { ne.focus(); try { ne.setSelectionRange(pos, pos); } catch (e) { /* ignore */ } }
      };
      el.onchange = el.oninput = apply;
      el.addEventListener("compositionend", apply); // oncompositionend というプロパティは無いため addEventListener を使う
    });
    if (parts[0] === "countries") bindCountries();
    if (parts[0] === "feedback") bindFeedback();
    if (parts[0] === "mydata") bindMyData();
  }
  if (new URLSearchParams(location.search).get("demo") === "1") store.set("unlock", true); // QA 用（本番の購入判定はサーバー側で実装予定）
  // T-023 画面移動（リンク・戻る）では先頭から表示する。完了ボタン・絞り込みなど同じ画面の再描画では位置を保つ
  window.addEventListener("hashchange", () => {
    route(); window.scrollTo(0, 0);
    const h1 = $("main h1"); if (h1) { h1.tabIndex = -1; h1.focus({ preventScroll: true }); } // T-036 読み上げ・キーボード操作を新しい画面の見出しから始める
  });
  route();
  if (window.AIWPrivacy) window.AIWPrivacy.flush(LANG); // 同意かつ送信先設定時のみ。未接続なら何もしない
})();
