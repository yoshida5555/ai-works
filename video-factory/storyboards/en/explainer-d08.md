# Day 8｜Extracting information from invoices (build a field table for data entry)

## Scene 1 (title)
- 画面: {"headline": "Extracting information from invoices (build a field table for data entry)", "sub": "Day 8", "note": "Invoice field table (ready to paste)"}
- ナレーション: Day 8. Extracting information from invoices (build a field table for data entry). The goal of this lesson is to finish: Invoice field table (ready to paste). It takes about 10 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["You type the invoice number, amounts, due date and bank details into your accounting software or payment list by hand while looking at each invoice. It takes time and typing errors slip in.", "You open invoices one by one, find each field and type it in. A wrong digit or a misread due date goes unnoticed until just before payment."]}
- ナレーション: Does this sound familiar? You type the invoice number, amounts, due date and bank details into your accounting software or payment list by hand while looking at each invoice. It takes time and typing errors slip in. Before: You open invoices one by one, find each field and type it in. A wrong digit or a misread due date goes unnoticed until just before payment.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["Paste the invoice text and you get a table of the 10 fields you need, plus a \"subtotal + tax = total\" calculation check. You only need to compare the table with the original."]}
- ナレーション: After this lesson: Paste the invoice text and you get a table of the 10 fields you need, plus a "subtotal + tax = total" calculation check. You only need to compare the table with the original.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["Data entry: Copying what a document says into another ledger or table. It is easy to make typing errors.", "Tax ID: The supplier's tax registration number printed on the invoice. Formats and rules differ by country; where your tax authority has a public registry, check the number there (the sample number is fictional).", "Calculation check: Adding up the invoice's own numbers, such as subtotal + tax = total, to see whether they agree. It catches both AI copying errors and mistakes on the invoice itself."]}
- ナレーション: First, a few key terms. Data entry: Copying what a document says into another ledger or table. It is easy to make typing errors. Tax ID: The supplier's tax registration number printed on the invoice. Formats and rules differ by country; where your tax authority has a public registry, check the number there (the sample number is fictional). Calculation check: Adding up the invoice's own numbers, such as subtotal + tax = total, to see whether they agree. It catches both AI copying errors and mistakes on the invoice itself.

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["Tell the AI to write \"not shown\" for any field that is not on the invoice, so it does not guess", "Have it copy numbers exactly as written and always add the subtotal + tax = total check", "A person confirms the amounts, due date and bank details against the original, not the AI's table"]}
- ナレーション: Here are 3 key points. Tell the AI to write "not shown" for any field that is not on the invoice, so it does not guess Have it copy numbers exactly as written and always add the subtotal + tax = total check A person confirms the amounts, due date and bank details against the original, not the AI's table

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "Excel or Google Sheets (for your payment list)", "Can be completed on a free plan (when pasting text). If you attach a PDF or photo, check each service's free-plan limits shown on screen."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini, Excel or Google Sheets (for your payment list). Can be completed on a free plan (when pasting text). If you attach a PDF or photo, check each service's free-plan limits shown on screen.

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Open the sample invoice", "2. Open ACC-006 in the web app and paste the invoice text", "3. Click \"Build prompt\" -> \"Copy\" -> paste into the AI and send"]}
- ナレーション: Now, step by step. Step 1. Open the sample invoice. Open invoice_kawasemi_2026-10.txt from "Sample files" in the web app. It has 2 line items and the invoice number is KS-2026-1031 (fictional company and numbers). Step 2. Open ACC-006 in the web app and paste the invoice text. Copy the whole file and paste it into the "Invoice text" field. For real PDFs, copying the text (if you can select it) is the most reliable way. Step 3. Click "Build prompt" -> "Copy" -> paste into the AI and send. Follow the common steps.

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Compare the table with the original", "5. Paste the table into your payment list and save"]}
- ナレーション: Step 4. Compare the table with the original. Check that all 10 fields are there, that the amounts, due date and bank details match the original, and that the final calculation check says "match". Step 5. Paste the table into your payment list and save. Paste the table into Excel or a spreadsheet. If the columns shift, send "Please give it again as tab-separated text".

## Scene 9 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "Extract the following fields from the invoice below and show them as a table.\n\nFields: Supplier | Invoice number | Invoice date | Due date | Tax ID | Subtotal (before tax) | Tax amount | Tax rate | Total | Bank details\n\n# Rules\n- If a field is not on the invoice, write \"not shown\".\n- Check that subtotal + tax = total, and finish with \"Calculation check: match / no match\".\n- Copy numbers exactly as written.\n\n# Invoice\n[PASTE HERE]", "ai_table": [["Field", "Value"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 10 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ The invoice number is KS-2026-1031 and the due date is November 30, 2026, matching the original (sample)", "□ You calculated subtotal 1,100.00 + tax 110.00 = total 1,210.00 yourself and got the same result as the AI's check", "□ The line amounts 800.00 + 300.00 (150.00 × 2) match the subtotal of 1,100.00", "□ No missing field was filled in by guessing (it is blank or says \"not shown\")", "□ You checked the bank name and account number against the original, not the AI's table"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. The invoice number is KS-2026-1031 and the due date is November 30, 2026, matching the original (sample) You calculated subtotal 1,100.00 + tax 110.00 = total 1,210.00 yourself and got the same result as the AI's check The line amounts 800.00 + 300.00 (150.00 × 2) match the subtotal of 1,100.00 No missing field was filled in by guessing (it is blank or says "not shown") You checked the bank name and account number against the original, not the AI's table

## Scene 11 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["The AI's table has a wrong number of digits (e.g. 1,210.00 became 121.00) → Don't use the AI's table; the original's numbers are correct. Send \"Copy numbers exactly as written on the invoice\" and ask for the table again.", "The AI filled in a field that isn't on the invoice (such as the tax ID) → Send \"Write 'not shown' for any field that is not on the invoice. Do not guess.\""]}
- ナレーション: Common mistakes, and how to fix them. The AI's table has a wrong number of digits (e.g. 1,210.00 became 121.00). In that case: Don't use the AI's table; the original's numbers are correct. Send "Copy numbers exactly as written on the invoice" and ask for the table again. The AI filled in a field that isn't on the invoice (such as the tax ID). In that case: Send "Write 'not shown' for any field that is not on the invoice. Do not guess."

## Scene 12 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 13 (cta)
- 画面: {"headline": "Today's result", "sub": "Invoice field table (ready to paste)", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
