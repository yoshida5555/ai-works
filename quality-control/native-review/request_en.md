# English native review: request template

> 社内メモ（日本語）：英語版のネイティブ話者レビューを依頼するときの文面と手順。
> 依頼先の選定・連絡・費用の発生は承認事項（APPROVALS.json A-010）。このファイルを作っただけでは誰にも送っていない。
> 依頼時は下の「Request」をそのまま送り、`review_sheet_en.csv` を添付する。シートは qc ジョブが毎回再生成する（手で編集しない）。
> 受け取ったシートは `quality-control/native-review/returned/` に保存し、content ジョブで data/i18n/en/ に反映する（マスターは変わらないので `i18n.py stamp` は不要）。

---

## Request

**Subject:** Review request: English version of a beginner course on using AI in accounting work

Hello,

We are preparing an online course that teaches accounting and finance staff to use AI tools (ChatGPT, Claude, Gemini) in their daily work. The course was written in Japanese and translated into English. We would like a native English speaker to check the English version before it goes on sale.

**What we ask you to check**

1. **Clarity for beginners.** The readers have no AI or programming background. Flag any sentence that is hard to follow, too long, or uses jargon without explanation.
2. **Natural English.** Flag phrases that sound translated, stiff or unnatural, and suggest a better wording.
3. **Accounting terms.** Flag terms that are not what accounting staff in your country would normally say (for example "books", "reconciliation", "accrual", "journal entry"). Note which country's usage you are reviewing for (US, UK, Australia, etc.).
4. **Tone.** The tone should be friendly and practical, never pushy. Flag anything that sounds like an exaggerated promise.
5. **Consistency.** The same thing should have the same name everywhere (for example "Material" as the 5th box of a prompt).

**What we do NOT ask you to check**

- Whether the accounting, tax or legal content is correct. A qualified professional reviews that separately.
- Numbers in examples. They are fictional and are checked automatically.
- Text inside `{{double braces}}`. These are placeholders and must stay unchanged.

**How to respond**

The attached sheet (`review_sheet_en.csv`, open it in Excel or Google Sheets) has one row per text. Columns:

| Column | Meaning |
|---|---|
| file / item_id / path | Where the text is used (no need to change) |
| japanese_source | The Japanese original (for reference only) |
| en | The current English text |
| reviewer_verdict(ok/fix) | Write `ok` or `fix` |
| suggested_text | Your suggested English, if `fix` |
| comment | Anything else (optional) |

Rows you leave blank will be treated as not reviewed. You do not need to review every row; please start with the rows whose `item_id` begins with `ACC28-D01` to `ACC28-D05` and `landing.json`.

**Scope and timing** (to be filled in before sending): number of rows, deadline, fee.

All sample data in the course is fictional. Please do not share the materials outside this review.

Thank you very much.

---

## 依頼前チェック（社内）

- [ ] A-010 で依頼先・費用・期限の承認を得た
- [ ] `python3 quality-control/backtranslation.py report --lang en` を実行し、最新のシートを添付した
- [ ] 経営者の個人名・連絡先を文面に入れていない（送信者名は承認された名義のみ）
- [ ] 範囲（行数・期限・報酬）を記入した
