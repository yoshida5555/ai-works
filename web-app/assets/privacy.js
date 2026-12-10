/* AI WORKS 利用状況・フィードバックの匿名集計（T-009）
 * 方針：個人を特定できる情報を「集めない」設計。
 *  - 送信するのは言語別・日付単位の件数だけ（プロンプトID・Day番号・イベント名のホワイトリスト）。
 *  - 検索語・画面URL・時刻（日付より細かいもの）・端末ID・Cookie は送らない。
 *  - 送信は利用者の同意（初期値オフ）かつ送信先 ENDPOINT が設定されている場合だけ。
 *  - ご意見の本文は「匿名で送る」に毎回チェックした場合だけ、メール・電話番号・URL・長い数字を伏せ字にして送る。
 * ENDPOINT は空のまま出荷する。受信先（無料枠のサーバー）の契約・認証は承認事項（APPROVALS.json A-011）。
 */
(function () {
  "use strict";
  const SCHEMA = "aiw-usage/1";
  const ENDPOINT = ""; // A-011 承認後に設定。空の間はどの情報も外部へ送らない
  const EVENTS = ["page", "view_prompt", "build_prompt", "copy", "favorite", "view_lesson", "progress", "quiz", "search", "feedback"];
  const LP_EVENT = /^lp_[a-z_]{1,20}$/;
  const PROMPT_ID = /^[A-Z]{3}-\d{3}$/;
  const get = (k, d) => { try { return JSON.parse(localStorage.getItem("aiw:" + k)) ?? d; } catch (e) { return d; } };
  const set = (k, v) => { try { localStorage.setItem("aiw:" + k, JSON.stringify(v)); } catch (e) { /* ignore */ } };

  function maskPII(text) {
    return String(text || "")
      .replace(/[\w.+-]+@[\w-]+(\.[\w-]+)+/g, "[メール]")
      .replace(/https?:\/\/\S+|www\.\S+/gi, "[URL]")
      .replace(/\+?\d[\d\s\-()（）‐－]{8,}\d/g, "[番号]")
      .replace(/\d{6,}/g, "[番号]")
      .slice(0, 500);
  }
  const inc = (o, k) => (o[k] = (o[k] || 0) + 1);

  // events: localStorage の aiw:events。since（ISO）より後のものだけを数える
  function summarize(events, lang, since) {
    const counts = {}, prompts = {}, lessons = {}, days = new Set();
    let noResult = 0;
    for (const e of events || []) {
      if (!e || e.lang !== lang || typeof e.t !== "string" || (since && e.t <= since)) continue;
      const ev = String(e.ev || "");
      if (!EVENTS.includes(ev) && !LP_EVENT.test(ev)) continue;
      inc(counts, ev); days.add(e.t.slice(0, 10));
      if (typeof e.id === "string" && PROMPT_ID.test(e.id)) inc((prompts[e.id] = prompts[e.id] || {}), ev);
      if (Number.isInteger(e.day) && e.day >= 1 && e.day <= 28) {
        const L = (lessons[e.day] = lessons[e.day] || {});
        if (ev === "progress") { if (e.done === true) inc(L, "done"); }
        else inc(L, ev);
        if (ev === "quiz" && Number.isInteger(e.score) && Number.isInteger(e.total) && e.total > 0 && e.score <= e.total) {
          L.quiz_score = (L.quiz_score || 0) + e.score; L.quiz_total = (L.quiz_total || 0) + e.total;
        }
      }
      if (ev === "search" && e.hits === 0) noResult++;
    }
    const ds = [...days].sort();
    return { schema: SCHEMA, lang, from: ds[0] || null, to: ds[ds.length - 1] || null, counts, prompts, lessons, search_no_result: noResult };
  }

  const consent = () => get("consent", false) === true;
  function setConsent(v) { set("consent", !!v); if (v && !get("sent_until", null)) set("sent_until", new Date().toISOString()); }
  function post(body) {
    if (!ENDPOINT || !consent()) return false;
    try {
      // text/plain で送り CORS の事前確認を避ける。Cookie・認証情報は付けない
      fetch(ENDPOINT, { method: "POST", body: JSON.stringify(body), keepalive: true, credentials: "omit", mode: "cors", headers: { "content-type": "text/plain" } }).catch(() => {});
      return true;
    } catch (e) { return false; }
  }
  // 1日1回まで、前回送信以降の件数だけを送る（同意前の記録は送らない）
  function flush(lang) {
    if (!ENDPOINT || !consent()) return false;
    const last = get("sent_until", null), today = new Date().toISOString().slice(0, 10);
    if (last && last.slice(0, 10) === today) return false;
    const now = new Date().toISOString(), s = summarize(get("events", []), lang, last);
    if (!Object.keys(s.counts).length) return false;
    if (post(s)) { set("sent_until", now); return true; }
    return false;
  }
  function sendFeedback(lang, text) {
    return post({ schema: SCHEMA, lang, kind: "feedback", date: new Date().toISOString().slice(0, 10), text: maskPII(text) });
  }
  window.AIWPrivacy = { SCHEMA, endpoint: () => ENDPOINT, consent, setConsent, summarize, maskPII, flush, sendFeedback };
})();
