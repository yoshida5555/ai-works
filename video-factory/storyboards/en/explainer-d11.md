# Day 11｜Expense categorization (an expense list with suggested accounts and a needs-review list)

## Scene 1 (title)
- 画面: {"headline": "Expense categorization (an expense list with suggested accounts and a needs-review list)", "sub": "Day 11", "note": "Expense list with suggested accounts and a needs-review list (a person decides the final accounts)"}
- ナレーション: Day 11. Expense categorization (an expense list with suggested accounts and a needs-review list). The goal of this lesson is to finish: Expense list with suggested accounts and a needs-review list (a person decides the final accounts). It takes about 10 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["Every time you look at an expense line, you hesitate over which account to use. Is it a meeting expense or client entertainment? Office supplies or equipment? Looking it up each time means busy months never get finished.", "You go through receipts and statements one by one, checking last month's books and the chart of accounts. Anything you are unsure about gets put aside and you ask your manager about it all at month end."]}
- ナレーション: Does this sound familiar? Every time you look at an expense line, you hesitate over which account to use. Is it a meeting expense or client entertainment? Office supplies or equipment? Looking it up each time means busy months never get finished. Before: You go through receipts and statements one by one, checking last month's books and the chart of accounts. Anything you are unsure about gets put aside and you ask your manager about it all at month end.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["Paste the expense list, and each line gets a suggested account and a reason, plus totals by account and a \"needs review\" list. You only need to check the uncertain and high-value lines."]}
- ナレーション: After this lesson: Paste the expense list, and each line gets a suggested account and a reason, plus totals by account and a "needs review" list. You only need to check the uncertain and high-value lines.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["Account: The name used to group money in and out by type, for example \"Travel\" for transport or \"Office supplies\" for stationery. Your company's chart of accounts lists the ones you use.", "Meeting expenses vs client entertainment: Internal meetings and light refreshments usually go to meeting expenses; dinners and gifts for clients usually go to client entertainment. Your company's rules decide where the line is.", "Needs review: A line where the AI does not choose an account and passes it to a person instead, such as an expensive purchase or a line whose purpose is unclear."]}
- ナレーション: First, a few key terms. Account: The name used to group money in and out by type, for example "Travel" for transport or "Office supplies" for stationery. Your company's chart of accounts lists the ones you use. Meeting expenses vs client entertainment: Internal meetings and light refreshments usually go to meeting expenses; dinners and gifts for clients usually go to client entertainment. Your company's rules decide where the line is. Needs review: A line where the AI does not choose an account and passes it to a person instead, such as an expensive purchase or a line whose purpose is unclear.

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["If you have your company's chart of accounts, paste it too and have the AI choose only from it", "Have lines above a set amount, and lines whose purpose is unclear, marked \"needs review\"", "Recalculate the line count, the total and the sum of the account totals in a spreadsheet"]}
- ナレーション: Here are 3 key points. If you have your company's chart of accounts, paste it too and have the AI choose only from it Have lines above a set amount, and lines whose purpose is unclear, marked "needs review" Recalculate the line count, the total and the sum of the account totals in a spreadsheet

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "A spreadsheet app (to recalculate the totals)", "Can be completed on a free plan (for more than 100 lines, a paid plan that accepts file uploads is easier)."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini, A spreadsheet app (to recalculate the totals). Can be completed on a free plan (for more than 100 lines, a paid plan that accepts file uploads is easier).

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Open the sample expense list", "2. Open ACC-004 in the web app and fill in the 3 fields", "3. Click \"Build prompt\" -> \"Copy\" -> paste into the AI and send"]}
- ナレーション: Now, step by step. Step 1. Open the sample expense list. Open expenses_2026-10.csv from "Sample files" in the web app. It has 20 lines totalling 3,287.46 (fictional data). Step 2. Open ACC-004 in the web app and fill in the 3 fields. Leave the accounts field empty (or paste your company's list), enter "1000" as the needs-review amount, and paste the whole file into the expense list field. At work, hide personal names and card numbers first. Step 3. Click "Build prompt" -> "Copy" -> paste into the AI and send. Follow the common steps.

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Check the line count, the total and the account totals", "5. Decide the needs-review and borderline lines yourself"]}
- ナレーション: Step 4. Check the line count, the total and the account totals. Use the SUM function in your spreadsheet to check that the count and total match the original file and that the account totals add up to the overall total. Step 5. Decide the needs-review and borderline lines yourself. Ask your manager or accountant about needs-review lines. Compare meeting expenses and client entertainment with your company's rules, and write the chosen accounts into the list.

## Scene 9 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "You are a bookkeeper at a small business. Suggest an expense account for each line of the list below.\n\n# Accounts to use\n[PASTE HERE]\n(If blank, use accounts commonly used by small businesses.)\n\n# Output format\n1. A table I can paste into Excel: Date | Description | Amount | Suggested account | Reason (max 8 words)\n2. Totals by account, plus the overall line count and total amount\n3. A 'needs review' list\n\n# Rules\n- Mark anything at or above [PASTE HERE], or anything you cannot judge from the description, as \"Needs review\" and say what should be checked.\n- Do not change any amounts.\n- Do not make final tax decisions. Tax rules differ by country; this is a draft for a person to check.\n\n# Expense list\n[PASTE HERE]", "ai_table": [["Date", "Description", "Amount", "Suggested account", "Reason"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 10 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ 20 lines, total 3,287.46 match the file", "□ Account totals also add up to 3,287.46", "□ Needs review: laptop 1,650.00", "□ Check meeting 78.00 vs entertainment 274.40 with your rules", "□ No amounts were changed"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. 20 lines, total 3,287.46 match the file Account totals also add up to 3,287.46 Needs review: laptop 1,650.00 Check meeting 78.00 vs entertainment 274.40 with your rules No amounts were changed

## Scene 11 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["The AI put the expensive laptop under \"Office supplies\" → Send: \"For lines of 1,000 or more, do not choose an account. Mark them 'needs review' and say what needs checking.\" Ask your accountant whether to capitalize it.", "The account totals do not add up to the overall total → Send: \"Recalculate the account totals and check that they add up to the overall total. Show any lines that do not match.\" Check with SUM yourself too."]}
- ナレーション: Common mistakes, and how to fix them. The AI put the expensive laptop under "Office supplies". In that case: Send: "For lines of 1,000 or more, do not choose an account. Mark them 'needs review' and say what needs checking." Ask your accountant whether to capitalize it. The account totals do not add up to the overall total. In that case: Send: "Recalculate the account totals and check that they add up to the overall total. Show any lines that do not match." Check with SUM yourself too.

## Scene 12 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 13 (cta)
- 画面: {"headline": "Today's result", "sub": "Expense list with suggested accounts and a needs-review list (a person decides the final accounts)", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
