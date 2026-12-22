# Day 6｜Organizing accounting data (clean up inconsistent bank descriptions)

- Version: 1.0.0（2026-12-11） / Time: 15min / Paid
- Expert review: Not required (no accounting, tax or audit judgments)

## 1. The problem this solves
Bank statement descriptions are abbreviated or inconsistent, so you can't total them by customer or match them to invoices.

## 2. Before / After
- **Before**: You read the statement line by line, work out which customer "TRANSFER AOZORA TRADING" is, and retype the names by hand.
- **After**: Paste the statement and your customer list, and you get a table with readable descriptions, official customer names and a confidence level. A balance check confirms that no amount was changed.

## 3. What you'll make
Cleaned transaction data

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / Excel or Google Sheets (for the check)

## 5. Plan needed
Can be completed on a free plan (the sample has 9 rows; in real work, paste about 100 rows at a time).

## Key terms
- **Inconsistent naming**: The same counterparty written in different ways, such as "AOZORA TRADING" and "Aozora Trading Co.". It makes totals come out wrong.
- **Bank description**: The short text on each statement line that says who paid or what was paid. Banks often shorten or capitalize it.
- **Confidence**: How sure the AI is about the counterparty it chose. A person checks the medium and low rows.

## Key points
- The AI may change only the text. Tell it not to change any amount, and confirm with the balance check
- Have the AI pick counterparties from your own list. Don't let it invent new ones
- A person decides the medium and low confidence rows by checking the invoices

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Open the sample bank statement** — Open bank_statement_2026-10.csv from "Sample files" in the web app. Row 1 is the opening balance, followed by 8 transactions (fictional data).
5. **Open ACC-013 in the web app and fill in the two fields** — Enter the 5 official names, one per line, in the customer list, and paste the CSV contents into the statement field. In real work, remove account numbers and personal names first.
6. **Click "Build prompt" -> "Copy" -> paste into the AI and send** — Follow the common steps.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
7. **Check the returned table and the balance check** — Check that there are 8 rows, that the amounts match the original statement, and that the check says "match".
8. **Decide the medium-confidence row and save** — The deposit on October 28 has two candidates. Check it against the invoice amount, decide the counterparty, then paste the table into Excel and save it.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-013）
```text
Clean up the descriptions in the bank statement below and match each one to an official name from the list.

# Output table
Date | Original description | Cleaned description | Counterparty (official name from the list) | Deposit | Withdrawal | Confidence (high / medium / low)

# Rules
- Make descriptions easy to read: normal capitalization, no codes or truncation marks.
- If the counterparty is not in the list, leave that column blank and write only what the description shows (rent, payroll, etc.).
- If two or more names in the list look similar, set confidence to medium or lower and show both candidates.
- Do not change any amount. Leave out the "Opening balance" row and use it for the check.
- After the table, calculate "Check: opening balance + total deposits - total withdrawals = balance on the last row" and write match / no match.

# Customer and supplier list
[PASTE HERE]

# Bank statement
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/bank_statement_2026-10.csv`

## 9. Example output
| Date | Original description | Cleaned description | Counterparty | Deposit | Withdrawal | Confidence |
|---|---|---|---|---|---|---|
| 2026-10-05 | TRANSFER AOZORA TRADING | Transfer from Aozora Trading | Aozora Trading Co. | 5,500.00 |  | High |
| 2026-10-10 | DIRECT DEBIT RENT | Direct debit: rent | (not in list: rent) |  | 3,300.00 | High |
| 2026-10-15 | TRANSFER MIDORI INDUSTRIES | Transfer from Midori Industries | Midori Industries Ltd. | 4,180.00 |  | High |
| 2026-10-20 | PAYROLL | Payroll | (not in list: payroll) |  | 12,500.00 | High |
| 2026-10-25 | TRANSFER YAMANAMI STORE | Transfer to Yamanami Store | Yamanami Store |  | 2,750.00 | High |
| 2026-10-25 | TRANSFER FEE | Bank transfer fee | (not in list: bank fee) |  | 6.60 | High |
| 2026-10-28 | TRANSFER KOGERA TRADING | Transfer from Kogera Trading | Kogera Trading Co. (candidate: Kogera Industries Ltd.) | 1,320.00 |  | Medium |
| 2026-10-31 | INTEREST | Interest received | (not in list: interest) | 0.12 |  | High |

Check: opening balance 32,000.00 + total deposits 11,000.12 - total withdrawals 18,556.60 = 24,443.52 -> matches the last row

Points to confirm
- The 10/28 deposit says "Trading", so Kogera Trading Co. is likely, but confirm against the invoice amount.

## 10. Output checklist
- [ ] The table has 8 rows (same as the statement, without the opening balance)
- [ ] Deposits total 11,000.12 and withdrawals 18,556.60, matching your own SUM (sample)
- [ ] 32,000.00 + deposits - withdrawals = 24,443.52, matching the last row's balance
- [ ] You decided the medium and low confidence rows yourself, using invoices
- [ ] No account numbers or personal names were pasted into the AI

## 11. Common mistakes and fixes
- **The AI's table has fewer rows than the statement** → Send: "The original statement has 8 rows. Please redo the table including the missing rows."
- **The check says "no match"** → Compare the amounts in the AI's table with the original statement row by row. If any differ, don't use the AI's table; the original amounts are correct.
- **The AI made up a counterparty name that is not in your list** → Send: "Use only names from the list. If there is no match, leave the column blank."
- **The table is misaligned and won't paste into Excel** → Send: "Please output the table again as tab-separated text I can paste into Excel."
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Total deposits and withdrawals by counterparty
```text
Using the table you just cleaned up, make a table of total deposits, total withdrawals and number of entries for each counterparty (for rows not in the list, use what they are for). Finally, write the overall deposit and withdrawal totals and check that they match the original table.
```
### Build a lookup table for next month
```text
From the table above, make a lookup table of "bank description (as written) -> official counterparty name". Leave out medium and low confidence rows and list them separately. Output it as tab-separated text I can paste into Excel.
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d06.mp4`
- Short video: short-d06 (not yet produced)

## 14. Quick quiz
1. When you ask an AI to clean up a bank statement, which instruction must you always include?
   - (a) Do not change any amount
   - (b) Make the descriptions as short as possible
   - (c) Choose counterparty names freely
2. Two names in your list look like "KOGERA TRADING". What do you do?
   - (a) Accept whichever one the AI chose
   - (b) Mark it medium confidence and decide it yourself against the invoice amount
   - (c) Delete that row
3. How do you check that the AI's cleaned table has no amount errors?
   - (a) Ask the AI "Is this correct?"
   - (b) Check that opening balance + deposits - withdrawals equals the last row's balance
   - (c) Just count the rows

<details><summary>Answers</summary>

1. (a) Only the text may change. You confirm the amounts are unchanged with the balance check.
2. (b) When there are several candidates, don't let the AI decide. A person confirms it using the supporting document.
3. (b) The balance check reliably catches copied amounts that changed and rows that went missing.

</details>


*All company names and data are fictional.*
