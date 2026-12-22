# Day 2｜Prompt basics for accounting work (the 5 boxes)

- Version: 1.0.0（2026-12-08） / Time: 15min / Free
- Expert review: Pending (must be checked by a qualified reviewer before release)

## 1. The problem this solves
You ask the AI for something, but the answer never comes back in the shape you want. You keep rewording and retrying.

## 2. Before / After
- **Before**: You type "categorize these expenses" and get long paragraphs back. You can't tell whether the line count is even right.
- **After**: By filling in five boxes (role, goal, output format, rules, material), you get the same Excel-ready table every time.

## 3. What you'll make
One 5-box prompt of your own, and suggested accounts for the 20 sample expenses (draft)

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / Excel or Google Sheets (to check the total)

## 5. Plan needed
Can be completed on a free plan.

## Key terms
- **Account (chart of accounts)**: The category names used to sort money in and out, such as Travel or Office supplies.
- **Output format**: The shape of the AI's answer: a table, bullets, an email...
- **SUM function**: The Excel formula that adds numbers, e.g. =SUM(C2:C21).

## Key points
- 1. Role: who the AI should be (e.g. a bookkeeper at a small business)
- 2. Goal: what you want to make (e.g. suggest an account for each expense)
- 3. Output format: the shape you want back (e.g. an Excel-ready table, with column names)
- 4. Rules: write 'needs review' when unsure, never change amounts, etc.
- 5. Material: the data you give the AI (put it last)

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Open the sample expense data** — Download expenses_2026-10.csv from "Sample files" in the web app and open it in Excel.
5. **Copy the whole table** — Click cell A1, press Ctrl+A (Cmd+A on Mac) to select all, then Ctrl+C to copy.
6. **Open the ACC-002 form in the web app** — There are five boxes. Fill them in while looking at the example, and paste the table into the last box, 5 (Material).
7. **Click "Build prompt" then "Copy"** — The finished prompt is copied.
8. **Paste into the AI and send** — Follow the common steps.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
9. **Check the count and total** — In an empty Excel cell type =SUM(C2:C21) and check it matches the AI's total (3,287.46). Also check there are 20 lines.
10. **Decide the 'needs review' lines yourself** — For the line marked 'needs review' (the laptop), leave a note to check with your company rules or accountant.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-002）
```text
# Role
You are [PASTE HERE].

# Goal
[PASTE HERE]

# Output format
[PASTE HERE]

# Rules
- If something is unclear or could go either way, do not guess. Write "needs review".
- Only use numbers that appear in the material. If you calculate anything, show the formula.
[PASTE HERE]

# Material
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/expenses_2026-10.csv`
- `sample-data/en/expenses_2026-10_answer.csv`

## 9. Example output
| Date | Description | Amount | Suggested account | Reason |
|---|---|---|---|---|
| 2026-10-01 | Taxi to client meeting | 23.80 | Travel | Business travel |
| 2026-10-05 | Client dinner, 4 people | 242.00 | Client entertainment | Meal with clients |
| 2026-10-12 | Lunch boxes for internal meeting, 8 people | 64.80 | Meeting expenses | Internal meeting food |
| 2026-10-31 | Laptop x1 (1,650.00 incl. tax) | 1,650.00 | Needs review | Equipment of 1,000.00 or more |
| ... (20 rows in total) | | | | |

Total (20 lines): 3,287.46
Needs review: laptop 1,650.00 (check with your accountant whether to capitalize or expense it)

## 10. Output checklist
- [ ] All five boxes are filled (blank boxes make answers inconsistent)
- [ ] The AI's answer has 20 lines, same as the source
- [ ] The AI's total matches your Excel SUM (3,287.46)
- [ ] No amounts were changed (compare line by line, or with the model answer file)
- [ ] A person decided every 'needs review' line

## 11. Common mistakes and fixes
- **Some lines were skipped ('...and so on')** → Send: "Please list every line without skipping any."
- **The total doesn't match** → AI can make arithmetic mistakes. Treat your Excel SUM as correct and tell the AI: "The total is X. Please recheck the table."
- **Unfamiliar account names appeared** → Add to box 4: "Only use these accounts: ..." with your company's list, and send again.
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Match your company's chart of accounts
```text
Redo the table using only the accounts below. Mark anything that doesn't fit as 'needs review'.
Accounts: [PASTE YOUR ACCOUNT LIST]
```
### Explain it to non-accountants
```text
In three lines, explain the difference between meeting expenses and client entertainment for staff outside accounting. Where company rules are unknown, write 'check company rules'.
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d02.mp4`
- Short video: `video-factory/renders/en/short-d02.mp4`

## 14. Quick quiz
1. Which of the 5 boxes is best placed last?
   - (a) Role
   - (b) Material (data)
   - (c) Output format
2. What is a good way to check the AI's total?
   - (a) Ask the AI again
   - (b) Use Excel's SUM function
   - (c) Just trust it
3. How should the AI handle transactions it can't judge?
   - (a) Guess
   - (b) Write 'needs review'
   - (c) Delete them

<details><summary>Answers</summary>

1. (b) Putting long data last keeps your instructions from getting buried.
2. (b) Spreadsheets are the reliable way to check math.
3. (b) Mark them 'needs review' so a person decides.

</details>


*All company names and data are fictional.*
