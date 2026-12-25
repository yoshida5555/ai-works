# Day 17｜Cash flow forecast (build a 3-month plan and spot short months early)

## Scene 1 (title)
- 画面: {"headline": "Cash flow forecast (build a 3-month plan and spot short months early)", "sub": "Day 17", "note": "A draft 3-month cash flow plan (closing balances, months and amounts below the minimum, and points to raise with your manager)"}
- ナレーション: Day 17. Cash flow forecast (build a 3-month plan and spot short months early). The goal of this lesson is to finish: A draft 3-month cash flow plan (closing balances, months and amounts below the minimum, and points to raise with your manager). It takes about 13 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["You have the planned receipts and payments, but turning them into monthly balances takes time. You notice a short month only just before it arrives.", "You add and subtract each item with a calculator and copy the results into a table. Every time one plan changes, you recalculate every month."]}
- ナレーション: Does this sound familiar? You have the planned receipts and payments, but turning them into monthly balances takes time. You notice a short month only just before it arrives. Before: You add and subtract each item with a calculator and copy the results into a table. Every time one plan changes, you recalculate every month.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["You have one page with three months of expected balances, the short months and the amounts. If a plan changes, Excel formulas do the math again."]}
- ナレーション: After this lesson: You have one page with three months of expected balances, the short months and the amounts. If a plan changes, Excel formulas do the math again.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["Cash flow plan: A table that shows, month by month, when money comes in, when it goes out and how much is left.", "Opening and closing balance: How much is in the bank at the start and at the end of the month.", "Minimum balance: The amount your company has decided its bank balance should not fall below."]}
- ナレーション: First, a few key terms. Cash flow plan: A table that shows, month by month, when money comes in, when it goes out and how much is left. Opening and closing balance: How much is in the bank at the start and at the end of the month. Minimum balance: The amount your company has decided its bank balance should not fall below.

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["Opening balance plus money in, minus money out, is the closing balance", "One month's closing balance is the next month's opening balance", "Let the AI calculate and organize; people decide what to do about a shortfall"]}
- ナレーション: Here are 3 key points. Opening balance plus money in, minus money out, is the closing balance One month's closing balance is the next month's opening balance Let the AI calculate and organize; people decide what to do about a shortfall

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "Excel (Google Sheets also works), to check the AI's math", "Can be completed on a free plan."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini, Excel (Google Sheets also works), to check the AI's math. Can be completed on a free plan.

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Paste the minimum balance and the planned items into ACC-017 and send", "2. Check the November closing balance in Excel", "3. Calculate December and January the same way"]}
- ナレーション: Now, step by step. Step 1. Paste the minimum balance and the planned items into ACC-017 and send. In "Minimum cash balance", enter "10,000.00 (example company rule)". Paste all of cash_plan_inputs_2026-11.csv, headings included, and send it to the AI. Step 2. Check the November closing balance in Excel. Open cash_plan_inputs_2026-11.csv in Excel and type =C2+C3-SUM(C4:C10) in cell C11. If you see 20123.52, the AI's 20,123.52 is right. Step 3. Calculate December and January the same way. Type =C11 in D2 and =D11 in E2. Then copy C11 and paste it into D11 and E11. December shows 6798.52 and January shows 5378.52.

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Write down the short months and amounts", "5. Put it on one page for your manager"]}
- ナレーション: Step 4. Write down the short months and amounts. December is 3,201.48 below the minimum and January is 4,621.48 below. Do not add the two. January's amount already includes December's shortfall. Step 5. Put it on one page for your manager. List the table, the short months and amounts, and what you want to discuss. Ask whether any payments, such as taxes, are missing from the plan. Do not say whether to borrow.

## Scene 9 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "From the planned receipts and payments below, build a 3-month cash flow plan.\n\n# Minimum balance\n[PASTE HERE]\n\n# Output\n1. Cash flow table: Month | Opening | In | Out | Net | Closing | vs. minimum balance (show the shortfall if below)\n2. How it is calculated (example Excel formulas)\n3. What the data shows (facts only)\n4. Options to discuss with your manager (list options only; don't say which is best)\n\n# Rules\n- Don't add receipts or payments that aren't in the plan.\n- Calculate Opening + In - Out, and show the calculation for every month in the table.\n- Don't decide on financing or delaying payments. People decide.\n\n# Planned receipts and payments\n[PASTE HERE]", "ai_table": [["Month", "Opening", "In", "Out", "Net", "Closing", "vs. minimum balance"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 10 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ Closing: 20,123.52, then 6,798.52, then 5,378.52", "□ Each opening balance equals the last closing balance", "□ Short by 3,201.48 in December and 4,621.48 in January", "□ No receipts or payments were added", "□ It does not decide on loans or late payments"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. Closing: 20,123.52, then 6,798.52, then 5,378.52 Each opening balance equals the last closing balance Short by 3,201.48 in December and 4,621.48 in January No receipts or payments were added It does not decide on loans or late payments

## Scene 11 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["December opens with 24,443.52, the same as November → Send: \"Use the previous month's closing balance as the opening balance, and recalculate December and January.\"", "The AI added items you did not provide, such as a tax payment → Send: \"Remove any receipts or payments that are not in the plan and recalculate.\" If the payment is real, confirm the amount first, then add it to your data."]}
- ナレーション: Common mistakes, and how to fix them. December opens with 24,443.52, the same as November. In that case: Send: "Use the previous month's closing balance as the opening balance, and recalculate December and January." The AI added items you did not provide, such as a tax payment. In that case: Send: "Remove any receipts or payments that are not in the plan and recalculate." If the payment is real, confirm the amount first, then add it to your data.

## Scene 12 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 13 (cta)
- 画面: {"headline": "Today's result", "sub": "A draft 3-month cash flow plan (closing balances, months and amounts below the minimum, and points to raise with your manager)", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
