# Day 9｜Drafting journal entries (a draft and a list of points to check from an invoice)

## Scene 1 (title)
- 画面: {"headline": "Drafting journal entries (a draft and a list of points to check from an invoice)", "sub": "Day 9", "note": "Draft journal entry and a memo of points to check (a person makes the final decision)"}
- ナレーション: Day 9. Drafting journal entries (a draft and a list of points to check from an invoice). The goal of this lesson is to finish: Draft journal entry and a memo of points to check (a person makes the final decision). It takes about 12 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["When you receive an invoice, you get stuck choosing the account or the posting date. Posting while unsure leads to corrections and extra checking later.", "You look at the invoice, think about the account, search for past examples and sort out your questions in your head before asking your manager. Just working out what to ask takes time."]}
- ナレーション: Does this sound familiar? When you receive an invoice, you get stuck choosing the account or the posting date. Posting while unsure leads to corrections and extra checking later. Before: You look at the invoice, think about the account, search for past examples and sort out your questions in your head before asking your manager. Just working out what to ask takes time.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["Enter the invoice text and how your company records sales tax, and you get a draft entry table, a debit/credit check and a memo of who to ask about what. You only need to settle the points and finalize the entry."]}
- ナレーション: After this lesson: Enter the invoice text and how your company records sales tax, and you get a draft entry table, a debit/credit check and a memo of who to ask about what. You only need to settle the points and finalize the entry.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["Journal entry: A record of a transaction split into debits (left) and credits (right), each with an account and an amount. The two sides always add up to the same total.", "Input tax: Sales tax or VAT you paid on purchases, recorded separately from the expense when your company can reclaim it. Whether and how you do this depends on your country and company.", "Accounts payable: An account for amounts you owe but have not paid yet. It goes down when you pay."]}
- ナレーション: First, a few key terms. Journal entry: A record of a transaction split into debits (left) and credits (right), each with an account and an amount. The two sides always add up to the same total. Input tax: Sales tax or VAT you paid on purchases, recorded separately from the expense when your company can reclaim it. Whether and how you do this depends on your country and company. Accounts payable: An account for amounts you owe but have not paid yet. It goes down when you pay.

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["Tell the AI up front that it is making a draft and that a person (your manager or accountant) decides", "Always have it check that total debits = total credits = the invoice total, and add them up yourself too", "When the account is unclear, have it mark \"to confirm\" and say who to ask about what"]}
- ナレーション: Here are 3 key points. Tell the AI up front that it is making a draft and that a person (your manager or accountant) decides Always have it check that total debits = total credits = the invoice total, and add them up yourself too When the account is unclear, have it mark "to confirm" and say who to ask about what

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "Your company's chart of accounts (if you have one)", "Can be completed on a free plan (when pasting text)."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini, Your company's chart of accounts (if you have one). Can be completed on a free plan (when pasting text).

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Open the same sample invoice as Day 8", "2. Open ACC-014 in the web app and fill in the 3 fields", "3. Click \"Build prompt\" -> \"Copy\" -> paste into the AI and send"]}
- ナレーション: Now, step by step. Step 1. Open the same sample invoice as Day 8. Open invoice_kawasemi_2026-10.txt from "Sample files" in the web app. Invoice number KS-2026-1031, 2 line items (fictional company and numbers). Step 2. Open ACC-014 in the web app and fill in the 3 fields. Enter "Sales tax recorded separately (input tax)" for the tax method, "Outsourcing, Advertising, Accounts payable, Input tax" for common accounts, and paste the whole file as the invoice text. At work, use your own method and accounts. Step 3. Click "Build prompt" -> "Copy" -> paste into the AI and send. Follow the common steps.

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Check the amounts and the totals", "5. Sort the points by who will settle them and save"]}
- ナレーション: Step 4. Check the amounts and the totals. Check that each amount matches the invoice and that total debits, total credits and the invoice total all match. Add them up yourself. Step 5. Sort the points by who will settle them and save. Split the "to confirm" points into company rules, your manager and your accountant. Do not enter anything into your accounting software until they are settled.

## Scene 9 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "You are an assistant helping an accountant. As the company that received the invoice below, draft a journal entry. The final decision will be made by me, my manager and our accountant.\n\n# Assumptions\n- Tax recording: [PASTE HERE]\n- Common accounts: [PASTE HERE]\n\n# Output\n1. Draft entry table: Date | Debit account | Debit | Credit account | Credit | Memo\n2. Check: do total debits, total credits and the invoice total match?\n3. Points to check: account choice, posting date, expense vs. asset, tax treatment, etc. For each, write why it is unclear and who to ask about what\n\n# Rules\n- Use only the amounts on the invoice.\n- If more than one account could apply, list the candidates and mark \"to confirm\".\n- If you mention a tax rule or standard, add \"check the current version\".\n\n# Invoice\n[PASTE HERE]", "ai_table": [["Date", "Debit account", "Debit", "Credit account", "Credit", "Memo"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 10 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ Debits 800.00 + 300.00 + 110.00 = 1,210.00", "□ Credit 1,210.00 = invoice total 1,210.00", "□ Only invoice amounts, nothing guessed", "□ Unclear accounts say \"to confirm\" and who to ask", "□ Not posted until the points are settled"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. Debits 800.00 + 300.00 + 110.00 = 1,210.00 Credit 1,210.00 = invoice total 1,210.00 Only invoice amounts, nothing guessed Unclear accounts say "to confirm" and who to ask Not posted until the points are settled

## Scene 11 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["The AI states one account as certain (e.g. \"design fees are always advertising\") → Send \"If more than one account could apply, list the candidates and mark 'to confirm'.\" Even when it sounds certain, your company rules and your manager come first.", "Total debits and total credits do not match → Check against the invoice whether the tax line is missing or an amount was copied wrongly, then send \"Redo it so total debits equal total credits. Use only the amounts on the invoice.\""]}
- ナレーション: Common mistakes, and how to fix them. The AI states one account as certain (e.g. "design fees are always advertising"). In that case: Send "If more than one account could apply, list the candidates and mark 'to confirm'." Even when it sounds certain, your company rules and your manager come first. Total debits and total credits do not match. In that case: Check against the invoice whether the tax line is missing or an amount was copied wrongly, then send "Redo it so total debits equal total credits. Use only the amounts on the invoice."

## Scene 12 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 13 (cta)
- 画面: {"headline": "Today's result", "sub": "Draft journal entry and a memo of points to check (a person makes the final decision)", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
