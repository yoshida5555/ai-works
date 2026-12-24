# Day 16｜KPI analysis (choose three numbers to watch each month, with formulas)

## Scene 1 (title)
- 画面: {"headline": "KPI analysis (choose three numbers to watch each month, with formulas)", "sub": "Day 16", "note": "A list of three KPIs for your company (formula, September and October values, when to check, and who to ask when it moves)"}
- ナレーション: Day 16. KPI analysis (choose three numbers to watch each month, with formulas). The goal of this lesson is to finish: A list of three KPIs for your company (formula, September and October values, when to check, and who to ask when it moves). It takes about 12 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["The monthly P&L is full of numbers. You don't know which ones to watch, so you notice a fall in profit too late.", "You read every line from top to bottom and calculate whatever catches your eye, so the numbers you look at change from month to month."]}
- ナレーション: Does this sound familiar? The monthly P&L is full of numbers. You don't know which ones to watch, so you notice a fall in profit too late. Before: You read every line from top to bottom and calculate whatever catches your eye, so the numbers you look at change from month to month.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["You have three numbers that fit your purpose, each with an Excel formula. You can check the same numbers the same way every month."]}
- ナレーション: After this lesson: You have three numbers that fit your purpose, each with an Excel formula. You can check the same numbers the same way every month.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["KPI: A number you keep watching to see whether work is going well. Short for key performance indicator.", "Gross margin: The share of revenue left after cost of sales. Divide gross profit by revenue.", "Cell reference: The address of a box in a spreadsheet. D8 means column D, row 8."]}
- ナレーション: First, a few key terms. KPI: A number you keep watching to see whether work is going well. Short for key performance indicator. Gross margin: The share of revenue left after cost of sales. Divide gross profit by revenue. Cell reference: The address of a box in a spreadsheet. D8 means column D, row 8.

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["Decide what you want to know before you choose numbers", "Recalculate the AI's percentages with an Excel formula", "Line up several months to learn what is normal"]}
- ナレーション: Here are 3 key points. Decide what you want to know before you choose numbers Recalculate the AI's percentages with an Excel formula Line up several months to learn what is normal

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "Excel (Google Sheets also works), to check the AI's math", "Can be completed on a free plan."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini, Excel (Google Sheets also works), to check the AI's math. Can be completed on a free plan.

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Paste your purpose and seven months of P&L into ACC-015 and send", "2. Check the October gross margin in Excel", "3. Copy the formula to the other months"]}
- ナレーション: Now, step by step. Step 1. Paste your purpose and seven months of P&L into ACC-015 and send. In "Industry and why you look at the numbers", enter "Wholesale of household goods (fictional company). Want to know quickly why profit fell in October". Paste everything in monthly_pl_2026.csv, including the headings, and send it to the AI. Step 2. Check the October gross margin in Excel. Open monthly_pl_2026.csv in Excel and type =D8/B8 in cell K8. If you see 0.37, the AI's 37.00% is right. Step 3. Copy the formula to the other months. Copy K8 and paste it into K2 to K7. April to September all show 0.4, which is 40.00%. Only October fell.

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Choose three of the candidates", "5. Add when to check and who to ask"]}
- ナレーション: Step 4. Choose three of the candidates. Keep the ones that help you learn why profit fell. In this example they are gross margin, advertising ratio and operating margin. Step 5. Add when to check and who to ask. Add two columns to your three KPIs: when you check it each month, and who you ask when it moves. Show your manager and agree on the three.

## Scene 9 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "Using the monthly P&L data below, suggest up to 5 KPIs (key indicators) worth tracking every month.\n\n# Company and purpose\n[PASTE HERE]\n\n# Output\n1. KPI table: KPI | What it tells you (one plain line) | Formula (in words) | Excel formula (cell references in the pasted table) | Values for the last 2 months\n2. What the data shows (facts only)\n3. What to find out (anything involving guesses goes here)\n\n# Rules\n- KPIs that need data not provided (customer counts, inventory, etc.) go in a separate list marked \"needs more data\".\n- Round rates to 2 decimal places and show the formula.\n- Write Excel formulas assuming the data, including headings, was pasted starting at cell A1.\n\n# Data\n[PASTE HERE]", "ai_table": [["KPI", "What it tells you", "Formula", "Excel (October)", "Sep", "Oct"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 10 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ Gross margin: 40.00% to 37.00% (Sep to Oct)", "□ Advertising ratio: 2.50% to 6.52%", "□ Operating margin: 5.80% to 0.53%", "□ Cell references match your rows and columns", "□ Three KPIs, each with a check date and a person to ask"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. Gross margin: 40.00% to 37.00% (Sep to Oct) Advertising ratio: 2.50% to 6.52% Operating margin: 5.80% to 0.53% Cell references match your rows and columns Three KPIs, each with a check date and a person to ask

## Scene 11 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["Excel gives a different answer from the AI → Check that the headings are in row 1 and October is in row 8. If not, send this with your actual row number: \"October is in row __. Correct the Excel formulas.\"", "Excel shows 0.37 or 37% without two decimal places → The math is right. On the Home tab, click the % button, then click Increase Decimal twice to show 37.00%."]}
- ナレーション: Common mistakes, and how to fix them. Excel gives a different answer from the AI. In that case: Check that the headings are in row 1 and October is in row 8. If not, send this with your actual row number: "October is in row __. Correct the Excel formulas." Excel shows 0.37 or 37% without two decimal places. In that case: The math is right. On the Home tab, click the % button, then click Increase Decimal twice to show 37.00%.

## Scene 12 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 13 (cta)
- 画面: {"headline": "Today's result", "sub": "A list of three KPIs for your company (formula, September and October values, when to check, and who to ask when it moves)", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
