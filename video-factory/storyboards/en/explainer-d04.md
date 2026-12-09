# Day 4｜Reading long documents and contracts (building a key terms table)

## Scene 1 (title)
- 画面: {"headline": "Reading long documents and contracts (building a key terms table)", "sub": "Day 4", "note": "A key terms table with source references"}
- ナレーション: Day 4. Reading long documents and contracts (building a key terms table). The goal of this lesson is to finish: A key terms table with source references. It takes about 15 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["Finding payment dates, auto-renewal and termination terms in contracts and long documents takes time, and deadlines sometimes get missed.", "You read each contract from the start and copy the terms you need into notes. Sometimes you notice the deadline to stop a renewal too late."]}
- ナレーション: Does this sound familiar? Finding payment dates, auto-renewal and termination terms in contracts and long documents takes time, and deadlines sometimes get missed. Before: You read each contract from the start and copy the terms you need into notes. Sometimes you notice the deadline to stop a renewal too late.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["Paste a contract and get a table of the money and deadline terms, each with its article number and an exact quote, which you can check against the original in 5 minutes. Deadlines are in your calendar."]}
- ナレーション: After this lesson: Paste a contract and get a table of the money and deadline terms, each with its article number and an exact quote, which you can check against the original in 5 minutes. Deadlines are in your calendar.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["Article / clause: A numbered section of a contract, such as \"Article 5\". Used to point to where a term comes from.", "Auto-renewal: The contract continues on the same terms unless someone says \"we want to stop\" by a deadline.", "Late-payment interest: Extra money owed when a payment is late, based on how many days late it is.", "Quote: Copying the original text word for word. It lets you check whether the AI's summary is right."]}
- ナレーション: First, a few key terms. Article / clause: A numbered section of a contract, such as "Article 5". Used to point to where a term comes from. Auto-renewal: The contract continues on the same terms unless someone says "we want to stop" by a deadline. Late-payment interest: Extra money owed when a payment is late, based on how many days late it is. Quote: Copying the original text word for word. It lets you check whether the AI's summary is right.

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["Let the AI find and arrange terms; a person checks accuracy and makes any legal judgment", "Always ask for article numbers and exact quotes, so checking takes minutes", "Ask the AI to mark dates and amounts it calculated as \"(calculated)\", then recalculate them yourself"]}
- ナレーション: Here are 3 key points. Let the AI find and arrange terms; a person checks accuracy and makes any legal judgment Always ask for article numbers and exact quotes, so checking takes minutes Ask the AI to mark dates and amounts it calculated as "(calculated)", then recalculate them yourself

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "Can be completed on a free plan (the sample contract is about 400 words)."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini. Can be completed on a free plan (the sample contract is about 400 words).

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Open the sample contract", "2. Open ACC-011 in the web app and fill in the form", "3. \"Build prompt\" -> \"Copy\" -> paste into the AI and send"]}
- ナレーション: Now, step by step. Step 1. Open the sample contract. Open service_agreement_shirasagi.txt from "Sample files" in the web app and copy all of it (it is a fictional service agreement). Step 2. Open ACC-011 in the web app and fill in the form. Your side: "Client (the party buying the service)". Especially want to know: "Deadline to stop auto-renewal". Paste the contract into the text box. Step 3. "Build prompt" -> "Copy" -> paste into the AI and send. Same as the common steps.

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Check each row against the contract", "5. Put deadlines in your calendar and save the table"]}
- ナレーション: Step 4. Check each row against the contract. Search the contract (Ctrl+F) for each quote and confirm the amounts, dates and rates match. Recalculate the "(calculated)" rows yourself. Step 5. Put deadlines in your calendar and save the table. Set a reminder two weeks before the deadline to stop renewal (December 31, 2026 in the sample) and save the table next to the contract.

## Scene 9 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "You are an assistant helping an accountant. Read the contract below and list, as a table, the terms that accounting needs to track. We are the \"[PASTE HERE]\" in the contract.\n\n# Table columns\nItem | Term (short) | Article | Exact quote from the contract\n\n# Items to always check\nFees | Extra fees | Payment terms (invoice date, due date, who pays transfer fees) | Term | Auto-renewal and conditions | Deadline to give notice to stop renewal | Termination | Late-payment interest | Liability cap | Confidentiality period | Subcontracting\n\n# Especially want to know\n[PASTE HERE]\n\n# Rules\n- If an item is not in the contract, write \"not stated\". Do not guess.\n- If you calculated a date or amount yourself, mark it \"(calculated)\" and show the formula.\n- Quote the contract word for word.\n- After the table, list \"Items not stated\" and \"Points to check with legal or an expert\". Do not judge legal validity.\n\n# Contract\n[PASTE HERE]", "ai_table": [["Item", "Term", "Article", "Quote"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 10 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ Every row has an article number and an exact quote", "□ Amounts (2,200.00 per month, 80.00 per extra hour) and the rate (14.6% per year) match the contract", "□ You recalculated the \"(calculated)\" rows (renewal deadline, liability cap)", "□ You searched the contract for each \"not stated\" item and confirmed it is really missing", "□ You did not rely on the AI's view of whether the contract is valid or favorable"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. Every row has an article number and an exact quote Amounts (2,200.00 per month, 80.00 per extra hour) and the rate (14.6% per year) match the contract You recalculated the "(calculated)" rows (renewal deadline, liability cap) You searched the contract for each "not stated" item and confirmed it is really missing You did not rely on the AI's view of whether the contract is valid or favorable

## Scene 11 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["The AI wrote a plausible term that isn't in the contract (e.g. termination by the Provider) → Send: \"Delete any row without a quote from the contract and move it to 'not stated'.\"", "A quote is slightly different from the original (paraphrased) → Send: \"Quote word for word. Don't use any words that aren't in the original.\""]}
- ナレーション: Common mistakes, and how to fix them. The AI wrote a plausible term that isn't in the contract (e.g. termination by the Provider). In that case: Send: "Delete any row without a quote from the contract and move it to 'not stated'." A quote is slightly different from the original (paraphrased). In that case: Send: "Quote word for word. Don't use any words that aren't in the original."

## Scene 12 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 13 (cta)
- 画面: {"headline": "Today's result", "sub": "A key terms table with source references", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
