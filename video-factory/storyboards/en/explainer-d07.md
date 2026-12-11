# Day 7｜Checking AI output and preventing hallucinations (verify numbers and causes against the source)

## Scene 1 (title)
- 画面: {"headline": "Checking AI output and preventing hallucinations (verify numbers and causes against the source)", "sub": "Day 7", "note": "Your own verification checklist"}
- ナレーション: Day 7. Checking AI output and preventing hallucinations (verify numbers and causes against the source). The goal of this lesson is to finish: Your own verification checklist. It takes about 15 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["The monthly commentary the AI wrote sounds plausible, but you can't tell whether its numbers and explanations are right.", "You either paste the AI's text straight into your report or rewrite all of it yourself."]}
- ナレーション: Does this sound familiar? The monthly commentary the AI wrote sounds plausible, but you can't tell whether its numbers and explanations are right. Before: You either paste the AI's text straight into your report or rewrite all of it yourself.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["Paste the source data and the AI's answer, and you get a table that gives a recalculation and a verdict (correct / wrong / cannot be confirmed) for each statement. You check the wrong items yourself and keep a personal verification checklist you can reuse."]}
- ナレーション: After this lesson: Paste the source data and the AI's answer, and you get a table that gives a recalculation and a verdict (correct / wrong / cannot be confirmed) for each statement. You check the wrong items yourself and keep a personal verification checklist you can reuse.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["Hallucination: When an AI writes something untrue in a convincing way. Wrong numbers and unsupported explanations of causes are typical.", "Source data: A table or document you know is correct. You check the AI's answer against it.", "Month-on-month change: How much this month rose or fell compared with last month: (this month - last month) / last month."]}
- ナレーション: First, a few key terms. Hallucination: When an AI writes something untrue in a convincing way. Wrong numbers and unsupported explanations of causes are typical. Source data: A table or document you know is correct. You check the AI's answer against it. Month-on-month change: How much this month rose or fell compared with last month: (this month - last month) / last month.

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["Recalculate numbers from the source data. Asking the AI \"Is this right?\" is not a check", "For any explanation of a cause, find the row in the source data that supports it", "Run the check in a new chat, and let a person make the final call using the source data"]}
- ナレーション: Here are 3 key points. Recalculate numbers from the source data. Asking the AI "Is this right?" is not a check For any explanation of a cause, find the row in the source data that supports it Run the check in a new chat, and let a person make the final call using the source data

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "Excel or Google Sheets (for recalculation)", "Can be completed on a free plan (run the check in a new chat)."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini, Excel or Google Sheets (for recalculation). Can be completed on a free plan (run the check in a new chat).

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Open the sample monthly P&L", "2. Open ACC-010 in the web app and fill in both fields", "3. Build the prompt, copy it and send it in a new chat"]}
- ナレーション: Now, step by step. Step 1. Open the sample monthly P&L. In the web app, open monthly_pl_2026.csv from Sample files and copy the header and the September and October rows (fictional data). Step 2. Open ACC-010 in the web app and fill in both fields. Put the three copied rows in Source data and the input example text as the AI answer to check. Step 3. Build the prompt, copy it and send it in a new chat. Open a new chat so the earlier conversation does not influence the check.

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Recalculate the rows marked wrong yourself", "5. Write and save your own verification checklist"]}
- ナレーション: Step 4. Recalculate the rows marked wrong yourself. Work out the growth rate and the fall in operating profit, and check in the source whether payroll went up. Step 5. Write and save your own verification checklist. Sum up what you checked today in five items or fewer and keep it where you see it before using AI text.

## Scene 9 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "You are a strict reviewer. Check every number and fact in the \"AI answer\" below against the \"Source data\" only.\n\n# Output format\nTable: No | Statement in the answer | Value in source | Recalculation | Verdict (correct / wrong / cannot be confirmed from source)\nThen summarize \"what needs fixing\".\n\n# Rules\n- Anything not in the source data is \"cannot be confirmed from source\", even if it sounds right.\n- Always show the formula for calculations.\n\n# Source data\n[PASTE HERE]\n\n# AI answer\n[PASTE HERE]", "ai_table": [["No", "Statement", "Value in source", "Recalculation", "Verdict"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 10 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ Revenue rose 6.25% ((93,500.00-88,000.00)/88,000.00), not 7.2%", "□ Operating profit fell 4,605.00 (5,100.00-495.00)", "□ Payroll was 19,000.00 in both months, so it was not the cause", "□ Advertising rose from 2,200.00 to 6,100.00 (up 3,900.00)", "□ I saved my own verification checklist"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. Revenue rose 6.25% ((93,500.00-88,000.00)/88,000.00), not 7.2% Operating profit fell 4,605.00 (5,100.00-495.00) Payroll was 19,000.00 in both months, so it was not the cause Advertising rose from 2,200.00 to 6,100.00 (up 3,900.00) I saved my own verification checklist

## Scene 11 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["The payroll row was marked \"cannot be confirmed\" → The source data is missing the payroll column. Paste the header and both month rows again as they are.", "The AI's recalculation does not match yours → Trust your own calculation and send: \"Recheck each formula one by one.\""]}
- ナレーション: Common mistakes, and how to fix them. The payroll row was marked "cannot be confirmed". In that case: The source data is missing the payroll column. Paste the header and both month rows again as they are. The AI's recalculation does not match yours. In that case: Trust your own calculation and send: "Recheck each formula one by one."

## Scene 12 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 13 (cta)
- 画面: {"headline": "Today's result", "sub": "Your own verification checklist", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
