# Day 9｜Drafting journal entries (a draft and a list of points to check from an invoice)

- Version: 1.0.0（2026-12-15） / Time: 12min / Paid
- Expert review: Pending (must be checked by a qualified reviewer before release)

## 1. The problem this solves
When you receive an invoice, you get stuck choosing the account or the posting date. Posting while unsure leads to corrections and extra checking later.

## 2. Before / After
- **Before**: You look at the invoice, think about the account, search for past examples and sort out your questions in your head before asking your manager. Just working out what to ask takes time.
- **After**: Enter the invoice text and how your company records sales tax, and you get a draft entry table, a debit/credit check and a memo of who to ask about what. You only need to settle the points and finalize the entry.

## 3. What you'll make
Draft journal entry and a memo of points to check (a person makes the final decision)

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / Your company's chart of accounts (if you have one)

## 5. Plan needed
Can be completed on a free plan (when pasting text).

## Key terms
- **Journal entry**: A record of a transaction split into debits (left) and credits (right), each with an account and an amount. The two sides always add up to the same total.
- **Input tax**: Sales tax or VAT you paid on purchases, recorded separately from the expense when your company can reclaim it. Whether and how you do this depends on your country and company.
- **Accounts payable**: An account for amounts you owe but have not paid yet. It goes down when you pay.

## Key points
- Tell the AI up front that it is making a draft and that a person (your manager or accountant) decides
- Always have it check that total debits = total credits = the invoice total, and add them up yourself too
- When the account is unclear, have it mark "to confirm" and say who to ask about what

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Open the same sample invoice as Day 8** — Open invoice_kawasemi_2026-10.txt from "Sample files" in the web app. Invoice number KS-2026-1031, 2 line items (fictional company and numbers).
5. **Open ACC-014 in the web app and fill in the 3 fields** — Enter "Sales tax recorded separately (input tax)" for the tax method, "Outsourcing, Advertising, Accounts payable, Input tax" for common accounts, and paste the whole file as the invoice text. At work, use your own method and accounts.
6. **Click "Build prompt" -> "Copy" -> paste into the AI and send** — Follow the common steps.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
7. **Check the amounts and the totals** — Check that each amount matches the invoice and that total debits, total credits and the invoice total all match. Add them up yourself.
8. **Sort the points by who will settle them and save** — Split the "to confirm" points into company rules, your manager and your accountant. Do not enter anything into your accounting software until they are settled.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-014）
```text
You are an assistant helping an accountant. As the company that received the invoice below, draft a journal entry. The final decision will be made by me, my manager and our accountant.

# Assumptions
- Tax recording: [PASTE HERE]
- Common accounts: [PASTE HERE]

# Output
1. Draft entry table: Date | Debit account | Debit | Credit account | Credit | Memo
2. Check: do total debits, total credits and the invoice total match?
3. Points to check: account choice, posting date, expense vs. asset, tax treatment, etc. For each, write why it is unclear and who to ask about what

# Rules
- Use only the amounts on the invoice.
- If more than one account could apply, list the candidates and mark "to confirm".
- If you mention a tax rule or standard, add "check the current version".

# Invoice
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/invoice_kawasemi_2026-10.txt`

## 9. Example output
1. Draft entry
| Date | Debit account | Debit | Credit account | Credit | Memo |
|---|---|---|---|---|---|
| 2026-10-31 | Outsourcing (to confirm) | 800.00 | Accounts payable | 1,210.00 | Kawasemi Design, product packaging design |
| 2026-10-31 | Advertising | 300.00 |  |  | Kawasemi Design, promotional flyers x2 |
| 2026-10-31 | Input tax | 110.00 |  |  | 10% |

2. Check
Total debits 800.00 + 300.00 + 110.00 = 1,210.00 / total credits 1,210.00 / invoice total 1,210.00 -> match

3. Points to check
- Packaging design: outsourcing or advertising, or capitalize as an asset? If your chart of accounts doesn't say, ask your manager
- Posting date: invoice date (10/31) or delivery date? Check the delivery note
- Input tax: can this tax be reclaimed in your country? If not, include it in the expense. Ask your accountant
- Due date 2026-11-30: add to the payment schedule

## 10. Output checklist
- [ ] Debits 800.00 + 300.00 + 110.00 = 1,210.00
- [ ] Credit 1,210.00 = invoice total 1,210.00
- [ ] Only invoice amounts, nothing guessed
- [ ] Unclear accounts say "to confirm" and who to ask
- [ ] Not posted until the points are settled

## 11. Common mistakes and fixes
- **The AI states one account as certain (e.g. "design fees are always advertising")** → Send "If more than one account could apply, list the candidates and mark 'to confirm'." Even when it sounds certain, your company rules and your manager come first.
- **Total debits and total credits do not match** → Check against the invoice whether the tax line is missing or an amount was copied wrongly, then send "Redo it so total debits equal total credits. Use only the amounts on the invoice."
- **The tax is included in the expense even though you record it separately** → Check that the tax method field says "Sales tax recorded separately (input tax)", then send "Put the tax on its own input tax line."
- **The AI quoted a tax rule or standard as fact** → Quoted rules may be outdated or wrong. Do not rely on them until you check the current version with your tax authority's website or your accountant.
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Also draft the entry for the payment
```text
Draft the entry for paying the invoice above from our bank account on the due date, in the same table format. Bank fees are unknown, so do not add a line for them; instead add the point "who pays the bank fee and which account: to confirm". My manager and I make the final decision.
```
### Compare with recording tax as part of the cost
```text
For the same invoice, put two draft entries side by side: one with tax recorded separately as input tax and one with tax included in the expense. Mark the lines that differ, and make "confirm which method our company uses" the first point to check. Use only the amounts on the invoice.
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d09.mp4`
- Short video: short-d09 (not yet produced)

## 14. Quick quiz
1. What should you do with the AI's draft entry?
   - (a) Enter it into the accounting software as is
   - (b) Settle the points, then a person finalizes it
   - (c) No need to check accounts the AI was sure about
2. Which 3 numbers must match when you check the draft?
   - (a) Total debits, total credits and the invoice total
   - (b) Subtotal, unit price and quantity
   - (c) Invoice number, invoice date and due date
3. You can't decide between outsourcing and advertising. What do you tell the AI?
   - (a) Pick one
   - (b) List the candidates and mark "to confirm"
   - (c) Choose the account with the larger amount

<details><summary>Answers</summary>

1. (b) The AI's entry is a draft. Settle the points with company rules, your manager or your accountant, then a person finalizes and posts it.
2. (a) If debits equal credits and both equal the invoice total, you will catch copying errors and missing lines.
3. (b) How accounts are chosen depends on your company's rules. Have the AI list candidates and who to ask, and a person decides.

</details>


*All company names and data are fictional.*
