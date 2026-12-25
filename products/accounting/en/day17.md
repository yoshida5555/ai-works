# Day 17｜Cash flow forecast (build a 3-month plan and spot short months early)

- Version: 1.0.0（2026-12-26） / Time: 13min / Paid
- Expert review: Pending (must be checked by a qualified reviewer before release)

## 1. The problem this solves
You have the planned receipts and payments, but turning them into monthly balances takes time. You notice a short month only just before it arrives.

## 2. Before / After
- **Before**: You add and subtract each item with a calculator and copy the results into a table. Every time one plan changes, you recalculate every month.
- **After**: You have one page with three months of expected balances, the short months and the amounts. If a plan changes, Excel formulas do the math again.

## 3. What you'll make
A draft 3-month cash flow plan (closing balances, months and amounts below the minimum, and points to raise with your manager)

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / Excel (Google Sheets also works), to check the AI's math

## 5. Plan needed
Can be completed on a free plan.

## Key terms
- **Cash flow plan**: A table that shows, month by month, when money comes in, when it goes out and how much is left.
- **Opening and closing balance**: How much is in the bank at the start and at the end of the month.
- **Minimum balance**: The amount your company has decided its bank balance should not fall below.

## Key points
- Opening balance plus money in, minus money out, is the closing balance
- One month's closing balance is the next month's opening balance
- Let the AI calculate and organize; people decide what to do about a shortfall

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Paste the minimum balance and the planned items into ACC-017 and send** — In "Minimum cash balance", enter "10,000.00 (example company rule)". Paste all of cash_plan_inputs_2026-11.csv, headings included, and send it to the AI.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
5. **Check the November closing balance in Excel** — Open cash_plan_inputs_2026-11.csv in Excel and type =C2+C3-SUM(C4:C10) in cell C11. If you see 20123.52, the AI's 20,123.52 is right.
6. **Calculate December and January the same way** — Type =C11 in D2 and =D11 in E2. Then copy C11 and paste it into D11 and E11. December shows 6798.52 and January shows 5378.52.
7. **Write down the short months and amounts** — December is 3,201.48 below the minimum and January is 4,621.48 below. Do not add the two. January's amount already includes December's shortfall.
8. **Put it on one page for your manager** — List the table, the short months and amounts, and what you want to discuss. Ask whether any payments, such as taxes, are missing from the plan. Do not say whether to borrow.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-017）
```text
From the planned receipts and payments below, build a 3-month cash flow plan.

# Minimum balance
[PASTE HERE]

# Output
1. Cash flow table: Month | Opening | In | Out | Net | Closing | vs. minimum balance (show the shortfall if below)
2. How it is calculated (example Excel formulas)
3. What the data shows (facts only)
4. Options to discuss with your manager (list options only; don't say which is best)

# Rules
- Don't add receipts or payments that aren't in the plan.
- Calculate Opening + In - Out, and show the calculation for every month in the table.
- Don't decide on financing or delaying payments. People decide.

# Planned receipts and payments
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/cash_plan_inputs_2026-11.csv`

## 9. Example output
1. Cash flow plan (3 months)
| Month | Opening | In | Out | Net | Closing | vs. minimum balance |
|---|---|---|---|---|---|---|
| Nov | 24,443.52 | 88,000.00 | 92,320.00 | -4,320.00 | 20,123.52 | above |
| Dec | 20,123.52 | 93,500.00 | 106,825.00 | -13,325.00 | 6,798.52 | short by 3,201.48 |
| Jan | 6,798.52 | 89,000.00 | 90,420.00 | -1,420.00 | 5,378.52 | short by 4,621.48 |

2. How it is calculated (Excel)
- Closing = Opening + In - Out (e.g. =B2+C2-D2)
- Next month's opening = this month's closing (e.g. =F2)
- December outflows are higher because payroll and social insurance are planned at 31,000.00 (including the bonus).

3. What the data shows
- The balance falls below the 10,000.00 minimum in December (6,798.52) and January (5,378.52).
- Outflows exceed inflows in all three months.

4. Options to discuss with your manager (people decide which to choose)
- Can any customers pay earlier? (ask Sales)
- Can supplier payment dates be discussed? (ask Purchasing)
- Is there unused room in credit lines or overdraft? (ask the finance lead or the bank)

## 10. Output checklist
- [ ] Closing: 20,123.52, then 6,798.52, then 5,378.52
- [ ] Each opening balance equals the last closing balance
- [ ] Short by 3,201.48 in December and 4,621.48 in January
- [ ] No receipts or payments were added
- [ ] It does not decide on loans or late payments

## 11. Common mistakes and fixes
- **December opens with 24,443.52, the same as November** → Send: "Use the previous month's closing balance as the opening balance, and recalculate December and January."
- **The AI added items you did not provide, such as a tax payment** → Send: "Remove any receipts or payments that are not in the plan and recalculate." If the payment is real, confirm the amount first, then add it to your data.
- **Excel does not show 20123.52** → Check that the bank balance at Oct 31 is in row 2 and the loan repayment is in row 10. If not, change the cell references to match your rows.
- **The formulas were gone when you reopened the file** → A CSV file cannot store formulas. Choose File, then Save As, and set the type to Excel Workbook.
- **The AI says "You should borrow from the bank"** → Send: "Do not say which option is best. List only the options and who to ask about each."
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### See what happens if a receipt is late
```text
Using the cash flow plan above, make a table for the case where 10% of December's "Collections from customers" arrives in January instead. Change only this receipt and keep everything else the same. For each month, show: Original closing | Closing if late | Difference. Write "negative" for any month where the balance falls below zero. Do not comment on how likely the delay is or suggest what to do.
```
### Check for a shortfall in the middle of a month
```text
Even when the month-end balance is fine, cash can run short in the middle of the month. Put the dates and amounts below in date order and make a table with the balance after each item. If a receipt and a payment fall on the same day, calculate the payment first. Below the table, give the day with the lowest balance and the amount. Leave out items with no date and list them separately under "date to be confirmed".

Balance at the start of the month: [PASTE HERE]
Dates and amounts of receipts and payments: [PASTE HERE]
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d17.mp4`
- Short video: short-d17 (not yet produced)

## 14. Quick quiz
1. December opens with 20,123.52. Money in is 93,500.00 and money out is 106,825.00. What is the closing balance?
   - (a) 33,448.52
   - (b) 6,798.52
   - (c) 11,118.52
2. You are below the minimum by 3,201.48 in December and 4,621.48 in January. How much extra cash in December would keep both months at the minimum?
   - (a) 3,201.48
   - (b) 4,621.48
   - (c) 7,822.96
3. 10% of December's receipts of 93,500.00 will arrive in January instead. What is the December closing balance?
   - (a) It stays at 6,798.52
   - (b) It becomes 5,378.52
   - (c) It becomes -2,551.48

<details><summary>Answers</summary>

1. (b) Add 93,500.00 to 20,123.52 and subtract 106,825.00. 33,448.52 comes from swapping money in and money out, and 11,118.52 comes from opening with the October balance of 24,443.52.
2. (b) Cash added in December is still there in January, so you need the larger amount, 4,621.48. 7,822.96 comes from adding the two by mistake. Your manager or finance lead decides how to find the cash.
3. (c) December receipts fall by 9,350.00, so subtract 9,350.00 from 6,798.52. Once the money arrives, January still closes at 5,378.52, but December does not have enough cash for its payments. Tell your manager early.

</details>


*All company names and data are fictional.*
