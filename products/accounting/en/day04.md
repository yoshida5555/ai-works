# Day 4｜Reading long documents and contracts (building a key terms table)

- Version: 1.0.0（2026-12-09） / Time: 15min / Paid
- Expert review: Pending (must be checked by a qualified reviewer before release)

## 1. The problem this solves
Finding payment dates, auto-renewal and termination terms in contracts and long documents takes time, and deadlines sometimes get missed.

## 2. Before / After
- **Before**: You read each contract from the start and copy the terms you need into notes. Sometimes you notice the deadline to stop a renewal too late.
- **After**: Paste a contract and get a table of the money and deadline terms, each with its article number and an exact quote, which you can check against the original in 5 minutes. Deadlines are in your calendar.

## 3. What you'll make
A key terms table with source references

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini

## 5. Plan needed
Can be completed on a free plan (the sample contract is about 400 words).

## Key terms
- **Article / clause**: A numbered section of a contract, such as "Article 5". Used to point to where a term comes from.
- **Auto-renewal**: The contract continues on the same terms unless someone says "we want to stop" by a deadline.
- **Late-payment interest**: Extra money owed when a payment is late, based on how many days late it is.
- **Quote**: Copying the original text word for word. It lets you check whether the AI's summary is right.

## Key points
- Let the AI find and arrange terms; a person checks accuracy and makes any legal judgment
- Always ask for article numbers and exact quotes, so checking takes minutes
- Ask the AI to mark dates and amounts it calculated as "(calculated)", then recalculate them yourself

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Open the sample contract** — Open service_agreement_shirasagi.txt from "Sample files" in the web app and copy all of it (it is a fictional service agreement).
5. **Open ACC-011 in the web app and fill in the form** — Your side: "Client (the party buying the service)". Especially want to know: "Deadline to stop auto-renewal". Paste the contract into the text box.
6. **"Build prompt" -> "Copy" -> paste into the AI and send** — Same as the common steps.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
7. **Check each row against the contract** — Search the contract (Ctrl+F) for each quote and confirm the amounts, dates and rates match. Recalculate the "(calculated)" rows yourself.
8. **Put deadlines in your calendar and save the table** — Set a reminder two weeks before the deadline to stop renewal (December 31, 2026 in the sample) and save the table next to the contract.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-011）
```text
You are an assistant helping an accountant. Read the contract below and list, as a table, the terms that accounting needs to track. We are the "[PASTE HERE]" in the contract.

# Table columns
Item | Term (short) | Article | Exact quote from the contract

# Items to always check
Fees | Extra fees | Payment terms (invoice date, due date, who pays transfer fees) | Term | Auto-renewal and conditions | Deadline to give notice to stop renewal | Termination | Late-payment interest | Liability cap | Confidentiality period | Subcontracting

# Especially want to know
[PASTE HERE]

# Rules
- If an item is not in the contract, write "not stated". Do not guess.
- If you calculated a date or amount yourself, mark it "(calculated)" and show the formula.
- Quote the contract word for word.
- After the table, list "Items not stated" and "Points to check with legal or an expert". Do not judge legal validity.

# Contract
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/service_agreement_shirasagi.txt`

## 9. Example output
| Item | Term | Article | Quote |
|---|---|---|---|
| Fees | 2,200.00 per month, excluding sales tax; tax paid in addition | Art. 3(1) | "The fee is 2,200.00 per month, excluding sales tax." |
| Extra fees | 80.00 per hour, excluding tax, for hours over 20 in a month | Art. 3(2) | "If work on the Services exceeds 20 hours in a month, the Client pays an additional 80.00 per hour, excluding tax, for the excess hours." |
| Payment terms | Invoiced at month end; paid by the last day of the following month. We (Client) pay transfer fees | Art. 4 | "...paid by bank transfer...by the last day of the following month. The Client bears transfer fees." |
| Term | April 1, 2026 to March 31, 2027 | Art. 5 | "This agreement runs from April 1, 2026 to March 31, 2027." |
| Auto-renewal | Yes. Renews for 1 year at a time on the same terms unless written notice is given | Art. 5 | "Unless either party gives written notice at least 3 months before the end of the term, it renews automatically for another 1 year" |
| Deadline to stop renewal | By December 31, 2026 (calculated: 3 months before March 31, 2027) | Art. 5 | Same as above |
| Termination | Client may terminate with 60 days' written notice. Termination by the Provider: not stated | Art. 8 | "The Client may terminate this agreement by giving the Provider written notice at least 60 days in advance." |
| Late-payment interest | 14.6% per year | Art. 6 | "late-payment interest at 14.6% per year" |
| Liability cap | Total fees paid in the 6 months before the month of the damage; no cap for willful misconduct or gross negligence. (calculated: 2,200.00 x 6 months = 13,200.00, if there were no extra fees) | Art. 10 | "capped at the total fees the Client paid the Provider in the 6 months before the month in which the damage occurred" |
| Confidentiality period | 3 years after the agreement ends | Art. 9 | "This obligation survives for 3 years after the agreement ends." |
| Subcontracting | Needs the Client's prior written consent | Art. 7 | "only with the Client's prior written consent" |

Items not stated
- How fees can be changed
- Termination by the Provider
- Governing law and court for disputes

Points to check with legal or an expert
- How "at least 3 months before" is counted (is December 31, 2026 right?)
- Whether the liability cap includes tax and extra fees

## 10. Output checklist
- [ ] Every row has an article number and an exact quote
- [ ] Amounts (2,200.00 per month, 80.00 per extra hour) and the rate (14.6% per year) match the contract
- [ ] You recalculated the "(calculated)" rows (renewal deadline, liability cap)
- [ ] You searched the contract for each "not stated" item and confirmed it is really missing
- [ ] You did not rely on the AI's view of whether the contract is valid or favorable

## 11. Common mistakes and fixes
- **The AI wrote a plausible term that isn't in the contract (e.g. termination by the Provider)** → Send: "Delete any row without a quote from the contract and move it to 'not stated'."
- **A quote is slightly different from the original (paraphrased)** → Send: "Quote word for word. Don't use any words that aren't in the original."
- **A long contract got cut off, or the answer got sloppy partway through** → Paste it in parts (e.g. Articles 1-10, then 11 onward), then send: "Combine the two tables into one."
- **You entered a real counterparty name or amounts** → Next time, practice with a copy using "Company A" and hidden amounts. Check your company's AI policy and tell your manager if required.
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Add it to a contract register
```text
From the table above, create one row for our contract register. Columns: Contract | Counterparty | Monthly fee (excl. tax) | Payment date | End date | Deadline to stop renewal | Termination notice period | Owner (leave blank). Leave a cell blank if the table doesn't give the value.
```
### Compare two versions
```text
Below are the old and new versions of the same contract. List only the differences that affect money, deadlines, termination or liability, in three columns: Article | Old wording | New wording. Skip items that did not change.

# Old version
(paste)

# New version
(paste)
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d04.mp4`
- Short video: short-d04 (not yet produced)

## 14. Quick quiz
1. When asking AI for a contract key terms table, what should you ask it to include so checking is fast?
   - (a) The AI's opinion
   - (b) Article numbers and exact quotes
   - (c) General points about similar contracts
2. The AI calculated "the deadline to stop renewal is December 31, 2026". What should you do?
   - (a) Trust it
   - (b) Recalculate it yourself and ask legal if the counting is unclear
   - (c) Ask the AI the same question again
3. The AI added a term that isn't in the contract. What now?
   - (a) Have it moved to "not stated"
   - (b) Keep it, it's useful
   - (c) Add it to the contract

<details><summary>Answers</summary>

1. (b) With quotes and article numbers, you can search the contract and check each row quickly.
2. (b) Always recheck calculated values; if how to count is unclear, ask an expert.
3. (a) A term with no quote from the contract is not a fact.

</details>


*All company names and data are fictional.*
