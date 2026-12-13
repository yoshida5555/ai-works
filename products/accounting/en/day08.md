# Day 8｜Extracting information from invoices (build a field table for data entry)

- Version: 1.0.0（2026-12-14） / Time: 10min / Paid
- Expert review: Not required (no accounting, tax or audit judgments)

## 1. The problem this solves
You type the invoice number, amounts, due date and bank details into your accounting software or payment list by hand while looking at each invoice. It takes time and typing errors slip in.

## 2. Before / After
- **Before**: You open invoices one by one, find each field and type it in. A wrong digit or a misread due date goes unnoticed until just before payment.
- **After**: Paste the invoice text and you get a table of the 10 fields you need, plus a "subtotal + tax = total" calculation check. You only need to compare the table with the original.

## 3. What you'll make
Invoice field table (ready to paste)

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / Excel or Google Sheets (for your payment list)

## 5. Plan needed
Can be completed on a free plan (when pasting text). If you attach a PDF or photo, check each service's free-plan limits shown on screen.

## Key terms
- **Data entry**: Copying what a document says into another ledger or table. It is easy to make typing errors.
- **Tax ID**: The supplier's tax registration number printed on the invoice. Formats and rules differ by country; where your tax authority has a public registry, check the number there (the sample number is fictional).
- **Calculation check**: Adding up the invoice's own numbers, such as subtotal + tax = total, to see whether they agree. It catches both AI copying errors and mistakes on the invoice itself.

## Key points
- Tell the AI to write "not shown" for any field that is not on the invoice, so it does not guess
- Have it copy numbers exactly as written and always add the subtotal + tax = total check
- A person confirms the amounts, due date and bank details against the original, not the AI's table

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Open the sample invoice** — Open invoice_kawasemi_2026-10.txt from "Sample files" in the web app. It has 2 line items and the invoice number is KS-2026-1031 (fictional company and numbers).
5. **Open ACC-006 in the web app and paste the invoice text** — Copy the whole file and paste it into the "Invoice text" field. For real PDFs, copying the text (if you can select it) is the most reliable way.
6. **Click "Build prompt" -> "Copy" -> paste into the AI and send** — Follow the common steps.
7. **Compare the table with the original** — Check that all 10 fields are there, that the amounts, due date and bank details match the original, and that the final calculation check says "match".
8. **Paste the table into your payment list and save** — Paste the table into Excel or a spreadsheet. If the columns shift, send "Please give it again as tab-separated text".
9. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
10. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
11. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
12. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-006）
```text
Extract the following fields from the invoice below and show them as a table.

Fields: Supplier | Invoice number | Invoice date | Due date | Tax ID | Subtotal (before tax) | Tax amount | Tax rate | Total | Bank details

# Rules
- If a field is not on the invoice, write "not shown".
- Check that subtotal + tax = total, and finish with "Calculation check: match / no match".
- Copy numbers exactly as written.

# Invoice
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/invoice_kawasemi_2026-10.txt`

## 9. Example output
| Field | Value |
|---|---|
| Supplier | Kawasemi Design Inc. (fictional company) |
| Invoice number | KS-2026-1031 |
| Invoice date | October 31, 2026 |
| Due date | November 30, 2026 |
| Tax ID | 00-0000000 (fictional) |
| Subtotal (before tax) | 1,100.00 |
| Tax amount | 110.00 |
| Tax rate | 10% |
| Total | 1,210.00 |
| Bank details | Sakura Bank (fictional), Account 0000000, Kawasemi Design Inc. |

Calculation check: 1,100.00 + 110.00 = 1,210.00 -> match

## 10. Output checklist
- [ ] The invoice number is KS-2026-1031 and the due date is November 30, 2026, matching the original (sample)
- [ ] You calculated subtotal 1,100.00 + tax 110.00 = total 1,210.00 yourself and got the same result as the AI's check
- [ ] The line amounts 800.00 + 300.00 (150.00 × 2) match the subtotal of 1,100.00
- [ ] No missing field was filled in by guessing (it is blank or says "not shown")
- [ ] You checked the bank name and account number against the original, not the AI's table

## 11. Common mistakes and fixes
- **The AI's table has a wrong number of digits (e.g. 1,210.00 became 121.00)** → Don't use the AI's table; the original's numbers are correct. Send "Copy numbers exactly as written on the invoice" and ask for the table again.
- **The AI filled in a field that isn't on the invoice (such as the tax ID)** → Send "Write 'not shown' for any field that is not on the invoice. Do not guess."
- **The calculation check says "no match"** → Check the original to see whether the AI copied wrongly or the invoice itself is wrong. If the invoice is wrong, contact the supplier before paying.
- **Pasting from a PDF gave garbled or partial text** → Try selecting and copying the text in the PDF. If that doesn't work, type the fields by hand or attach the image instead, and always compare the result with the original.
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Table the line items and check quantity × unit price
```text
Make a table of the line items on the invoice above with the columns Item | Qty | Unit price | Amount. For each row, check that qty × unit price = amount, and check that the line amounts add up to the subtotal. Finish with "Line check: match / no match". Copy numbers exactly as written on the invoice.
```
### Combine several invoices into one payment list
```text
Turn the invoices I paste next into a payment list with one row per invoice. Columns: Supplier | Invoice number | Due date | Total | Bank details. Sort by earliest due date and give the grand total of the Total column at the end. Write "not shown" for missing fields, and output tab-separated text I can paste into Excel.
```

## 13. Videos
- Explainer video: explainer-d08 (not yet produced)
- Short video: short-d08 (not yet produced)

## 14. Quick quiz
1. The invoice has no tax ID. What should you tell the AI?
   - (a) Fill in a plausible number
   - (b) Write "not shown"
   - (c) Use the number from last month's invoice
2. The AI's total differs from the original invoice. Which is correct?
   - (a) The AI's table
   - (b) The original invoice
   - (c) Whichever is larger
3. Subtotal + tax does not equal the total. What could be the cause?
   - (a) An AI copying error, or a mistake on the invoice itself
   - (b) Tax never adds up exactly
   - (c) Ignore it and pay the total

<details><summary>Answers</summary>

1. (b) If the AI guesses missing fields, wrong information ends up in your books. Mark it "not shown" and ask the supplier if you need it.
2. (b) The AI's table is a draft. The original's numbers are always correct; ask the AI to redo the table.
3. (a) A failed calculation check points to either a copying error or an invoice error. Check the original, and if the invoice is wrong, contact the supplier before paying.

</details>


*All company names and data are fictional.*
