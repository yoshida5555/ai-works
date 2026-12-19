# Day 10｜Bank reconciliation (a list of differences and a draft reconciliation statement)

## Scene 1 (title)
- 画面: {"headline": "Bank reconciliation (a list of differences and a draft reconciliation statement)", "sub": "Day 10", "note": "Draft bank reconciliation statement (a person decides on corrections)"}
- ナレーション: Day 10. Bank reconciliation (a list of differences and a draft reconciliation statement). The goal of this lesson is to finish: Draft bank reconciliation statement (a person decides on corrections). It takes about 12 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["At month end, the bank balance and the book balance do not agree, and finding the cause line by line takes a long time. When several causes overlap, you do not know where to start.", "You print the bank statement and the cash book, tick them off line by line, note why they differ and add things up on a calculator, again and again until they agree."]}
- ナレーション: Does this sound familiar? At month end, the bank balance and the book balance do not agree, and finding the cause line by line takes a long time. When several causes overlap, you do not know where to start. Before: You print the bank statement and the cash book, tick them off line by line, note why they differ and add things up on a calculator, again and again until they agree.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["Paste the bank statement and cash book CSVs, and you get a list of differences (book needs correcting / timing) and a draft bank reconciliation with formulas. You only need to check the causes against documents and decide on corrections."]}
- ナレーション: After this lesson: Paste the bank statement and cash book CSVs, and you get a list of differences (book needs correcting / timing) and a draft bank reconciliation with formulas. You only need to check the causes against documents and decide on corrections.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["Bank reconciliation statement: A table that adds and subtracts each cause of difference so the bank balance and the book balance end up at the same amount. It explains why they did not agree.", "Timing difference: An item already in the books that the bank processes next month, for example. Neither side is wrong, it clears by itself, so the books need no correction.", "Transposition error: Copying digits in the wrong order, e.g. recording 4,180.00 as 4,810.00. When digits are swapped, the difference divides evenly by 9."]}
- ナレーション: First, a few key terms. Bank reconciliation statement: A table that adds and subtracts each cause of difference so the bank balance and the book balance end up at the same amount. It explains why they did not agree. Timing difference: An item already in the books that the bank processes next month, for example. Neither side is wrong, it clears by itself, so the books need no correction. Transposition error: Copying digits in the wrong order, e.g. recording 4,180.00 as 4,810.00. When digits are swapped, the difference divides evenly by 9.

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["Paste the bank statement and the cash book exactly as they are", "Have the AI split differences into \"book needs correcting\" and \"timing difference (no correction)\"", "Have it show with formulas whether the adjusted balances agree, and recalculate them yourself"]}
- ナレーション: Here are 3 key points. Paste the bank statement and the cash book exactly as they are Have the AI split differences into "book needs correcting" and "timing difference (no correction)" Have it show with formulas whether the adjusted balances agree, and recalculate them yourself

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "A spreadsheet app or text editor (to open the CSV files)", "Can be completed on a free plan (when pasting text)."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini, A spreadsheet app or text editor (to open the CSV files). Can be completed on a free plan (when pasting text).

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Open the sample bank statement and cash book", "2. Open ACC-005 in the web app and fill in the 3 fields", "3. Click \"Build prompt\" -> \"Copy\" -> paste into the AI and send"]}
- ナレーション: Now, step by step. Step 1. Open the sample bank statement and cash book. Open bank_statement_2026-10.csv (bank statement) and cash_ledger_2026-10.csv (cash book) from "Sample files" in the web app. The last rows show 24,443.52 for the bank and 22,880.00 for the books (fictional data). Step 2. Open ACC-005 in the web app and fill in the 3 fields. Enter "October 2026" for the period, and paste the whole of each file into the bank statement and cash book fields. At work, hide account numbers and real names first. Step 3. Click "Build prompt" -> "Copy" -> paste into the AI and send. Follow the common steps.

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Check the balances, the difference and the adjusted balances", "5. Check the correction items against documents and save your notes"]}
- ナレーション: Step 4. Check the balances, the difference and the adjusted balances. Check that the closing balances match the last row of each file and that the difference is bank minus books. Work through the formulas on your own calculator and check both sides reach the same amount. Step 5. Check the correction items against documents and save your notes. For items marked "Correct books", check the cause with remittance advice or invoices. Post corrections only after your manager checks them. Note timing items to confirm on next month's statement.

## Scene 9 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "You are doing the bank reconciliation for [PASTE HERE]. Compare the bank statement with the cash book.\n\n# Steps\n1. Show the closing bank balance, the closing book balance and the difference\n2. Match line by line on amount and date, and list every item that does not match\n3. Split the differences into \"book needs correcting\" and \"timing difference (no correction)\"\n4. Prepare a bank reconciliation and show with formulas that the adjusted balances agree\n\n# Output format\n- Difference table: No | Date | Item | Bank | Book | Difference | Type | Suggested action\n- Bank reconciliation (with formulas)\n\n# Rules\n- Do not invent transactions. If you cannot find the cause of a difference, write \"cause unknown\".\n- If the adjusted balances do not agree, say so clearly.\n\n# Bank statement\n[PASTE HERE]\n\n# Cash book\n[PASTE HERE]", "ai_table": [["No", "Date", "Item", "Bank", "Book", "Difference", "Type", "Suggested action"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 10 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ Bank 24,443.52 - books 22,880.00 = 1,563.52", "□ Corrections: -6.60 +1,320.00 +0.12 -630.00", "□ Timing: Shirakaba Supply payment 880.00", "□ Both adjusted balances agree at 23,563.52", "□ No \"cause unknown\" items remain"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. Bank 24,443.52 - books 22,880.00 = 1,563.52 Corrections: -6.60 +1,320.00 +0.12 -630.00 Timing: Shirakaba Supply payment 880.00 Both adjusted balances agree at 23,563.52 No "cause unknown" items remain

## Scene 11 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["The AI listed a transaction that is not in either file (e.g. \"probably a bank charge\") → Send: \"Do not invent transactions that are not in the bank statement or the cash book. Write 'cause unknown' if you cannot find the cause.\" If anything stays unknown, check the bank records yourself.", "It says the balances agree when they do not → Recalculate the formulas yourself. If they do not agree, send: \"Recalculate the adjusted balances. If they do not agree, say so clearly.\""]}
- ナレーション: Common mistakes, and how to fix them. The AI listed a transaction that is not in either file (e.g. "probably a bank charge"). In that case: Send: "Do not invent transactions that are not in the bank statement or the cash book. Write 'cause unknown' if you cannot find the cause." If anything stays unknown, check the bank records yourself. It says the balances agree when they do not. In that case: Recalculate the formulas yourself. If they do not agree, send: "Recalculate the adjusted balances. If they do not agree, say so clearly."

## Scene 12 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 13 (cta)
- 画面: {"headline": "Today's result", "sub": "Draft bank reconciliation statement (a person decides on corrections)", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
