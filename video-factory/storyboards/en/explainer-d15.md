# Day 15｜Financial statement analysis (month-over-month comments backed by numbers)

## Scene 1 (title)
- 画面: {"headline": "Financial statement analysis (month-over-month comments backed by numbers)", "sub": "Day 15", "note": "Three month-over-month comments (math checked, with \"needs checking\" and who to ask wherever the cause is unknown)"}
- ナレーション: Day 15. Financial statement analysis (month-over-month comments backed by numbers). The goal of this lesson is to finish: Three month-over-month comments (math checked, with "needs checking" and who to ask wherever the cause is unknown). It takes about 12 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["Every month it takes time to explain what changed in the P&L and by how much. You are also unsure how to write about causes.", "You calculate the changes in a spreadsheet and write each comment from scratch. Where the reason is unclear, you fill the gap with something that sounds likely."]}
- ナレーション: Does this sound familiar? Every month it takes time to explain what changed in the P&L and by how much. You are also unsure how to write about causes. Before: You calculate the changes in a spreadsheet and write each comment from scratch. Where the reason is unclear, you fill the gap with something that sounds likely.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["Paste two months of P&L and get a table of changes and draft comments. You only check the math and ask the right people about causes."]}
- ナレーション: After this lesson: Paste two months of P&L and get a table of changes and draft comments. You only check the math and ask the right people about causes.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["Change %: How much a number moved from last month. Divide the change by last month's amount.", "Point: The unit for a gap between two percentages. From 40% to 37% is \"down 3 points\".", "SG&A: The costs of selling and running the company, such as payroll, rent and advertising."]}
- ナレーション: First, a few key terms. Change %: How much a number moved from last month. Divide the change by last month's amount. Point: The unit for a gap between two percentages. From 40% to 37% is "down 3 points". SG&A: The costs of selling and running the company, such as payroll, rent and advertising.

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["Always divide by last month's amount to get the change %", "Check the change in operating profit by adding up its parts", "The data shows what changed. To learn why, ask a person"]}
- ナレーション: Here are 3 key points. Always divide by last month's amount to get the change % Check the change in operating profit by adding up its parts The data shows what changed. To learn why, ask a person

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "A calculator (to check changes in amount and %)", "Can be completed on a free plan."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini, A calculator (to check changes in amount and %). Can be completed on a free plan.

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Paste two months of P&L into ACC-007 and send", "2. Recalculate the change %", "3. Check the fall in operating profit by its parts"]}
- ナレーション: Now, step by step. Step 1. Paste two months of P&L into ACC-007 and send. Enter "September and October 2026" in "Months to compare". Paste the header and the September and October rows of monthly_pl_2026.csv into "P&L data". Choose "Manager" as the reader, enter "none" for the background, and send it to the AI. Step 2. Recalculate the change %. For advertising, 3,900.00 / 2,200.00 is an increase of 177.27%. Check that the AI divided by the September amount. Step 3. Check the fall in operating profit by its parts. Gross profit fell 605.00, advertising rose 3,900.00 and other SG&A rose 100.00. Together that is 4,605.00, so it matches.

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Look at how causes are written", "5. Add one line of background and send again"]}
- ナレーション: Step 4. Look at how causes are written. The background was "none", so "needs checking" is the right answer for causes. If a sentence states a cause as fact, it is the AI's guess, so correct it. Step 5. Add one line of background and send again. meeting_notes_2026-11-04.txt says Sales will be asked about advertising. Enter "Checking with Sales why advertising rose" as the background and finish the comments.

## Scene 9 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "You are an accountant at a small company. Compare the P&L for [PASTE HERE] and write comments for the [PASTE HERE].\n\n# Steps\n1. Table of change in amount and % for each line (show the formula)\n2. Calculate the change in gross margin and operating profit\n3. Write 3 comments, biggest impact first\n\n# Rules\n- Only use causes stated in the background. For anything else, write \"needs checking\" and suggest who to ask.\n- Numbers must be exact. Percentages to 2 decimal places.\n- End with a bullet list of \"points to check\".\n\n# Background\n[PASTE HERE]\n\n# Data\n[PASTE HERE]", "ai_table": [["Line", "Sep", "Oct", "Change", "Change %"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 10 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ Operating profit fell 4,605.00 (5,100.00 to 495.00)", "□ The parts add up to 4,605.00", "□ Advertising change is 177.27% (divided by September)", "□ Gross margin went from 40.00% to 37.00%", "□ Unknown causes say \"needs checking\" and who to ask"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. Operating profit fell 4,605.00 (5,100.00 to 495.00) The parts add up to 4,605.00 Advertising change is 177.27% (divided by September) Gross margin went from 40.00% to 37.00% Unknown causes say "needs checking" and who to ask

## Scene 11 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["The change in advertising is shown as 63.93% → It was divided by the October amount. Send: \"Recalculate each change % by dividing the change by last month's amount.\"", "A cause you never gave appears, such as \"because we stepped up advertising\" → Send: \"Change any cause that is not in the background to 'needs checking' and suggest who to ask.\""]}
- ナレーション: Common mistakes, and how to fix them. The change in advertising is shown as 63.93%. In that case: It was divided by the October amount. Send: "Recalculate each change % by dividing the change by last month's amount." A cause you never gave appears, such as "because we stepped up advertising". In that case: Send: "Change any cause that is not in the background to 'needs checking' and suggest who to ask."

## Scene 12 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 13 (cta)
- 画面: {"headline": "Today's result", "sub": "Three month-over-month comments (math checked, with \"needs checking\" and who to ask wherever the cause is unknown)", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
