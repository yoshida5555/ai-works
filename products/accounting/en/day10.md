# Day 10｜Bank reconciliation (a list of differences and a draft reconciliation statement)

- Version: 1.0.0（2026-12-19） / Time: 12min / Paid
- Expert review: Pending (must be checked by a qualified reviewer before release)

## 1. The problem this solves
At month end, the bank balance and the book balance do not agree, and finding the cause line by line takes a long time. When several causes overlap, you do not know where to start.

## 2. Before / After
- **Before**: You print the bank statement and the cash book, tick them off line by line, note why they differ and add things up on a calculator, again and again until they agree.
- **After**: Paste the bank statement and cash book CSVs, and you get a list of differences (book needs correcting / timing) and a draft bank reconciliation with formulas. You only need to check the causes against documents and decide on corrections.

## 3. What you'll make
Draft bank reconciliation statement (a person decides on corrections)

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / A spreadsheet app or text editor (to open the CSV files)

## 5. Plan needed
Can be completed on a free plan (when pasting text).

## Key terms
- **Bank reconciliation statement**: A table that adds and subtracts each cause of difference so the bank balance and the book balance end up at the same amount. It explains why they did not agree.
- **Timing difference**: An item already in the books that the bank processes next month, for example. Neither side is wrong, it clears by itself, so the books need no correction.
- **Transposition error**: Copying digits in the wrong order, e.g. recording 4,180.00 as 4,810.00. When digits are swapped, the difference divides evenly by 9.

## Key points
- Paste the bank statement and the cash book exactly as they are
- Have the AI split differences into "book needs correcting" and "timing difference (no correction)"
- Have it show with formulas whether the adjusted balances agree, and recalculate them yourself

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Open the sample bank statement and cash book** — Open bank_statement_2026-10.csv (bank statement) and cash_ledger_2026-10.csv (cash book) from "Sample files" in the web app. The last rows show 24,443.52 for the bank and 22,880.00 for the books (fictional data).
5. **Open ACC-005 in the web app and fill in the 3 fields** — Enter "October 2026" for the period, and paste the whole of each file into the bank statement and cash book fields. At work, hide account numbers and real names first.
6. **Click "Build prompt" -> "Copy" -> paste into the AI and send** — Follow the common steps.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
7. **Check the balances, the difference and the adjusted balances** — Check that the closing balances match the last row of each file and that the difference is bank minus books. Work through the formulas on your own calculator and check both sides reach the same amount.
8. **Check the correction items against documents and save your notes** — For items marked "Correct books", check the cause with remittance advice or invoices. Post corrections only after your manager checks them. Note timing items to confirm on next month's statement.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-005）
```text
You are doing the bank reconciliation for [PASTE HERE]. Compare the bank statement with the cash book.

# Steps
1. Show the closing bank balance, the closing book balance and the difference
2. Match line by line on amount and date, and list every item that does not match
3. Split the differences into "book needs correcting" and "timing difference (no correction)"
4. Prepare a bank reconciliation and show with formulas that the adjusted balances agree

# Output format
- Difference table: No | Date | Item | Bank | Book | Difference | Type | Suggested action
- Bank reconciliation (with formulas)

# Rules
- Do not invent transactions. If you cannot find the cause of a difference, write "cause unknown".
- If the adjusted balances do not agree, say so clearly.

# Bank statement
[PASTE HERE]

# Cash book
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/bank_statement_2026-10.csv`
- `sample-data/en/cash_ledger_2026-10.csv`

## 9. Example output
Closing bank balance: 24,443.52   Closing book balance: 22,880.00   Difference: 1,563.52

| No | Date | Item | Bank | Book | Difference | Type | Suggested action |
|---|---|---|---|---|---|---|---|
| 1 | 10/25 | Transfer fee | -6.60 | none | -6.60 | Correct books | Record bank charge 6.60 |
| 2 | 10/28 | Receipt from Kogera Trading | +1,320.00 | none | +1,320.00 | Correct books | Confirm and record the receipt |
| 3 | 10/31 | Interest | +0.12 | none | +0.12 | Correct books | Record interest 0.12 |
| 4 | 10/15 | Midori Industries receipt | +4,180.00 | +4,810.00 | -630.00 | Correct books | Posting error; change to 4,180.00 |
| 5 | 10/31 | Payment to Shirakaba Supply | none | -880.00 | +880.00 | Timing | Confirm on November statement |

Bank reconciliation
Book balance 22,880.00 - 6.60 + 1,320.00 + 0.12 - 630.00 = 23,563.52
Bank balance 24,443.52 - 880.00 (payment not yet processed) = 23,563.52
-> Adjusted balances agree (23,563.52)

## 10. Output checklist
- [ ] Bank 24,443.52 - books 22,880.00 = 1,563.52
- [ ] Corrections: -6.60 +1,320.00 +0.12 -630.00
- [ ] Timing: Shirakaba Supply payment 880.00
- [ ] Both adjusted balances agree at 23,563.52
- [ ] No "cause unknown" items remain

## 11. Common mistakes and fixes
- **The AI listed a transaction that is not in either file (e.g. "probably a bank charge")** → Send: "Do not invent transactions that are not in the bank statement or the cash book. Write 'cause unknown' if you cannot find the cause." If anything stays unknown, check the bank records yourself.
- **It says the balances agree when they do not** → Recalculate the formulas yourself. If they do not agree, send: "Recalculate the adjusted balances. If they do not agree, say so clearly."
- **It matched up two transactions with the same date and amount by mistake** → Send: "Match on date, amount and description." Descriptions are written differently by the bank and in the books, so compare the customer or supplier name.
- **It marked a payment the bank processed after month end as "Correct books"** → If the books are right and the bank is just later, it is a timing difference. Send: "Reclassify this item as a timing difference to confirm on next month's statement."
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Also draft the correcting entries
```text
For the items marked "Correct books" above, draft correcting journal entries as a table (Date | Debit account | Debit amount | Credit account | Credit amount | Reason). If you do not know what a receipt is for, do not choose an account: mark it "to confirm" and say who to ask about what. My manager and I make the final decision.
```
### List what to check next month
```text
For the items classified as timing differences, make a checklist of what to confirm on next month's bank statement (date, amount, description). Also say who to ask about what if they are not processed next month. Do not invent transactions.
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d10.mp4`
- Short video: short-d10 (not yet produced)

## 14. Quick quiz
1. What is a bank reconciliation statement for?
   - (a) Explaining each cause of difference so the bank and book balances reach the same amount
   - (b) Finding the bank's mistakes and making the bank correct them
   - (c) Adding up the month's receipts
2. A payment recorded in the books on October 31 was processed by the bank on November 1. What type is it?
   - (a) Book needs correcting
   - (b) Timing difference (no correction)
   - (c) Cause unknown
3. The AI's reconciliation says the adjusted balances agree. What next?
   - (a) Post the corrections to the accounting software right away
   - (b) Recalculate the formulas yourself and check the correction items against documents
   - (c) Throw away the list of differences

<details><summary>Answers</summary>

1. (a) The statement shows why the balances differ, cause by cause. Most differences are items missing from the books or timing differences.
2. (b) The books are right; the bank just processed it next month, so it is a timing difference. Confirm it on next month's statement.
3. (b) The AI's reconciliation is a draft. Check the arithmetic yourself, confirm causes with documents, and correct the books after your manager checks.

</details>


*All company names and data are fictional.*
