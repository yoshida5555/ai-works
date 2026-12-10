# Day 2｜Prompt basics for accounting work (the 5 boxes)

## Scene 1 (title)
- 画面: {"headline": "Prompt basics for accounting work (the 5 boxes)", "sub": "Day 2", "note": "One 5-box prompt of your own, and suggested accounts for the 20 sample expenses (draft)"}
- ナレーション: Day 2. Prompt basics for accounting work (the 5 boxes). The goal of this lesson is to finish: One 5-box prompt of your own, and suggested accounts for the 20 sample expenses (draft). It takes about 15 minutes.

## Scene 2 (before)
- 画面: {"headline": "Sound familiar?", "bullets": ["You ask the AI for something, but the answer never comes back in the shape you want. You keep rewording and retrying.", "You type \"categorize these expenses\" and get long paragraphs back. You can't tell whether the line count is even right."]}
- ナレーション: Does this sound familiar? You ask the AI for something, but the answer never comes back in the shape you want. You keep rewording and retrying. Before: You type "categorize these expenses" and get long paragraphs back. You can't tell whether the line count is even right.

## Scene 3 (result)
- 画面: {"headline": "Before -> After", "bullets": ["By filling in five boxes (role, goal, output format, rules, material), you get the same Excel-ready table every time."]}
- ナレーション: After this lesson: By filling in five boxes (role, goal, output format, rules, material), you get the same Excel-ready table every time.

## Scene 4 (before)
- 画面: {"headline": "Key terms", "bullets": ["Account (chart of accounts): The category names used to sort money in and out, such as Travel or Office supplies.", "Output format: The shape of the AI's answer: a table, bullets, an email...", "SUM function: The Excel formula that adds numbers, e.g. =SUM(C2:C21)."]}
- ナレーション: First, a few key terms. Account (chart of accounts): The category names used to sort money in and out, such as Travel or Office supplies. Output format: The shape of the AI's answer: a table, bullets, an email... SUM function: The Excel formula that adds numbers, e.g. =SUM(C2:C21).

## Scene 5 (before)
- 画面: {"headline": "Key points", "bullets": ["1. Role: who the AI should be (e.g. a bookkeeper at a small business)", "2. Goal: what you want to make (e.g. suggest an account for each expense)", "3. Output format: the shape you want back (e.g. an Excel-ready table, with column names)", "4. Rules: write 'needs review' when unsure, never change amounts, etc.", "5. Material: the data you give the AI (put it last)"]}
- ナレーション: Here are 5 key points. 1. Role: who the AI should be (e.g. a bookkeeper at a small business) 2. Goal: what you want to make (e.g. suggest an account for each expense) 3. Output format: the shape you want back (e.g. an Excel-ready table, with column names) 4. Rules: write 'needs review' when unsure, never change amounts, etc. 5. Material: the data you give the AI (put it last)

## Scene 6 (result)
- 画面: {"headline": "What you need", "bullets": ["Any one of ChatGPT, Claude or Gemini", "Excel or Google Sheets (to check the total)", "Can be completed on a free plan."]}
- ナレーション: You'll use Any one of ChatGPT, Claude or Gemini, Excel or Google Sheets (to check the total). Can be completed on a free plan.

## Scene 7 (steps)
- 画面: {"headline": "Step by step", "bullets": ["1. Open the sample expense data", "2. Copy the whole table", "3. Open the ACC-002 form in the web app"]}
- ナレーション: Now, step by step. Step 1. Open the sample expense data. Download expenses_2026-10.csv from "Sample files" in the web app and open it in Excel. Step 2. Copy the whole table. Click cell A1, press Ctrl+A (Cmd+A on Mac) to select all, then Ctrl+C to copy. Step 3. Open the ACC-002 form in the web app. There are five boxes. Fill them in while looking at the example, and paste the table into the last box, 5 (Material).

## Scene 8 (steps)
- 画面: {"headline": "Step by step", "bullets": ["4. Click \"Build prompt\" then \"Copy\"", "5. Paste into the AI and send", "6. Check the count and total"]}
- ナレーション: Step 4. Click "Build prompt" then "Copy". The finished prompt is copied. Step 5. Paste into the AI and send. Follow the common steps. Step 6. Check the count and total. In an empty Excel cell type =SUM(C2:C21) and check it matches the AI's total (3,287.46). Also check there are 20 lines.

## Scene 9 (steps)
- 画面: {"headline": "Step by step", "bullets": ["7. Decide the 'needs review' lines yourself"]}
- ナレーション: Step 7. Decide the 'needs review' lines yourself. For the line marked 'needs review' (the laptop), leave a note to check with your company rules or accountant.

## Scene 10 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "# Role\nYou are [PASTE HERE].\n\n# Goal\n[PASTE HERE]\n\n# Output format\n[PASTE HERE]\n\n# Rules\n- If something is unclear or could go either way, do not guess. Write \"needs review\".\n- Only use numbers that appear in the material. If you calculate anything, show the formula.\n[PASTE HERE]\n\n# Material\n[PASTE HERE]", "ai_table": [["Date", "Description", "Amount", "Suggested account", "Reason"]]}
- ナレーション: Here is the actual prompt and an example of the output. Just copy the prompt, paste it into the AI, and send.

## Scene 11 (before)
- 画面: {"headline": "Output checklist", "bullets": ["□ All five boxes are filled (blank boxes make answers inconsistent)", "□ The AI's answer has 20 lines, same as the source", "□ The AI's total matches your Excel SUM (3,287.46)", "□ No amounts were changed (compare line by line, or with the model answer file)", "□ A person decided every 'needs review' line"]}
- ナレーション: Never use the AI's answer as is. Here are 5 things to check. All five boxes are filled (blank boxes make answers inconsistent) The AI's answer has 20 lines, same as the source The AI's total matches your Excel SUM (3,287.46) No amounts were changed (compare line by line, or with the model answer file) A person decided every 'needs review' line

## Scene 12 (before)
- 画面: {"headline": "Common mistakes", "bullets": ["Some lines were skipped ('...and so on') → Send: \"Please list every line without skipping any.\"", "The total doesn't match → AI can make arithmetic mistakes. Treat your Excel SUM as correct and tell the AI: \"The total is X. Please recheck the table.\""]}
- ナレーション: Common mistakes, and how to fix them. Some lines were skipped ('...and so on'). In that case: Send: "Please list every line without skipping any." The total doesn't match. In that case: AI can make arithmetic mistakes. Treat your Excel SUM as correct and tell the AI: "The total is X. Please recheck the table."

## Scene 13 (before)
- 画面: {"headline": "Never enter", "bullets": ["Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work."]}
- ナレーション: One last important point. Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## Scene 14 (cta)
- 画面: {"headline": "Today's result", "sub": "One 5-box prompt of your own, and suggested accounts for the 20 sample expenses (draft)", "note": "AI WORKS"}
- ナレーション: The practice data and prompts are in the web app and the lesson PDF. When you've finished today's work, mark the lesson as done in your progress. Great job.
