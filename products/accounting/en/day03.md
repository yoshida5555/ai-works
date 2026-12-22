# Day 3｜Bringing AI into your workflow (writing the procedure)

- Version: 1.0.0（2026-12-08） / Time: 15min / Paid
- Expert review: Pending (must be checked by a qualified reviewer before release)

## 1. The problem this solves
Processes like the month-end close live only in one person's head, so you can't tell where AI would help.

## 2. Before / After
- **Before**: Only you know the steps. The same steps take too long every month, but you can't see where to start improving.
- **After**: Your rough notes have become a procedure a new hire can follow, each step marked 'use AI / don't', with the top 3 steps where AI helps most.

## 3. What you'll make
A month-end close procedure with AI touchpoints

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini

## 5. Plan needed
Can be completed on a free plan.

## Key terms
- **Workflow**: The order in which work gets done.
- **Payment matching**: Linking each customer payment to its invoice so the invoice is marked as paid.
- **Trial balance**: A list of every account's balance at a point in time, such as month end.

## Key points
- It doesn't need to be perfect: start by giving the AI your bullet-point notes
- Telling the AI 'don't add steps that aren't in my notes' keeps facts and suggestions apart
- AI pays off most on steps that repeat monthly, take time, and are easy to check

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Open the sample month-end notes** — Open monthly_close_memo.txt from "Sample files" in the web app and copy all of it.
5. **Open ACC-003 in the web app and fill in the form** — Process name: "Month-end close". Paste the notes into the notes box, and put the 'Pain points' line into the pain points box.
6. **Click "Build prompt" -> "Copy" -> paste into the AI and send** — Follow the common steps.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
7. **Paste the procedure table into Excel** — Copy the table into Excel and add a checkbox column at the left. Now it's a monthly checklist.
8. **Check it with the checklist and fix it in your own words** — Make sure no steps were added that aren't in your notes, and fix anything that's wrong.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-003）
```text
You are a consultant who improves accounting processes.
Turn the notes below on "[PASTE HERE]" into a procedure a new hire could follow.

# Output format
1. Procedure table with columns: No | When | Task | Tools | Time (estimate) | AI use (◎ AI drafts / ○ AI assists / × no AI) | How to use AI (one line)
2. The top 3 steps where AI would help most, and why
3. Points a person must always check (3-5)

# Rules
- Do not add tasks that are not in the notes. Put any extra ideas in a separate section called "Suggestions".
- If the notes do not give a time, write "unknown".
- Approvals, executing payments and final accounting decisions must be ×.

# Pain points
[PASTE HERE]

# Notes
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/monthly_close_memo.txt`

## 9. Example output
1. Procedure
| No | When | Task | Tools | Time | AI use | How to use AI |
|---|---|---|---|---|---|---|
| 1 | Day 1 | Download bank statement CSV | Online banking | unknown | × | - |
| 2 | Day 1 | Import and key in unmatched items | Accounting software | unknown | ○ | Suggest accounts from descriptions |
| 3 | Day 1 | Total expense claims, match receipts | Excel, receipts | unknown | ○ | Help write formulas |
| 4 | Day 2 | Match customer payments | Bank statement, invoice list | 3 hours | ○ | Suggest payer-to-customer matches |
| 5 | Day 2 | Record sales from invoice PDFs | Invoice PDFs | unknown | ○ | Extract invoice fields |
| 6 | Day 3 | Compare trial balance with last month | Trial balance | 2 hours (comments) | ◎ | Draft variance comments |
| 7 | Day 3 | Email report to manager | Email | unknown | ◎ | Draft the email |
| 8 | Day 4 | Answer questions, fix and re-run | Trial balance | unknown | ○ | Draft answers |

2. Top 3
1) Step 6 comments: 2 hours every month, and AI can draft from the numbers
2) Step 4 matching: 3 hours, and AI can help build a payer-name lookup
3) Step 7 email: written from scratch every month, easy to template

3. Always check
- Matched results agree with the balance in the accounting software
- Numbers in comments agree with the trial balance
- Timing and amount of recorded sales (final call by the accountant)

Suggestions: store the procedure in a shared folder and log the time each step takes

## 10. Output checklist
- [ ] No steps were added that aren't in your notes (or they're under 'Suggestions')
- [ ] Times are only those in your notes; others say 'unknown'
- [ ] Approvals, payments and accounting decisions are marked × (no AI)
- [ ] The top 3 steps match the steps that really take the most time

## 11. Common mistakes and fixes
- **The AI added plausible-sounding steps** → Send: "Remove any steps not in my notes and list them separately under 'Suggestions'."
- **The AI guessed how long steps take** → Send: "Write 'unknown' for any time not stated in my notes."
- **You entered internal system names** → Next time, replace them with generic words such as 'accounting software'.
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Turn it into a handover manual
```text
Turn the procedure table above into a handover manual for someone new to the team. Add 'common mistakes' and 'who to ask (job title)' for each step, and leave anything unknown blank.
```
### Make a time log
```text
For each step in the procedure above, create an Excel table to log time every month. Columns: Month | Step No | Start | End | Minutes (=End-Start formula) | AI used? | Notes
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d03.mp4`
- Short video: `video-factory/renders/en/short-d03.mp4`

## 14. Quick quiz
1. What should you prepare first when asking AI to write a procedure?
   - (a) A perfect manual
   - (b) Bullet-point notes
   - (c) Your accounting software password
2. Which steps benefit most from AI?
   - (a) Ones done once a year
   - (b) Ones that repeat monthly and take time
   - (c) Ones that need approval
3. What should you do when the AI adds steps that aren't in your notes?
   - (a) Keep them
   - (b) Have it move them to 'Suggestions'
   - (c) Stop using AI

<details><summary>Answers</summary>

1. (b) Notes are enough. Never enter passwords.
2. (b) The more a task repeats, the more the savings add up.
3. (b) Separating facts from suggestions keeps the procedure accurate.

</details>


*All company names and data are fictional.*
