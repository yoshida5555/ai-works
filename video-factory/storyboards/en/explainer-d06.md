# Day 6｜Organizing accounting data (clean up inconsistent bank descriptions)

## Scene 1 (title)
- 画面: {"headline": "Organizing accounting data (clean up inconsistent bank descriptions)", "sub": "Day 6", "note": "Cleaned transaction data"}
- ナレーション: Day 6. Organizing accounting data (clean up inconsistent bank descriptions). The goal of this lesson is to finish: Cleaned transaction data. It takes about 15 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["Bank statement descriptions are abbreviated or inconsistent, so you can't total them by customer or match them to invoices.", "You read the statement line by line, work out which customer \"TRANSFER AOZORA TRADING\" is, and retype the names by hand."]}
- ナレーション: Does this sound familiar? Bank statement descriptions are abbreviated or inconsistent, so you can't total them by customer or match them to invoices. Before: You read the statement line by line, work out which customer "TRANSFER AOZORA TRADING" is, and retype the names by hand.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["Paste the statement and your customer list, and you get a table with readable descriptions, official customer names and a confidence level. A balance check confirms that no amount was changed."]}
- ナレーション: After this lesson: Paste the statement and your customer list, and you get a table with readable descriptions, official customer names and a confidence level. A balance check confirms that no amount was changed.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["Inconsistent naming: The same counterparty written in different ways, such as \"AOZORA TRADING\" and \"Aozora Trading Co.\". It makes totals come out wrong.", "Bank description: The short text on each statement line that says who paid or what was paid. Banks often shorten or capitalize it.", "Confidence: How sure the AI is about the counterparty it chose. A person checks the medium and low rows."]}
- ナレーション: First, a few key terms. Inconsistent naming: The same counterparty written in different ways, such as "AOZORA TRADING" and "Aozora Trading Co.". It makes totals come out wrong. Bank description: The short text on each statement line that says who paid or what was paid. Banks often shorten or capitalize it. Confidence: How sure the AI is about the counterparty it chose. A person checks the medium and low rows.

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["The AI may change only the text. Tell it not to change any amount, and confirm with the balance check", "Have the AI pick counterparties from your own list. Don't let it invent new ones", "A person decides the medium and low confidence rows by checking the invoices"]}
- ナレーション: Here are 3 key points. The AI may change only the text. Tell it not to change any amount, and confirm with the balance check Have the AI pick counterparties from your own list. Don't let it invent new ones A person decides the medium and low confidence rows by checking the invoices

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "Excel or Google Sheets (for the check)", "Can be completed on a free plan (the sample has 9 rows; in real work, paste about 100 rows at a time)."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini, Excel or Google Sheets (for the check). Can be completed on a free plan (the sample has 9 rows; in real work, paste about 100 rows at a time).

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Open the sample bank statement", "2. Open ACC-013 in the web app and fill in the two fields", "3. Click \"Build prompt\" -> \"Copy\" -> paste into the AI and send"]}
- ナレーション: Now, step by step. Step 1. Open the sample bank statement. Open bank_statement_2026-10.csv from "Sample files" in the web app. Row 1 is the opening balance, followed by 8 transactions (fictional data). Step 2. Open ACC-013 in the web app and fill in the two fields. Enter the 5 official names, one per line, in the customer list, and paste the CSV contents into the statement field. In real work, remove account numbers and personal names first. Step 3. Click "Build prompt" -> "Copy" -> paste into the AI and send. Follow the common steps.

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Check the returned table and the balance check", "5. Decide the medium-confidence row and save"]}
- ナレーション: Step 4. Check the returned table and the balance check. Check that there are 8 rows, that the amounts match the original statement, and that the check says "match". Step 5. Decide the medium-confidence row and save. The deposit on October 28 has two candidates. Check it against the invoice amount, decide the counterparty, then paste the table into Excel and save it.

## Scene 9 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "Clean up the descriptions in the bank statement below and match each one to an official name from the list.\n\n# Output table\nDate | Original description | Cleaned description | Counterparty (official name from the list) | Deposit | Withdrawal | Confidence (high / medium / low)\n\n# Rules\n- Make descriptions easy to read: normal capitalization, no codes or truncation marks.\n- If the counterparty is not in the list, leave that column blank and write only what the description shows (rent, payroll, etc.).\n- If two or more names in the list look similar, set confidence to medium or lower and show both candidates.\n- Do not change any amount. Leave out the \"Opening balance\" row and use it for the check.\n- After the table, calculate \"Check: opening balance + total deposits - total withdrawals = balance on the last row\" and write match / no match.\n\n# Customer and supplier list\n[PASTE HERE]\n\n# Bank statement\n[PASTE HERE]", "ai_table": [["Date", "Original description", "Cleaned description", "Counterparty", "Deposit", "Withdrawal", "Confidence"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 10 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ The table has 8 rows (same as the statement, without the opening balance)", "□ Deposits total 11,000.12 and withdrawals 18,556.60, matching your own SUM (sample)", "□ 32,000.00 + deposits - withdrawals = 24,443.52, matching the last row's balance", "□ You decided the medium and low confidence rows yourself, using invoices", "□ No account numbers or personal names were pasted into the AI"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. The table has 8 rows (same as the statement, without the opening balance) Deposits total 11,000.12 and withdrawals 18,556.60, matching your own SUM (sample) 32,000.00 + deposits - withdrawals = 24,443.52, matching the last row's balance You decided the medium and low confidence rows yourself, using invoices No account numbers or personal names were pasted into the AI

## Scene 11 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["The AI's table has fewer rows than the statement → Send: \"The original statement has 8 rows. Please redo the table including the missing rows.\"", "The check says \"no match\" → Compare the amounts in the AI's table with the original statement row by row. If any differ, don't use the AI's table; the original amounts are correct."]}
- ナレーション: Common mistakes, and how to fix them. The AI's table has fewer rows than the statement. In that case: Send: "The original statement has 8 rows. Please redo the table including the missing rows." The check says "no match". In that case: Compare the amounts in the AI's table with the original statement row by row. If any differ, don't use the AI's table; the original amounts are correct.

## Scene 12 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 13 (cta)
- 画面: {"headline": "Today's result", "sub": "Cleaned transaction data", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
