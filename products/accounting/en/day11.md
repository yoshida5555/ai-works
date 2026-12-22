# Day 11｜Expense categorization (an expense list with suggested accounts and a needs-review list)

- Version: 1.0.0（2026-12-20） / Time: 10min / Paid
- Expert review: Pending (must be checked by a qualified reviewer before release)

## 1. The problem this solves
Every time you look at an expense line, you hesitate over which account to use. Is it a meeting expense or client entertainment? Office supplies or equipment? Looking it up each time means busy months never get finished.

## 2. Before / After
- **Before**: You go through receipts and statements one by one, checking last month's books and the chart of accounts. Anything you are unsure about gets put aside and you ask your manager about it all at month end.
- **After**: Paste the expense list, and each line gets a suggested account and a reason, plus totals by account and a "needs review" list. You only need to check the uncertain and high-value lines.

## 3. What you'll make
Expense list with suggested accounts and a needs-review list (a person decides the final accounts)

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / A spreadsheet app (to recalculate the totals)

## 5. Plan needed
Can be completed on a free plan (for more than 100 lines, a paid plan that accepts file uploads is easier).

## Key terms
- **Account**: The name used to group money in and out by type, for example "Travel" for transport or "Office supplies" for stationery. Your company's chart of accounts lists the ones you use.
- **Meeting expenses vs client entertainment**: Internal meetings and light refreshments usually go to meeting expenses; dinners and gifts for clients usually go to client entertainment. Your company's rules decide where the line is.
- **Needs review**: A line where the AI does not choose an account and passes it to a person instead, such as an expensive purchase or a line whose purpose is unclear.

## Key points
- If you have your company's chart of accounts, paste it too and have the AI choose only from it
- Have lines above a set amount, and lines whose purpose is unclear, marked "needs review"
- Recalculate the line count, the total and the sum of the account totals in a spreadsheet

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Open the sample expense list** — Open expenses_2026-10.csv from "Sample files" in the web app. It has 20 lines totalling 3,287.46 (fictional data).
5. **Open ACC-004 in the web app and fill in the 3 fields** — Leave the accounts field empty (or paste your company's list), enter "1000" as the needs-review amount, and paste the whole file into the expense list field. At work, hide personal names and card numbers first.
6. **Click "Build prompt" -> "Copy" -> paste into the AI and send** — Follow the common steps.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
7. **Check the line count, the total and the account totals** — Use the SUM function in your spreadsheet to check that the count and total match the original file and that the account totals add up to the overall total.
8. **Decide the needs-review and borderline lines yourself** — Ask your manager or accountant about needs-review lines. Compare meeting expenses and client entertainment with your company's rules, and write the chosen accounts into the list.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-004）
```text
You are a bookkeeper at a small business. Suggest an expense account for each line of the list below.

# Accounts to use
[PASTE HERE]
(If blank, use accounts commonly used by small businesses.)

# Output format
1. A table I can paste into Excel: Date | Description | Amount | Suggested account | Reason (max 8 words)
2. Totals by account, plus the overall line count and total amount
3. A 'needs review' list

# Rules
- Mark anything at or above [PASTE HERE], or anything you cannot judge from the description, as "Needs review" and say what should be checked.
- Do not change any amounts.
- Do not make final tax decisions. Tax rules differ by country; this is a draft for a person to check.

# Expense list
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/expenses_2026-10.csv`

## 9. Example output
(20 rows; excerpt)
| Date | Description | Amount | Suggested account | Reason |
|---|---|---|---|---|
| 2026-10-02 | Train tickets, round trip for business trip | 294.40 | Travel | Business trip |
| 2026-10-06 | Cloud accounting software, monthly fee | 32.78 | Software subscriptions | Monthly software fee |
| 2026-10-20 | Online ads, October | 550.00 | Advertising | Ad spend |
| 2026-10-23 | Stamp duty x10 | 20.00 | Taxes & duties | Duty paid |
| 2026-10-31 | Laptop x1 (1,650.00 incl. tax) | 1,650.00 | Needs review | Equipment above threshold |

Totals by account
| Account | Amount |
|---|---|
| Travel | 348.20 |
| Office supplies | 107.58 |
| Client entertainment | 274.40 |
| Software subscriptions | 32.78 |
| Postage & communication | 67.00 |
| Books & subscriptions | 30.80 |
| Meeting expenses | 78.00 |
| Bank charges | 4.40 |
| Advertising | 550.00 |
| Training | 110.00 |
| Taxes & duties | 20.00 |
| Shipping | 14.30 |
| Needs review | 1,650.00 |
Lines: 20   Total: 3,287.46

Needs review
- Laptop 1,650.00: ask your accountant whether to capitalize it as equipment or expense it under local rules

## 10. Output checklist
- [ ] 20 lines, total 3,287.46 match the file
- [ ] Account totals also add up to 3,287.46
- [ ] Needs review: laptop 1,650.00
- [ ] Check meeting 78.00 vs entertainment 274.40 with your rules
- [ ] No amounts were changed

## 11. Common mistakes and fixes
- **The AI put the expensive laptop under "Office supplies"** → Send: "For lines of 1,000 or more, do not choose an account. Mark them 'needs review' and say what needs checking." Ask your accountant whether to capitalize it.
- **The account totals do not add up to the overall total** → Send: "Recalculate the account totals and check that they add up to the overall total. Show any lines that do not match." Check with SUM yourself too.
- **It used accounts your company does not have** → Paste your chart of accounts and send: "Use only the accounts in this list. Mark lines that do not fit as 'needs review'."
- **It put a coffee meeting with a client and a client dinner under the same account** → Write your company's rule and send it, for example: "Our rule: refreshments at meetings up to 50.00 per person are meeting expenses; client dinners and gifts are client entertainment. Reclassify using this rule."
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Draft a request to check the needs-review lines
```text
For the needs-review list above, draft a short request to my manager or accountant. For each line, give the date, description, amount, what needs checking and possible accounts. Do not decide the account.
```
### Write a decision guide for next month
```text
Based on this categorization, make a decision guide as a table (Example description | Account | How to decide). For easily confused pairs such as meeting expenses and client entertainment, add one line on how to tell them apart. My manager and I set the final rules.
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d11.mp4`
- Short video: short-d11 (not yet produced)

## 14. Quick quiz
1. What is the right way to use AI-suggested accounts?
   - (a) Enter the AI's suggestions straight into the accounting software
   - (b) Check the suggestions and reasons, and decide needs-review and borderline lines yourself
   - (c) Delete lines whose totals do not match
2. The AI marked a 1,650.00 laptop as "needs review". What next?
   - (a) Record it as office supplies
   - (b) Ask your manager or accountant whether to capitalize it
   - (c) Remove it from the list
3. What must you always recalculate in the AI's result?
   - (a) The line count, the total and the sum of the account totals
   - (b) The length of each reason
   - (c) The order of the columns

<details><summary>Answers</summary>

1. (b) The AI's accounts are suggestions. Check the reasons, and decide needs-review and borderline lines using company rules and your accountant's advice.
2. (b) Expensive equipment needs a decision on whether to treat it as an asset. Follow your company's rules and your accountant's advice.
3. (a) AI can make calculation mistakes. Use SUM to check that the count and total match the original data and that the account totals add up to the total.

</details>


*All company names and data are fictional.*
