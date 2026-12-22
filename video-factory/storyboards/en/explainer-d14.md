# Day 14｜Summarizing financial documents (one page with sources, and spotting numbers that don't match)

## Scene 1 (title)
- 画面: {"headline": "Summarizing financial documents (one page with sources, and spotting numbers that don't match)", "sub": "Day 14", "note": "One-page summary (numbers checked against the report, with 1 mismatch flagged)"}
- ナレーション: Day 14. Summarizing financial documents (one page with sources, and spotting numbers that don't match). The goal of this lesson is to finish: One-page summary (numbers checked against the report, with 1 mismatch flagged). It takes about 12 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["Financial reports are long, so finding the main points takes time. You also worry whether the numbers in a summary are right.", "You read the report from the start, underline it and copy out the main points. Mismatches between text and tables are easy to miss."]}
- ナレーション: Does this sound familiar? Financial reports are long, so finding the main points takes time. You also worry whether the numbers in a summary are right. Before: You read the report from the start, underline it and copy out the main points. Mismatches between text and tables are easy to miss.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["Paste the report and get a one-page summary showing where each number comes from, plus a list of mismatches. You only check it against the report and ask the author."]}
- ナレーション: After this lesson: Paste the report and get a one-page summary showing where each number comes from, plus a list of mismatches. You only check it against the report and ask the author.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["Same period last year: The same months one year earlier. A first half is compared with last year's first half.", "Gross margin: The share of revenue left after subtracting the cost of the goods sold.", "Progress rate: How much of the full-year plan has been reached so far, as a percentage."]}
- ナレーション: First, a few key terms. Same period last year: The same months one year earlier. A first half is compared with last year's first half. Gross margin: The share of revenue left after subtracting the cost of the goods sold. Progress rate: How much of the full-year plan has been reached so far, as a percentage.

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["Say who will read it and why, so the length and content fit", "Have the AI show where each number is, and compare it with the report", "Recalculate growth rates in the text from the numbers in the table"]}
- ナレーション: Here are 3 key points. Say who will read it and why, so the length and content fit Have the AI show where each number is, and compare it with the report Recalculate growth rates in the text from the numbers in the table

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "A calculator (to check growth rates)", "Can be completed on a free plan."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini, A calculator (to check growth rates). Can be completed on a free plan.

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Paste the report into ACC-021 and send", "2. Compare the key figures with the report", "3. Recalculate the growth rate"]}
- ナレーション: Now, step by step. Step 1. Paste the report into ACC-021 and send. Paste all of half_year_report_2026.txt into "Text of the financial report". For the reader, enter "My manager, 3 minutes before a meeting", then send it to the AI. Step 2. Compare the key figures with the report. Check that revenue of 501,500.00 and operating profit of 25,200.00 match the table in Section 2. Step 3. Recalculate the growth rate. For operating profit, 2,300.00 / 22,900.00 is about 10.04%. The text in Section 1 says "about 12%", so they don't match.

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Flag the mismatch and ask the author", "5. Look for anything that was added"]}
- ナレーション: Step 4. Flag the mismatch and ask the author. Neither you nor the AI can decide which is right. Mark it "to confirm" and ask the author of the report. Step 5. Look for anything that was added. The report does not say why advertising increased. If the summary gives a reason, it is the AI's guess, so delete it.

## Scene 9 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "Summarize the financial report below on one page.\n\n# Reader and purpose\n[PASTE HERE]\n\n# Output\n1. In short (3 lines at most)\n2. Key figures table: Item | This period | Comparison period | Change (rate) | Where in the report (section number)\n3. Good points and concerns (with section numbers)\n4. Mismatches: places where the text and the tables disagree (show the calculation)\n5. What the report does not say\n6. Questions for the author (up to 3)\n\n# Rules\n- Copy numbers exactly as in the report; do not round them. Mark any number you calculated yourself with \"(calc.)\".\n- Recalculate every growth rate stated in the text from the table. If they differ, show both and do not decide which is right.\n- Don't add reasons or forecasts that are not in the report. Write \"not stated\" for anything missing.\n- Don't judge whether the accounting is correct or whether to invest or lend.\n\n# Financial report\n[PASTE HERE]", "ai_table": [["Item", "This half", "Same half last year", "Change (rate)", "Where"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 10 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ Revenue 501,500.00 and operating profit 25,200.00 match the report", "□ Operating profit growth recalculated (10.04%)", "□ \"About 12%\" in the text is marked \"to confirm\"", "□ The effect of price increases is still \"being calculated\"", "□ No reasons or forecasts were added"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. Revenue 501,500.00 and operating profit 25,200.00 match the report Operating profit growth recalculated (10.04%) "About 12%" in the text is marked "to confirm" The effect of price increases is still "being calculated" No reasons or forecasts were added

## Scene 11 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["The summary just says \"operating profit rose about 12%\" and does not mention the mismatch → Send: \"Recalculate the growth rates in the text from the table in Section 2. Where they differ, show both numbers.\"", "Numbers were rounded, such as \"about 500,000\" → Send: \"Do not round numbers. Write them exactly as in the report.\""]}
- ナレーション: Common mistakes, and how to fix them. The summary just says "operating profit rose about 12%" and does not mention the mismatch. In that case: Send: "Recalculate the growth rates in the text from the table in Section 2. Where they differ, show both numbers." Numbers were rounded, such as "about 500,000". In that case: Send: "Do not round numbers. Write them exactly as in the report."

## Scene 12 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 13 (cta)
- 画面: {"headline": "Today's result", "sub": "One-page summary (numbers checked against the report, with 1 mismatch flagged)", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
