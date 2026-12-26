#!/usr/bin/env python3
"""Webアプリ・LPのスモークテスト（実ブラウザ）。PC と スマートフォン幅で主要機能を確認する。"""
import csv, json, os, re, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parents[1]
CHROME = os.environ.get("AIW_CHROME", "/usr/bin/google-chrome")
results, errors = [], []
SITE = ROOT / "dist" / "site"
# 公開用サイト（preview）を毎回組み立ててから検査する（CI でも単独で動くように）
site_rc = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_site.py")], capture_output=True, text=True).returncode

def check(name, cond):
    results.append((name, bool(cond)))
    if not cond: errors.append(name)

with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
    for lang, word in (("ja", "銀行"), ("en", "bank")):
        for vw, vh, tag in ((1280, 900, "pc"), (390, 844, "mobile")):
            ctx = br.new_context(viewport={"width": vw, "height": vh})
            pg = ctx.new_page(); js_err = []
            pg.on("pageerror", lambda e: js_err.append(str(e)))
            net = []  # T-009: 送信先未接続の間は外部へ一切通信しない
            pg.on("request", lambda r: net.append(r.url) if r.url.startswith(("http:", "https:")) else None)
            base = (ROOT / "web-app" / lang / "index.html").as_uri()
            pg.goto(base + "#/"); pg.wait_for_selector("main")
            check(f"{lang}/{tag} home renders", pg.locator(".card").count() >= 6)
            check(f"{lang}/{tag} no horizontal overflow", pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            # ---- T-020 ホームの「続きから学ぶ」：次の未完了Day・チェック途中の数・進捗バー（端末内の記録だけ） ----
            check(f"{lang}/{tag} resume box starts at Day 1", pg.locator("#resume").count() == 1 and pg.get_attribute("#rsGo", "href") == "#/lesson/1"
                  and pg.evaluate("document.querySelector('#rsBar').value") == 0 and pg.evaluate("document.querySelector('#rsBar').max") == 28)
            pg.evaluate("localStorage.setItem('aiw:progress', JSON.stringify({'1': true, '99': true, '5': 'yes'})); localStorage.setItem('aiw:checks', JSON.stringify({'2': {v: AIW.lessons.find(l=>l.day===2).version, c: [0, 1]}}))")
            pg.reload(); pg.wait_for_selector("#resume")
            check(f"{lang}/{tag} resume shows next unfinished day with checklist count", pg.get_attribute("#rsGo", "href") == "#/lesson/2"
                  and pg.inner_text("#rsCk").find("2 / ") >= 0 and pg.evaluate("document.querySelector('#rsBar').value") == 1
                  and pg.locator("#resume .notice").count() == 0)
            pg.evaluate("localStorage.setItem('aiw:progress', JSON.stringify({'1': true, '2': true})); localStorage.removeItem('aiw:checks')")
            pg.reload(); pg.wait_for_selector("#resume")
            check(f"{lang}/{tag} resume marks paid next day as locked", pg.get_attribute("#rsGo", "href") == "#/lesson/3"
                  and pg.locator("#resume .notice").count() == 1 and pg.locator("#resume .tag.paid").count() == 1)
            pg.evaluate("localStorage.setItem('aiw:progress', JSON.stringify(Object.fromEntries(AIW.lessons.map(l=>[l.day, true]))))")
            pg.reload(); pg.wait_for_selector("#resume")
            check(f"{lang}/{tag} resume all available days done", pg.locator("#rsGo").count() == 0 and pg.locator("#resume .res.ok").count() == 1
                  and pg.evaluate("document.querySelector('#rsBar').value") == pg.evaluate("AIW.lessons.length")
                  and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            pg.evaluate("localStorage.removeItem('aiw:progress'); localStorage.removeItem('aiw:checks')"); pg.reload(); pg.wait_for_selector("#resume")
            pg.click("#rsGo"); pg.wait_for_selector("#quiz")
            check(f"{lang}/{tag} resume button opens lesson", pg.evaluate("location.hash") == "#/lesson/1")
            pg.goto(base + "#/prompts?q=" + word); pg.wait_for_timeout(200)
            check(f"{lang}/{tag} search finds bank prompt", "ACC-005" in pg.inner_text("main"))
            # ---- T-026 検索：全角/半角・大小文字の同一視、スペース区切りのAND、件数表示、条件クリア、0件時の案内 ----
            total_p = pg.evaluate("AIW.prompts.length")
            pg.goto(base + "#/prompts"); pg.wait_for_selector("#psCount")
            check(f"{lang}/{tag} prompt count shows all, no clear link", pg.locator(".card").count() == total_p and str(total_p) in pg.inner_text("#psCount")
                  and pg.locator("#psClear").count() == 0)
            pg.goto(base + "#/prompts?q=" + "ａｃｃ－００５"); pg.wait_for_selector("#psCount")
            check(f"{lang}/{tag} search full-width matches half-width id", pg.locator(".card").count() == 1 and "ACC-005" in pg.inner_text(".cards"))
            pg.goto(base + "#/prompts"); pg.wait_for_selector("#psCount")
            pg.fill("input[data-f=q]", word + "\u3000" + "acc-005"); pg.wait_for_timeout(150)
            check(f"{lang}/{tag} search multiple words (AND, full-width space)", pg.locator(".card").count() == 1 and "ACC-005" in pg.inner_text(".cards")
                  and pg.inner_text("#psCount").startswith("1") and pg.evaluate("document.activeElement.dataset.f") == "q")
            pg.fill("input[data-f=q]", word + " zzqqxx"); pg.wait_for_timeout(150)
            check(f"{lang}/{tag} search no result shows hint and clear", pg.locator(".card").count() == 0 and pg.locator("#psNone .muted").count() == 1
                  and pg.locator("#psClear").count() == 1 and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            pg.click("#psClear"); pg.wait_for_function("location.hash === '#/prompts'")
            pg.wait_for_function("document.querySelector('input[data-f=q]') && document.querySelector('input[data-f=q]').value === ''")
            check(f"{lang}/{tag} clear filters restores all prompts", pg.locator(".card").count() == total_p and pg.locator("#psClear").count() == 0)
            pg.goto(base + "#/prompts?level=2"); pg.wait_for_timeout(200)
            check(f"{lang}/{tag} difficulty filter", pg.locator(".card").count() >= 1 and "ACC-001" not in pg.inner_text("main"))
            pg.goto(base + "#/p/ACC-008"); pg.wait_for_selector("#pf")
            pg.fill("#f_to", "TEST-RECIPIENT"); pg.fill("#f_facts", "TEST-FACTS-121000")
            pg.click("#pf button[type=submit]"); pg.wait_for_timeout(100)
            built = pg.inner_text("#builtText")
            check(f"{lang}/{tag} form builds prompt", "TEST-RECIPIENT" in built and "TEST-FACTS-121000" in built and "{{" not in built)
            pg.goto(base + "#/lesson/1"); pg.wait_for_selector("#quiz")  # 他画面へ移動しても下書きが残るか
            # ---- T-027 フォーム入力支援：未入力の必須項目を明示・入力で解除・入力例の一括入力・下書き（sessionStorage）・クリア ----
            pg.goto(base + "#/p/ACC-008"); pg.wait_for_selector("#pf")
            check(f"{lang}/{tag} form draft restored after leaving page", pg.input_value("#f_to") == "TEST-RECIPIENT" and pg.input_value("#f_facts") == "TEST-FACTS-121000"
                  and pg.inner_text("#pfMsg") != "" and pg.evaluate("localStorage.getItem('aiw:draft:ACC-008') === null"))
            pg.click("#pfClear")
            check(f"{lang}/{tag} form clear empties fields and draft", pg.input_value("#f_to") == "" and pg.input_value("#f_facts") == "" and pg.locator("#built").is_hidden()
                  and pg.evaluate("sessionStorage.getItem('aiw:draft:ACC-008') === null") and pg.evaluate("document.activeElement.id") == "f_to")
            pg.fill("#f_to", "TEST-RECIPIENT"); pg.click("#pf button[type=submit]")
            req_missing = pg.evaluate("AIW.prompts.find(p=>p.id==='ACC-008').form_fields.filter(f=>f.required && f.type!=='select' && f.key!=='to').map(f=>f.label)")
            err_txt = pg.inner_text("#pfErr") if pg.locator("#pfErr").is_visible() else ""
            check(f"{lang}/{tag} form lists missing required fields and focuses first", len(req_missing) >= 1 and all(l in err_txt for l in req_missing)
                  and pg.evaluate("document.activeElement.id") == "f_facts" and pg.get_attribute("#f_facts", "aria-invalid") == "true"
                  and pg.locator("#built").is_hidden() and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            pg.fill("#f_facts", "X")
            check(f"{lang}/{tag} form error clears when filled", pg.locator("#pfErr").is_hidden() and pg.get_attribute("#f_facts", "aria-invalid") is None)
            pg.click("#pfExample")
            ex = pg.evaluate("AIW.prompts.find(p=>p.id==='ACC-008').input_example")
            check(f"{lang}/{tag} form fill all examples", pg.input_value("#f_to") == ex["to"] and pg.input_value("#f_facts") == ex["facts"]
                  and pg.input_value("#f_type") == ex["type"] and pg.input_value("#f_deadline") == ex.get("deadline", ""))
            pg.click("#pf button[type=submit]"); pg.wait_for_timeout(100)
            built2 = pg.inner_text("#builtText")
            check(f"{lang}/{tag} form builds from examples", ex["facts"] in built2 and ex["type"] in built2 and "{{" not in built2)
            pg.click("#pfClear")
            pg.fill("#f_to", "TEST-RECIPIENT"); pg.fill("#f_facts", "TEST-FACTS-121000"); pg.click("#pf button[type=submit]"); pg.wait_for_timeout(100)
            pg.click("#copyBuilt"); pg.click("#fav")
            pg.goto(base + "#/favorites"); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} favorite saved", "ACC-008" in pg.inner_text("main"))
            pg.goto(base + "#/lesson/1"); pg.wait_for_selector("#quiz")
            check(f"{lang}/{tag} lesson video present", pg.locator("video source").count() >= 1)
            check(f"{lang}/{tag} paste-and-send steps nested in send step", pg.evaluate("""() => {
                const l = AIW.lessons.find(x => x.day === 1), li = [...document.querySelectorAll('ol.steps > li')], n = AIW.common_steps.open_ai.length;
                return li.length === n + l.steps.length && li.every((e, i) => !!e.querySelector('.sub') === !!(l.steps[i - n] || {}).send)
                  && document.querySelectorAll('ol.steps .sub li').length === AIW.common_steps.paste_and_send.length; }""")
                  and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            check(f"{lang}/{tag} quiz retry hidden before answering", pg.locator("#qzRetry").is_hidden())
            pg.check("input[name=q0][value='1']"); pg.click("#quiz button[type=submit]")
            check(f"{lang}/{tag} quiz feedback", "✓" in pg.inner_text("#r0"))
            # ---- T-030 理解度テスト：未回答は答えを見せない・全問回答で点数を保存・もう一度解く・前回の結果・版が変われば無効・講座一覧に表示 ----
            qa = pg.evaluate("AIW.lessons.find(l=>l.day===1).quiz.map(q=>[q.answer, q.choices.length, q.explain])"); nq = len(qa)
            check(f"{lang}/{tag} quiz unanswered flagged without revealing answer", nq >= 2 and all(pg.inner_text(f"#r{i}") and qa[i][2] not in pg.inner_text(f"#r{i}") for i in range(1, nq))
                  and str(nq - 1) in pg.inner_text("#qzScore") and pg.evaluate("document.activeElement.name") == "q1"
                  and pg.evaluate("localStorage.getItem('aiw:quiz') === null") and pg.locator("#qzLast").is_hidden() and pg.locator("#qzRetry").is_visible())
            check(f"{lang}/{tag} quiz radio sits beside its label", pg.evaluate("[...document.querySelectorAll('#quiz input[type=radio]')].every(x => x.getBoundingClientRect().width < 40)"))
            for i, (a, n, _) in enumerate(qa): pg.check(f"input[name=q{i}][value='{a if i else (a + 1) % n}']")
            check(f"{lang}/{tag} quiz changing answer clears old result", pg.inner_text("#r0") == "" and pg.inner_text("#qzScore") == "")
            pg.click("#quiz button[type=submit]")
            nums = lambda sel: sorted(int(x) for x in re.findall(r"\d+", pg.inner_text(sel)))
            check(f"{lang}/{tag} quiz score shown and saved", nums("#qzScore") == [nq - 1, nq] and "✗" in pg.inner_text("#r0") and qa[0][2] in pg.inner_text("#r0")
                  and pg.evaluate("(({v,s,n})=>[v===AIW.lessons.find(l=>l.day===1).version,s,n])(JSON.parse(localStorage.getItem('aiw:quiz'))['1'])") == [True, nq - 1, nq])
            pg.click("#qzRetry")
            check(f"{lang}/{tag} quiz retry clears answers, keeps last result", pg.locator("#quiz input:checked").count() == 0 and pg.inner_text("#r0") == ""
                  and pg.locator("#qzRetry").is_hidden() and nums("#qzLast") == [nq - 1, nq])
            for i, (a, _, _) in enumerate(qa): pg.check(f"input[name=q{i}][value='{a}']")
            pg.click("#quiz button[type=submit]")
            check(f"{lang}/{tag} quiz all correct", "ok" in pg.get_attribute("#qzScore", "class") and nums("#qzScore") == [nq, nq])
            pg.reload(); pg.wait_for_selector("#quiz")
            check(f"{lang}/{tag} quiz last result after reload", nums("#qzLast") == [nq, nq] and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            pg.goto(base + "#/course"); pg.wait_for_selector("#crBar")
            check(f"{lang}/{tag} course shows quiz result", f"{nq}/{nq}" in pg.inner_text("li[data-day='1'] .tag.qz") and pg.locator(".tag.qz").count() == 1
                  and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            qz_saved = pg.evaluate("localStorage.getItem('aiw:quiz')")
            pg.evaluate("localStorage.setItem('aiw:quiz', JSON.stringify({'1': {v: 'old-version', s: 1, n: 3}}))")
            pg.goto(base + "#/lesson/1"); pg.wait_for_selector("#quiz")
            check(f"{lang}/{tag} quiz result ignored when lesson revised", pg.locator("#qzLast").is_hidden())
            pg.evaluate("v => localStorage.setItem('aiw:quiz', v)", qz_saved)
            # ---- T-018 検証チェックリストの保存（端末内・版が変われば外す） ----
            nck = pg.locator("[data-ck]").count()
            check(f"{lang}/{tag} checklist counter starts at 0", nck >= 3 and pg.inner_text("#ckCount").startswith(f"0 / {nck}"))
            pg.check("[data-ck='0']"); pg.check("[data-ck='2']")
            check(f"{lang}/{tag} checklist counter updates", pg.inner_text("#ckCount").startswith(f"2 / {nck}"))
            pg.reload(); pg.wait_for_selector("#quiz")
            check(f"{lang}/{tag} checklist ticks persist after reload", pg.is_checked("[data-ck='0']") and pg.is_checked("[data-ck='2']")
                  and not pg.is_checked("[data-ck='1']") and pg.evaluate("JSON.parse(localStorage.getItem('aiw:checks'))['1'].c.join()") == "0,2")
            for i in range(nck): pg.check(f"[data-ck='{i}']")
            check(f"{lang}/{tag} checklist all done suggests completion", "ok" in (pg.get_attribute("#ckCount", "class") or "")
                  and pg.inner_text("#ckCount").startswith(f"{nck} / {nck}") and len(pg.inner_text("#ckCount")) > len(f"{nck} / {nck}") + 12)
            pg.click("#ckReset")
            check(f"{lang}/{tag} checklist clear", pg.locator("[data-ck]:checked").count() == 0 and pg.evaluate("!('1' in JSON.parse(localStorage.getItem('aiw:checks')))"))
            pg.evaluate("localStorage.setItem('aiw:checks', JSON.stringify({'1': {v: 'old-version', c: [0, 1]}}))"); pg.reload(); pg.wait_for_selector("#quiz")
            check(f"{lang}/{tag} checklist cleared when lesson revised", pg.locator("[data-ck]:checked").count() == 0)
            pg.check("[data-ck='1']")
            pg.click("#done"); pg.goto(base + "#/course"); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} progress tracked", pg.locator("li.done").count() >= 1)
            pg.goto(base + "#/lesson/3"); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} paid lesson locked", pg.locator(".notice").count() >= 1 and pg.locator("#quiz").count() == 0)
            # ---- T-023 教材の前後移動：前/次の教材・有料表示・未作成Dayは準備中・完了済みなら次を強調・移動後は先頭から表示 ----
            check(f"{lang}/{tag} locked lesson has prev/next nav", pg.get_attribute("#lnPrev", "href") == "#/lesson/2"
                  and pg.get_attribute("#lnNext", "href") == "#/lesson/4" and pg.locator("#lnNext .tag.paid").count() == 1
                  and pg.get_attribute("#lnCourse", "href") == "#/course")
            pg.evaluate("localStorage.setItem('aiw:progress', JSON.stringify({}))")
            pg.goto(base + "#/lesson/1"); pg.wait_for_selector("#lnav")
            check(f"{lang}/{tag} first lesson: no prev, next is Day 2", pg.locator("#lnPrev").count() == 0
                  and pg.get_attribute("#lnNext", "href") == "#/lesson/2" and pg.locator("#lnNext .tag.paid").count() == 0
                  and "ghost" in pg.get_attribute("#lnNext", "class"))
            pg.click("#done"); pg.wait_for_selector("#lnav")
            check(f"{lang}/{tag} next lesson emphasized after done", "ghost" not in pg.get_attribute("#lnNext", "class"))
            check(f"{lang}/{tag} lesson nav no overflow", pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            # ---- T-033 教材ページの目次：全見出しを掲載・押すとその見出しへ・「目次へ」で戻る・完了ボタンを押しても位置を保つ ----
            pg.goto(base + "#/lesson/2"); pg.wait_for_selector("#lnPrev"); pg.goto(base + "#/lesson/1"); pg.wait_for_function("!document.querySelector('#lnPrev')")
            check(f"{lang}/{tag} toc lists every section", pg.evaluate("(()=>{const t=[...document.querySelectorAll('#tocList button')].map(b=>b.textContent);const h=[...document.querySelectorAll('main h2')].map(x=>x.textContent);return h.length>=8 && t.join('|')===h.join('|')})()"))
            check(f"{lang}/{tag} toc open on pc, closed on mobile, back button hidden at top", pg.evaluate("document.querySelector('#toc').open") == (tag == "pc") and pg.locator("#tocBack").is_hidden())
            if tag == "mobile": pg.click("#toc summary")
            hits = []
            for i in range(pg.locator("#tocList button").count()):
                pg.evaluate("window.scrollTo(0, 0)"); pg.locator("#tocList button").nth(i).click(); pg.wait_for_timeout(30)
                hits.append(pg.evaluate("""i=>{const h=document.querySelectorAll('main h2')[i],r=h.getBoundingClientRect(),hd=document.querySelector('header').getBoundingClientRect();
                  const end=scrollY+innerHeight>=document.documentElement.scrollHeight-2;return document.activeElement===h && r.top>=Math.max(0,hd.bottom)-1 && (end ? r.bottom<=innerHeight : r.top<=Math.max(0,hd.bottom)+20)}""", i))
            check(f"{lang}/{tag} toc jumps to each section, heading not hidden", hits and all(hits))
            check(f"{lang}/{tag} toc jump keeps page address", pg.evaluate("location.hash") == "#/lesson/1")
            pg.wait_for_selector("#tocBack", state="visible"); pg.click("#tocBack"); pg.wait_for_timeout(50)
            check(f"{lang}/{tag} back button returns to toc", pg.evaluate("(()=>{const r=document.querySelector('#toc').getBoundingClientRect();return r.top>=0 && r.top<innerHeight/2 && document.querySelector('#toc').open})()")
                  and pg.locator("#tocBack").is_hidden() and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            pg.locator("#done").scroll_into_view_if_needed(); y0 = pg.evaluate("scrollY"); t0 = pg.evaluate("document.querySelector('#done').getBoundingClientRect().top")
            pg.click("#done"); pg.wait_for_timeout(100); t1 = pg.evaluate("document.querySelector('#done').getBoundingClientRect().top"); pg.click("#done"); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} done button keeps scroll position", y0 > 500 and abs(t1 - t0) < 60 and pg.evaluate("document.activeElement.id") == "done")
            pg.goto(base + "#/lesson/3"); pg.wait_for_selector("#lnPrev[href='#/lesson/2']")
            check(f"{lang}/{tag} locked lesson has no toc", pg.locator("#toc").count() == 0 and pg.locator("#tocBack").count() == 0)
            pg.goto(base + "#/lesson/1"); pg.wait_for_function("!document.querySelector('#lnPrev')")
            pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            pg.click("#lnNext"); pg.wait_for_selector("#lnPrev[href='#/lesson/1']")
            check(f"{lang}/{tag} next link opens Day 2 at top", pg.evaluate("scrollY") == 0 and pg.get_attribute("#lnPrev", "href") == "#/lesson/1")
            last = pg.evaluate("Math.max(...AIW.lessons.map(l=>l.day))")
            pg.goto(base + f"#/lesson/{last}"); pg.wait_for_selector("#lnav")
            check(f"{lang}/{tag} last lesson shows next day coming soon", pg.locator("#lnNext").count() == 0
                  and f"Day {last + 1}" in pg.inner_text("#lnSoon") and pg.get_attribute("#lnPrev", "href") == f"#/lesson/{last - 1}")
            pg.click("#lnCourse"); pg.wait_for_function("location.hash === '#/course' && !document.querySelector('#lnav')")
            check(f"{lang}/{tag} lesson nav links to course", pg.locator("li.done").count() >= 1)
            saved_ls = pg.evaluate("[localStorage.getItem('aiw:progress'), localStorage.getItem('aiw:checks')]")  # 後続の検査用に退避
            # ---- T-025 講座一覧：完了数・週ごとの完了数・有料/無料・準備中（言語別）・次の未完了Dayの強調・チェック途中の数 ----
            pg.evaluate("localStorage.setItem('aiw:progress', JSON.stringify({'1': true, '99': true})); localStorage.setItem('aiw:checks', JSON.stringify({'2': {v: AIW.lessons.find(l=>l.day===2).version, c: [0, 1]}}))")
            pg.goto(base + "#/course"); pg.wait_for_selector("#crBar"); pg.reload(); pg.wait_for_selector("#crBar")
            nl = pg.evaluate("AIW.lessons.length")
            soon_word = "準備中" if lang == "ja" else "Coming soon"
            check(f"{lang}/{tag} course summary counts done and available", pg.evaluate("document.querySelector('#crBar').value") == 1
                  and pg.evaluate("document.querySelector('#crBar').max") == 28 and "1" in pg.inner_text("#crSum") and str(nl) in pg.inner_text("#crSum"))
            check(f"{lang}/{tag} course week 1 done count", pg.inner_text("[data-week='1']").startswith("1 / 7"))
            check(f"{lang}/{tag} course next day emphasized", pg.locator("li.next").count() == 1 and pg.get_attribute("li.next", "data-day") == "2"
                  and pg.locator("#crNext").count() == 1)
            check(f"{lang}/{tag} course checklist in progress shown", "2/" in pg.inner_text("li[data-day='2'] .tag.ck") and pg.locator(".tag.ck").count() == 1)
            check(f"{lang}/{tag} course free/paid tags on ready days", pg.locator("li[data-day='1'] .tag.free").count() >= 1 and pg.locator("li[data-day='3'] .tag.paid").count() == 1
                  and pg.locator("ol.days li:not(.soon) a").count() == nl)
            check(f"{lang}/{tag} course coming soon localized", pg.locator("li.soon").count() == 28 - nl and pg.locator("li.soon a").count() == 0
                  and soon_word in pg.inner_text("li.soon >> nth=0") and (lang == "en" or "coming soon" not in pg.inner_text("main")))
            check(f"{lang}/{tag} course no overflow", pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            pg.evaluate("localStorage.setItem('aiw:progress', JSON.stringify(Object.fromEntries(AIW.lessons.map(l=>[l.day, true])))); localStorage.removeItem('aiw:checks')")
            pg.reload(); pg.wait_for_selector("#crBar")
            check(f"{lang}/{tag} course all available done: no next marker", pg.locator("li.next").count() == 0 and pg.locator("li.done").count() == nl
                  and pg.evaluate("document.querySelector('#crBar').value") == nl)
            pg.click("li[data-day='1'] a"); pg.wait_for_selector("#lnav")
            check(f"{lang}/{tag} course link opens lesson", pg.evaluate("location.hash") == "#/lesson/1")
            # ---- T-028 用語集（#/glossary）：表示できる教材の用語を教材順に集約・同じ用語はまとめる・検索（NFKC/AND）・有料未解除の用語は出さない ----
            NT = "(g)=>g.term.normalize('NFKC').toLowerCase().trim()"
            pg.goto(base + "#/glossary"); pg.wait_for_selector("#glCount")
            free_n = pg.evaluate(f"new Set(AIW.lessons.filter(l=>l.access==='free').flatMap(l=>l.glossary.map({NT}))).size")
            paid_terms = pg.evaluate("AIW.lessons.filter(l=>l.access!=='free').flatMap(l=>l.glossary.map(g=>g.term))")
            gl_txt = pg.inner_text("#gl")
            check(f"{lang}/{tag} glossary nav link + free terms only", pg.locator("nav a[href='#/glossary'].on").count() == 1 and free_n >= 3
                  and pg.locator("#gl dt").count() == free_n and str(free_n) in pg.inner_text("#glCount")
                  and not any(t in gl_txt.split("\n") for t in paid_terms if t not in pg.evaluate("AIW.lessons.filter(l=>l.access==='free').flatMap(l=>l.glossary.map(g=>g.term))")))
            check(f"{lang}/{tag} glossary locked notice names paid days", pg.locator("#glLocked").count() == 1 and "Day 3" in pg.inner_text("#glLocked")
                  and pg.locator("#gl a[href='#/lesson/3']").count() == 0 and pg.locator("#gl a[href='#/lesson/1']").count() >= 1)
            first_term = pg.evaluate("AIW.lessons.find(l=>l.day===1).glossary[0].term")
            check(f"{lang}/{tag} glossary in course order", pg.inner_text("#gl dt >> nth=0") == first_term)
            hq = "ﾊﾙｼﾈｰｼｮﾝ" if lang == "ja" else "ＨＡＬＬＵＣＩＮＡＴＩＯＮ"  # 半角カナ／全角英大文字でも一致
            pg.fill("input[data-f=q]", hq); pg.wait_for_timeout(150)
            check(f"{lang}/{tag} glossary search NFKC + keeps focus", pg.locator("#gl dt").count() == 1 and pg.inner_text("#glCount").startswith("1")
                  and pg.evaluate("document.activeElement.dataset.f") == "q" and pg.evaluate("location.hash").startswith("#/glossary?q=")
                  and pg.locator("#glClear").count() == 1)
            pg.fill("input[data-f=q]", hq + " zzqqxx"); pg.wait_for_timeout(150)
            check(f"{lang}/{tag} glossary no result hint", pg.locator("#gl").count() == 0 and pg.locator("#glNone .muted").count() == 1)
            pg.click("#glClear"); pg.wait_for_function("location.hash === '#/glossary' && document.querySelector('#gl')")
            check(f"{lang}/{tag} glossary clear restores all", pg.locator("#gl dt").count() == free_n and pg.input_value("input[data-f=q]") == "")
            pg.click("#gl a[href='#/lesson/1'] >> nth=0"); pg.wait_for_selector("#glAll")
            check(f"{lang}/{tag} glossary term opens lesson, lesson links back", pg.evaluate("location.hash") == "#/lesson/1" and pg.get_attribute("#glAll", "href") == "#/glossary")
            pg.evaluate("localStorage.setItem('aiw:unlock', 'true')"); pg.goto(base + "#/glossary"); pg.reload(); pg.wait_for_selector("#gl")
            all_n = pg.evaluate(f"new Set(AIW.lessons.flatMap(l=>l.glossary.map({NT}))).size")
            raw_n = pg.evaluate("AIW.lessons.flatMap(l=>l.glossary).length")
            dup = pg.evaluate(f"(()=>{{const c={{}};AIW.lessons.forEach(l=>new Set(l.glossary.map({NT})).forEach(k=>(c[k]=(c[k]||[]).concat(l.day))));const k=Object.keys(c).find(k=>c[k].length>1);return k?[k,c[k]]:null}})()")
            check(f"{lang}/{tag} glossary unlocked: all lessons, duplicates merged", pg.locator("#gl dt").count() == all_n and all_n < raw_n and pg.locator("#glLocked").count() == 0)
            if dup:
                pg.fill("input[data-f=q]", dup[0]); pg.wait_for_timeout(150)
                check(f"{lang}/{tag} glossary merged term links every day", pg.locator("#gl dt").count() >= 1
                      and all(pg.locator(f"#gl a[href='#/lesson/{d}']").count() >= 1 for d in dup[1]))
            check(f"{lang}/{tag} glossary no overflow", pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            pg.evaluate("localStorage.removeItem('aiw:unlock')")
            pg.evaluate("([p, c]) => { for (const [k, v] of [['aiw:progress', p], ['aiw:checks', c]]) v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v); }", saved_ls)
            pg.goto(base + "#/samples"); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} sample files listed", pg.locator("main a[download]").count() >= 8)
            # ---- T-034 サンプルファイル：説明・使う教材・中身の表示（CSVは表）・中身のコピー（ファイルと一致）・教材ページでも同じ表示 ----
            sdir = ROOT / "sample-data" / lang
            sfiles = sorted(f.name for f in sdir.iterdir() if f.suffix in (".csv", ".txt"))
            check(f"{lang}/{tag} samples: every file has title, note, copy and download", pg.evaluate("[...document.querySelectorAll('.smp')].map(e=>e.dataset.file)") == sfiles
                  and pg.evaluate("[...document.querySelectorAll('.smp')].every(e=>e.querySelector('h3').textContent.trim() && e.querySelector('.id + p').textContent.trim() && e.querySelector('[data-smp]') && e.querySelector('a[download]'))"))
            check(f"{lang}/{tag} samples: contents match the real files", pg.evaluate("Object.fromEntries(Object.entries(AIW.samples).map(([k,v])=>[k,v.text]))")
                  == {f: (sdir / f).read_text(encoding="utf-8-sig") for f in sfiles})
            check(f"{lang}/{tag} samples: contents closed at first", pg.locator(".smp details[open]").count() == 0)
            box = pg.locator(".smp[data-file='bank_statement_2026-10.csv']")
            box.locator("summary").click()
            with open(sdir / "bank_statement_2026-10.csv", encoding="utf-8-sig", newline="") as fh: rows = [r for r in csv.reader(fh) if r]
            check(f"{lang}/{tag} samples: csv shown as table", box.locator("table").is_visible()
                  and box.evaluate("e=>[...e.querySelectorAll('tr')].map(r=>[...r.children].map(c=>c.textContent))") == rows)
            pg.locator(".smp[data-file='monthly_close_memo.txt'] summary").click()
            check(f"{lang}/{tag} samples: text shown, no page overflow", pg.locator(".smp[data-file='monthly_close_memo.txt'] pre").is_visible()
                  and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            check(f"{lang}/{tag} samples: days that use each file", pg.evaluate("""() => [...document.querySelectorAll('.smp')].every(e => {
                const want = AIW.lessons.filter(l => l.sample_data.includes(e.dataset.file)).map(l => '#/lesson/' + l.day).sort();
                return JSON.stringify([...e.querySelectorAll('a[href^="#/lesson/"]')].map(a => a.getAttribute('href')).sort()) === JSON.stringify(want); })"""))
            pg.evaluate("window.__cp = null; document.execCommand = () => { window.__cp = document.activeElement.value; return true; }; Object.defineProperty(window, 'isSecureContext', {value: false, configurable: true})")
            box.locator("[data-smp]").click()
            check(f"{lang}/{tag} samples: copy gives whole file without BOM", pg.evaluate("window.__cp") == (sdir / "bank_statement_2026-10.csv").read_text(encoding="utf-8-sig"))
            pg.goto(base + "#/lesson/2"); pg.wait_for_selector("#quiz")
            check(f"{lang}/{tag} samples: lesson shows its own files", pg.evaluate("[...document.querySelectorAll('.smp')].map(e=>e.dataset.file).join() === AIW.lessons.find(l=>l.day===2).sample_data.join()")
                  and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            pg.locator("[data-smp]").first.click()
            check(f"{lang}/{tag} samples: copy works in lesson", pg.evaluate("window.__cp === AIW.samples[AIW.lessons.find(l=>l.day===2).sample_data[0]].text"))
            ev = pg.evaluate("JSON.parse(localStorage.getItem('aiw:events')||'[]').map(e=>e.ev)")
            check(f"{lang}/{tag} analytics events", {"copy", "build_prompt", "view_lesson", "quiz"} <= set(ev))
            # ---- T-009 匿名集計：同意は初期オフ・送信内容に検索語なし・伏せ字・未接続なら通信ゼロ ----
            pg.goto(base + "#/feedback"); pg.wait_for_selector("#consent")
            check(f"{lang}/{tag} privacy module loaded, endpoint empty", pg.evaluate("!!window.AIWPrivacy && window.AIWPrivacy.endpoint()===''"))
            check(f"{lang}/{tag} consent default off", not pg.is_checked("#consent") and not pg.is_checked("#fbshare"))
            check(f"{lang}/{tag} not-connected notice", pg.locator("#collectStatus").count() == 1)
            pv = json.loads(pg.inner_text("#sendPreview") or pg.evaluate("document.querySelector('#sendPreview').textContent"))
            check(f"{lang}/{tag} summary counts only (no search words)", pv["schema"] == "aiw-usage/1" and pv["counts"].get("search", 0) >= 1
                  and word not in json.dumps(pv, ensure_ascii=False) and "TEST-" not in json.dumps(pv) and "ACC-008" in pv["prompts"]
                  and set(pv) == {"schema", "lang", "from", "to", "counts", "prompts", "lessons", "search_no_result"})
            masked = pg.evaluate("AIWPrivacy.maskPII('mail taro@example.com tel 090-1234-5678 https://x.example/a 1234567')")
            check(f"{lang}/{tag} feedback PII masked", not any(x in masked for x in ("taro@", "090-1234", "https://", "1234567")))
            pg.check("#consent"); pg.fill("#fbt", "TEST-FEEDBACK"); pg.check("#fbshare"); pg.click("#fb button[type=submit]"); pg.wait_for_timeout(100)
            fbs = pg.evaluate("JSON.parse(localStorage.getItem('aiw:feedback')||'[]')")
            check(f"{lang}/{tag} feedback saved locally", fbs and fbs[-1]["text"] == "TEST-FEEDBACK" and not pg.is_checked("#fbshare"))
            check(f"{lang}/{tag} consent persisted", pg.evaluate("AIWPrivacy.consent()===true"))
            pg.reload(); pg.wait_for_selector("#consent")
            check(f"{lang}/{tag} no network while endpoint unset", not net)
            check(f"{lang}/{tag} no JS errors", not js_err)
            # ---- T-038 日本語変換（IME）の途中で検索欄が壊れない・販売予定の国の確認（#/countries、許可リスト方式・入力は保存しない） ----
            pg.goto(base + "#/prompts"); pg.wait_for_selector("#psCount"); pg.click("input[data-f=q]")
            cdp = ctx.new_cdp_session(pg)
            for s in ("g", "ぎ", "ぎn", "ぎんこう", "銀行"):
                cdp.send("Input.imeSetComposition", {"text": s, "selectionStart": len(s), "selectionEnd": len(s)}); pg.wait_for_timeout(20)
            cdp.send("Input.insertText", {"text": "銀行"}); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} IME composition keeps the search text and filters once confirmed", pg.input_value("input[data-f=q]") == "銀行"
                  and "q=" in pg.evaluate("location.hash") and pg.locator(".card").count() < total_p and pg.evaluate("document.activeElement.dataset.f") == "q")
            sales = json.loads((ROOT / "data" / "sales_countries.json").read_text(encoding="utf-8"))
            allow = {c for cs in sales["allow"].values() for c in cs}
            pg.goto(base + "#/lesson/3"); pg.wait_for_selector(".sc-link")
            store_before = pg.evaluate("JSON.stringify(Object.entries(localStorage).filter(([k]) => k !== 'aiw:events').sort())")
            pg.click(".sc-link"); pg.wait_for_selector("#scQ")
            check(f"{lang}/{tag} countries opens from locked lesson with draft notice", pg.locator("#scDraft").count() == 1 and pg.locator("#scResult li").count() == 0)
            def country(text):
                pg.fill("#scQ", text)
                return pg.evaluate("Object.fromEntries([...document.querySelectorAll('#scResult li')].map(e => [e.dataset.cc, e.querySelector('.tag').classList.contains('free')]))")
            check(f"{lang}/{tag} countries: every ISO code gives the allow-list answer", all(country(c) == {c: c in allow} for c in sales["all"]))
            check(f"{lang}/{tag} countries: names, aliases, width and kana variants", all(country(q).get(c) is v for q, c, v in
                  (("Brazil", "BR", False), ("ｂｒａｚｉｌ", "BR", False), ("米国", "US", True), ("UK", "GB", True), ("UAE", "AE", False), ("japan", "JP", True)))
                  and (lang != "ja" or (country("ぶらじる") == {"BR": False} and country("日本") == {"JP": True})))
            check(f"{lang}/{tag} countries: reason shown only when not planned", country("BR") == {"BR": False} and pg.locator("#scWhy").count() == 1
                  and country("JP") == {"JP": True} and pg.locator("#scWhy").count() == 0)
            check(f"{lang}/{tag} countries: no match shows hint, blank shows nothing", country("zzqqxx") == {} and pg.locator("#scNone").count() == 1
                  and country(" ") == {} and pg.inner_text("#scResult") == "")
            country("<img src=x onerror=alert(1)>")
            pg.click("#scAll summary")
            check(f"{lang}/{tag} countries: full list matches allow-list, names localized, no overflow", pg.locator("#scAll li").count() == len(allow)
                  and pg.evaluate("[...document.querySelectorAll('#scAll li')].every(e => !/^[A-Z]{2}$/.test(e.textContent))")
                  and pg.locator("#scResult img").count() == 0 and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            pg.fill("#scQ", "Brazil")
            check(f"{lang}/{tag} countries: input not saved, logged or put in the URL", pg.evaluate("location.hash") == "#/countries"
                  and "brazil" not in pg.evaluate("JSON.stringify({...localStorage, ...sessionStorage})").lower()
                  and store_before == pg.evaluate("JSON.stringify(Object.entries(localStorage).filter(([k]) => k !== 'aiw:events').sort())"))
            # ---- T-017 学習データの書き出し・読み込み・消去（端末内で完結・購入状態は読み込まない） ----
            tmp = Path(tempfile.mkdtemp(prefix="aiw-md-"))
            pg.goto(base + "#/mydata"); pg.wait_for_selector("#mdExport")
            with pg.expect_download() as dl:
                pg.click("#mdExport")
            bk_path = tmp / "backup.json"; dl.value.save_as(str(bk_path))
            bk = json.loads(bk_path.read_text(encoding="utf-8"))
            check(f"{lang}/{tag} export file content", bk.get("schema") == "aiw-backup/1" and bk["progress"].get("1") is True
                  and "ACC-008" in bk["favorites"] and any(x["text"] == "TEST-FEEDBACK" for x in bk["feedback"])
                  and set(bk) == {"schema", "exported_at", "lang", "progress", "checks", "quiz", "favorites", "feedback"}
                  and bk["quiz"]["1"]["s"] == nq and bk["quiz"]["1"]["n"] == nq
                  and bk["checks"].get("1", {}).get("c") == [1]
                  and dl.value.suggested_filename.startswith("aiworks-backup-"))
            pg.click("#mdReset")
            check(f"{lang}/{tag} reset asks in-page first", pg.is_visible("#mdConfirm") and pg.evaluate("localStorage.getItem('aiw:progress')") is not None)
            pg.click("#mdResetNo")
            check(f"{lang}/{tag} reset cancel keeps data", not pg.is_visible("#mdConfirm") and pg.evaluate("localStorage.getItem('aiw:progress')") is not None)
            pg.evaluate("sessionStorage.setItem('aiw:draft:ACC-008', JSON.stringify({to:'Z'}))")  # T-027 下書きも消える
            pg.click("#mdReset"); pg.click("#mdResetYes"); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} reset clears form drafts", pg.evaluate("sessionStorage.getItem('aiw:draft:ACC-008') === null"))
            check(f"{lang}/{tag} reset clears record", pg.evaluate("['progress','checks','quiz','fav','feedback'].every(k=>localStorage.getItem('aiw:'+k)===null) && JSON.parse(localStorage.getItem('aiw:events')||'[]').length<=1")
                  and "0 / 28" in pg.inner_text("#mdCounts"))
            bad = tmp / "bad.json"; bad.write_text("{not json", encoding="utf-8")
            pg.set_input_files("#mdFile", str(bad)); pg.wait_for_timeout(150)
            check(f"{lang}/{tag} bad file rejected, nothing changed", "ng" in (pg.get_attribute("#mdMsg", "class") or "")
                  and pg.evaluate("localStorage.getItem('aiw:progress')") is None)
            pg.set_input_files("#mdFile", str(bk_path)); pg.wait_for_timeout(150)
            check(f"{lang}/{tag} import restores record", "ok" in (pg.get_attribute("#mdMsg", "class") or "")
                  and pg.evaluate("JSON.parse(localStorage.getItem('aiw:progress'))['1']===true && JSON.parse(localStorage.getItem('aiw:fav')).includes('ACC-008')")
                  and pg.evaluate("JSON.parse(localStorage.getItem('aiw:feedback')).some(x=>x.text==='TEST-FEEDBACK' && x.share===false)")
                  and pg.evaluate("JSON.parse(localStorage.getItem('aiw:checks'))['1'].c.join()") == "1"
                  and pg.evaluate("JSON.parse(localStorage.getItem('aiw:quiz'))['1'].s") == nq)
            pg.set_input_files("#mdFile", str(bk_path)); pg.wait_for_timeout(150)
            check(f"{lang}/{tag} re-import does not duplicate", pg.evaluate("JSON.parse(localStorage.getItem('aiw:feedback')).filter(x=>x.text==='TEST-FEEDBACK').length===1"))
            evil = tmp / "evil.json"
            evil.write_text(json.dumps({"schema": "aiw-backup/1", "unlock": True, "events": [{"ev": "x"}], "progress": {"3": True, "99": True, "2": "yes"},
                                        "favorites": ["ACC-001", "<img src=x onerror=alert(1)>"], "feedback": [{"t": "bad", "text": "x"}],
                                        "checks": {"2": {"v": "1.0", "c": [0, "x"]}, "77": {"v": "1.0", "c": [0]}},
                                        "quiz": {"2": {"v": "1.0", "s": 9, "n": 3}, "88": {"v": "1.0", "s": 1, "n": 3}}}), encoding="utf-8")
            pg.set_input_files("#mdFile", str(evil)); pg.wait_for_timeout(150)
            check(f"{lang}/{tag} import ignores unlock/logs, skips invalid items", pg.evaluate("localStorage.getItem('aiw:unlock')") is None
                  and pg.evaluate("JSON.parse(localStorage.getItem('aiw:progress'))['3']===true && !('99' in JSON.parse(localStorage.getItem('aiw:progress')))")
                  and pg.evaluate("!JSON.parse(localStorage.getItem('aiw:fav')).some(x=>x.includes('<'))") and "8" in pg.inner_text("#mdMsg")
                  and pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('aiw:checks'))).join()") == "1"
                  and pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('aiw:quiz'))).join()") == "1")
            pg.goto(base + "#/lesson/3"); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} paid lesson still locked after import", pg.locator("#quiz").count() == 0)
            check(f"{lang}/{tag} my-data page no overflow / no network / no JS errors", not net and not js_err
                  and (pg.goto(base + "#/mydata") or True) and pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            # ---- T-036 画面の移動：画面ごとのタイトル・現在地（aria-current）・移動後は見出しから・見つからない画面の案内・プロンプトを使う教材（主教材が先） ----
            pg.goto(base + "#/"); pg.reload(); pg.wait_for_selector("#resume")
            titles = {"#/": pg.title()}
            cur = lambda: pg.evaluate("[...document.querySelectorAll('nav a[aria-current=page]')].map(a=>a.getAttribute('href')).join()")
            nav_ok, focus_ok = cur() == "#/", True
            for h, want_cur in (("#/prompts", "#/prompts"), ("#/p/ACC-004", "#/prompts"), ("#/course", "#/course"), ("#/lesson/1", "#/course"), ("#/lesson/2", "#/course"), ("#/glossary", "#/glossary"),
                                ("#/samples", "#/samples"), ("#/favorites", "#/favorites"), ("#/feedback", "#/feedback"), ("#/mydata", "#/mydata"), ("#/prompts?q=zz", "#/prompts")):
                before = pg.title(); pg.evaluate("h => { location.hash = h; }", h); pg.wait_for_function("t => document.title !== t", arg=before, timeout=5000); pg.wait_for_timeout(20)
                if "?" not in h: titles[h] = pg.title()
                nav_ok = nav_ok and cur() == want_cur
                focus_ok = focus_ok and pg.evaluate("document.activeElement === document.querySelector('main h1') && scrollY === 0")
            check(f"{lang}/{tag} every screen has its own title", len(set(titles.values())) == len(titles) and all(t.endswith("| AI WORKS") for t in titles.values()))
            check(f"{lang}/{tag} title names the lesson and prompt", pg.evaluate("AIW.lessons.find(l=>l.day===1).title") in titles["#/lesson/1"] and pg.evaluate("AIW.prompts.find(p=>p.id==='ACC-004').title") in titles["#/p/ACC-004"])
            check(f"{lang}/{tag} nav marks current section", nav_ok)
            check(f"{lang}/{tag} focus starts at heading after moving", focus_ok)
            days_total, days_ready = pg.evaluate("AIW.curriculum.days.map(d=>d.day)"), pg.evaluate("AIW.lessons.map(l=>l.day)")
            nf_word = "見つかりません" if lang == "ja" else "not found"
            nf_ok = []
            for h in ("#/nosuch", "#/p/ACC-999", "#/p", "#/lesson/99", "#/lesson/1x", "#/lesson"):
                pg.goto(base + h); pg.reload(); pg.wait_for_selector("main h1")
                nf_ok.append(pg.locator("#nf").count() == 1 and nf_word in pg.inner_text("#nf h1") and nf_word in pg.title()
                             and pg.evaluate("[...document.querySelectorAll('#nf a')].map(a=>a.getAttribute('href')).join()") == "#/course,#/prompts,#/")
            check(f"{lang}/{tag} unknown address explains and offers ways back", all(nf_ok))
            unmade = [d for d in days_total if d not in days_ready]
            if unmade:
                pg.goto(base + f"#/lesson/{unmade[0]}"); pg.reload(); pg.wait_for_selector("#nf")
                check(f"{lang}/{tag} day not made yet says coming soon", f"Day {unmade[0]}" in pg.inner_text("#nf h1") and nf_word not in pg.inner_text("#nf"))
            check(f"{lang}/{tag} not-found no overflow", pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            pg.goto(base + "#/p/ACC-004"); pg.reload(); pg.wait_for_selector("#plUsed")
            check(f"{lang}/{tag} prompt lists every lesson using it, main lesson first", pg.evaluate("[...document.querySelectorAll('#plUsed a')].map(a=>a.getAttribute('href')).join()") == "#/lesson/11,#/lesson/2")
            check(f"{lang}/{tag} moving screens: no network / no JS errors", not net and not js_err)
            lp = (ROOT / "landing-page" / lang / "index.html").as_uri()
            pg.goto(lp); pg.wait_for_timeout(100)
            check(f"{lang}/{tag} LP no overflow", pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            check(f"{lang}/{tag} LP buy disabled", pg.locator("[aria-disabled=true]").count() >= 3)
            pg.click("a[data-ev=open_countries]"); pg.wait_for_selector("#scQ")
            check(f"{lang}/{tag} LP pricing links to the country check", pg.evaluate("location.hash") == "#/countries")
            ctx.close()
    # ---- 公開用サイト dist/site（T-010：GitHub Pages 公開準備。公開はしない） ----
    check("site build + link check ok", site_rc == 0)
    rd = json.loads((ROOT / "quality-control" / "site_readiness.json").read_text(encoding="utf-8"))
    check("site preview mode", rd["mode"] == "preview")
    check("site has .nojekyll/404/robots", all((SITE / f).exists() for f in (".nojekyll", "404.html", "robots.txt")))
    check("site robots disallow all (preview)", "Disallow: /" in (SITE / "robots.txt").read_text())
    check("site privacy.js shipped + loaded", (SITE / "web-app" / "assets" / "privacy.js").exists()
          and all("privacy.js" in (SITE / "web-app" / l / "index.html").read_text(encoding="utf-8") for l in ("ja", "en")))
    check("site privacy endpoint empty (A-011 pending)", 'const ENDPOINT = "";' in (SITE / "web-app" / "assets" / "privacy.js").read_text(encoding="utf-8"))
    check("site admin.html excluded", not (SITE / "web-app" / "admin.html").exists())
    check("site paid lesson files excluded", not list(SITE.glob("products/accounting/*/day*")))
    check("site free PDFs present", len(list(SITE.glob("products/accounting/*/free/*.pdf"))) >= 2)
    paid_text = {}
    for lang in ("ja", "en"):
        d = json.loads((SITE / "web-app" / "assets" / "data" / f"{lang}.js").read_text(encoding="utf-8")[len("window.AIW="):].rstrip().rstrip(";"))
        paid = [l for l in d["lessons"] if l["access"] != "free"]
        check(f"site {lang} paid lessons stubbed", paid and all(l.get("_stub") and "steps" not in l and "quiz" not in l for l in paid))
        check(f"site {lang} paid explainer videos excluded", not any(f"explainer-d{l['day']:02d}" in d["video_files"] for l in paid))
        paid_text[lang] = [l["day"] for l in paid]
        pp = [x for x in d["prompts"] if not x.get("free")]
        check(f"site {lang} paid prompts stubbed", all(x.get("_stub") and "template" not in x and "form_fields" not in x for x in pp))
    ctx = br.new_context(viewport={"width": 390, "height": 844})
    pg = ctx.new_page(); js_err = []
    pg.on("pageerror", lambda e: js_err.append(str(e)))
    html_all = list(SITE.rglob("*.html"))
    check("site all pages noindex (preview)", all('name="robots"' in h.read_text(encoding="utf-8") for h in html_all))
    for lang in ("ja", "en"):
        pg.goto((SITE / "landing-page" / lang / "index.html").as_uri()); pg.wait_for_timeout(100)
        app_link = pg.locator(f'a[href*="web-app/{lang}/"]').first
        check(f"site {lang} LP links to app", app_link.count() == 1)
        app_link.click(); pg.wait_for_selector("main .card")
        check(f"site {lang} app opens from LP", pg.locator(".card").count() >= 6)
        pg.evaluate("localStorage.setItem('aiw:unlock','true')")  # 端末側の解除フラグがあっても本文は出ない
        pg.goto(pg.url.split("#")[0] + f"#/lesson/{paid_text[lang][0]}"); pg.wait_for_timeout(150)
        check(f"site {lang} paid lesson locked even if unlocked flag", pg.locator(".notice").count() >= 1 and pg.locator("#quiz").count() == 0)
        check(f"site {lang} stub lesson keeps prev/next nav", pg.locator("#lnav").count() == 1 and pg.get_attribute("#lnPrev", "href") == f"#/lesson/{paid_text[lang][0] - 1}")
        pg.goto(pg.url.split("#")[0] + "#/glossary"); pg.wait_for_selector("#glCount")  # T-028 公開用ビルド：解除フラグがあっても有料Dayの用語は出ない
        check(f"site {lang} glossary free terms only", pg.locator("#glLocked").count() == 1 and pg.locator("#gl dt").count() >= 3
              and pg.evaluate("[...document.querySelectorAll('#gl a')].every(a=>AIW.lessons.find(l=>'#/lesson/'+l.day===a.getAttribute('href')).access==='free')"))
        pg.goto(pg.url.split("#")[0] + "#/samples"); pg.wait_for_selector(".smp")  # T-034 公開用ビルドでも有料Dayを含めて「使う教材」が正しい
        want = {f.name: [] for f in (ROOT / "sample-data" / lang).iterdir() if f.suffix in (".csv", ".txt")}
        for lf in sorted((ROOT / "data" / "lessons").glob("*.json")):
            lo = json.loads(lf.read_text(encoding="utf-8"))
            for f in lo["sample_data"]: want[f].append(lo["day"])
        got = pg.evaluate("Object.fromEntries([...document.querySelectorAll('.smp')].map(e=>[e.dataset.file,[...e.querySelectorAll('a[href^=\"#/lesson/\"]')].map(a=>+a.getAttribute('href').split('/').pop())]))")
        check(f"site {lang} samples list the days that use them", got == {k: sorted(v) for k, v in want.items()} and any(want.values()))
        used = {}  # T-036 公開用ビルドでも（有料プロンプトの案内画面を含めて）使う教材が元データと一致する
        for lf in sorted((ROOT / "data" / "lessons").glob("*.json")):
            lo = json.loads(lf.read_text(encoding="utf-8"))
            for x in {lo["main_prompt"], *lo.get("related_prompts", [])}: used.setdefault(x, set()).add(lo["day"])
        shown = {}
        for x in pg.evaluate("AIW.prompts.map(p=>p.id)"):
            pg.evaluate("h => { location.hash = h; }", f"#/p/{x}"); pg.wait_for_function("x => document.querySelector('main .id') && document.querySelector('main .id').textContent === x", arg=x)
            v = pg.evaluate("[...document.querySelectorAll('#plUsed a')].map(a=>+a.getAttribute('href').split('/').pop())")
            if v: shown[x] = set(v)
        check(f"site {lang} prompts list the lessons that use them", shown == used)
        pg.goto(pg.url.split("#")[0] + "#/lesson/1"); pg.wait_for_selector("#quiz")
        check(f"site {lang} free lesson + video works", pg.locator("video source").count() >= 1)
        pg.evaluate("localStorage.removeItem('aiw:unlock')")
    pg.goto((SITE / "index.html").as_uri()); pg.wait_for_url("**/landing-page/*/index.html", timeout=5000)
    check("site root redirects to LP", "/landing-page/" in pg.url)
    pg.goto((SITE / "404.html").as_uri())
    check("site 404 links home", pg.locator('a[href="index.html"]').count() == 1)
    check("site no JS errors", not js_err)
    ctx.close()
    br.close()
out = ROOT / "quality-control" / "web_smoke.json"
out.write_text(json.dumps({"results": results, "failed": errors}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{sum(r[1] for r in results)}/{len(results)} passed"); [print("FAIL", e) for e in errors]
sys.exit(1 if errors else 0)
