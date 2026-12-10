# Day 5｜Working with Excel and spreadsheets (let AI write formulas, then check them)

## Scene 1 (title)
- 画面: {"headline": "Working with Excel and spreadsheets (let AI write formulas, then check them)", "sub": "Day 5", "note": "AI-written formulas and a test table"}
- ナレーション: Day 5. Working with Excel and spreadsheets (let AI write formulas, then check them). The goal of this lesson is to finish: AI-written formulas and a test table. It takes about 15 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["You don't know functions like SUMIFS or COUNTIF, so you total accounts and count entries with a calculator or by hand, which takes time.", "You filter the expense list and add up each account with a calculator. You repeat this every month, and it's hard to notice a missed line."]}
- ナレーション: Does this sound familiar? You don't know functions like SUMIFS or COUNTIF, so you total accounts and count entries with a calculator or by hand, which takes time. Before: You filter the expense list and add up each account with a calculator. You repeat this every month, and it's hard to notice a missed line.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["Describe the totals you need in plain words and get ready-to-paste formulas plus a way to check them without formulas. You use a formula only after its answer matches the status-bar sum."]}
- ナレーション: After this lesson: Describe the totals you need in plain words and get ready-to-paste formulas plus a way to check them without formulas. You use a formula only after its answer matches the status-bar sum.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["Function / formula: A ready-made calculation such as \"=SUM(C2:C21)\" that you type into a cell.", "Cell range: The first and last cells used in a calculation, such as \"C2:C21\": column C from row 2 to row 21.", "SUMIFS: A function that adds only the rows that meet a condition. Example: add amounts only where the account is \"Travel\".", "Status bar: The strip at the very bottom of the Excel window. When you select cells it shows their sum and count, which you can use to check without formulas."]}
- ナレーション: First, a few key terms. Function / formula: A ready-made calculation such as "=SUM(C2:C21)" that you type into a cell. Cell range: The first and last cells used in a calculation, such as "C2:C21": column C from row 2 to row 21. SUMIFS: A function that adds only the rows that meet a condition. Example: add amounts only where the account is "Travel". Status bar: The strip at the very bottom of the Excel window. When you select cells it shows their sum and count, which you can use to check without formulas.

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["Give the AI only the column layout and what you want. It can write formulas without your amounts or names", "Always check a formula's answer another way: filter plus the status-bar sum", "If the answers don't match, first suspect the range (does it reach the last row?) and the condition text (is it spelled exactly the same?)"]}
- ナレーション: Here are 3 key points. Give the AI only the column layout and what you want. It can write formulas without your amounts or names Always check a formula's answer another way: filter plus the status-bar sum If the answers don't match, first suspect the range (does it reach the last row?) and the condition text (is it spelled exactly the same?)

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "Excel or Google Sheets", "Can be completed on a free plan (you share only the column layout with the AI, not the data)."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini, Excel or Google Sheets. Can be completed on a free plan (you share only the column layout with the AI, not the data).

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Open the sample expense list", "2. Open ACC-012 in the web app and fill in the form", "3. Click Build prompt -> Copy -> paste into the AI and send"]}
- ナレーション: Now, step by step. Step 1. Open the sample expense list. In the web app, open Sample files, download expenses_2026-10_answer.csv and open it in Excel (or Google Sheets). Column A is Date, B Description, C Amount, D Account; data is in rows 2-21 (fictional data). Step 2. Open ACC-012 in the web app and fill in the form. Enter your app, the table layout (column letters, headings, row range) and the totals you need (total amount, total for Travel, number of entries, entries of 100.00 or more). Don't enter the amounts themselves. Step 3. Click Build prompt -> Copy -> paste into the AI and send. Same as the common steps.

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Paste the formulas into F2-F5", "5. Check without formulas and save the test table"]}
- ナレーション: Step 4. Paste the formulas into F2-F5. Copy the formula column and paste into empty cells (such as F2). If numbers appear, it worked. If you see an error, check Common mistakes. Step 5. Check without formulas and save the test table. Select C2:C21 and read the sum in the status bar, then filter column D to "Travel" and read the sum. Confirm each matches the formula, and save the results as a table.

## Scene 9 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "Write formulas for [PASTE HERE]. I am not familiar with formulas.\n\n# Table layout\n[PASTE HERE]\n\n# What I want\n[PASTE HERE]\n\n# Output\n1. For each item: cell to enter | formula (ready to copy) | what it does (one plain sentence)\n2. Test table: how to check each answer without formulas (filters, the sum shown in the status bar, etc.)\n3. Three common errors (such as #VALUE!) and how to fix them\n\n# Rules\n- Do not use columns or rows that are not in the layout.\n- Only use functions available in [PASTE HERE].\n- Do not write the calculated results (I will check them in my own sheet).", "ai_table": [["What", "Cell", "Formula", "What it does"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 10 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ The total-amount formula matches the status-bar sum when you select C2:C21 (3,287.46 with the sample data)", "□ The Travel total (348.20 with the sample data) matches the sum after filtering column D", "□ Number of entries is 20 and entries of 100.00 or more is 5 (sample data)", "□ Formula ranges reach the last row of data (row 21)", "□ You did not paste real amounts, customer names or personal names into the AI"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. The total-amount formula matches the status-bar sum when you select C2:C21 (3,287.46 with the sample data) The Travel total (348.20 with the sample data) matches the sum after filtering column D Number of entries is 20 and entries of 100.00 or more is 5 (sample data) Formula ranges reach the last row of data (row 21) You did not paste real amounts, customer names or personal names into the AI

## Scene 11 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["Pasting the formula shows #NAME? → Check the function name, commas and brackets for typos or non-standard characters and retype them. If it still appears, tell the AI \"I get #NAME?. My app is ...\".", "The Travel total is 0 → Check that the condition text matches the account name in the table exactly. If there are leading or trailing spaces, ask the AI \"Also show me how to remove spaces in column D\"."]}
- ナレーション: Common mistakes, and how to fix them. Pasting the formula shows #NAME?. In that case: Check the function name, commas and brackets for typos or non-standard characters and retype them. If it still appears, tell the AI "I get #NAME?. My app is ...". The Travel total is 0. In that case: Check that the condition text matches the account name in the table exactly. If there are leading or trailing spaces, ask the AI "Also show me how to remove spaces in column D".

## Scene 12 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 13 (cta)
- 画面: {"headline": "Today's result", "sub": "AI-written formulas and a test table", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
