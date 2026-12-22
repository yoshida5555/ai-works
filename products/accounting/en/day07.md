# Day 7｜Checking AI output and preventing hallucinations (verify numbers and causes against the source)

- Version: 1.0.0（2026-12-12） / Time: 15min / Paid
- Expert review: Pending (must be checked by a qualified reviewer before release)

## 1. The problem this solves
The monthly commentary the AI wrote sounds plausible, but you can't tell whether its numbers and explanations are right.

## 2. Before / After
- **Before**: You either paste the AI's text straight into your report or rewrite all of it yourself.
- **After**: Paste the source data and the AI's answer, and you get a table that gives a recalculation and a verdict (correct / wrong / cannot be confirmed) for each statement. You check the wrong items yourself and keep a personal verification checklist you can reuse.

## 3. What you'll make
Your own verification checklist

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / Excel or Google Sheets (for recalculation)

## 5. Plan needed
Can be completed on a free plan (run the check in a new chat).

## Key terms
- **Hallucination**: When an AI writes something untrue in a convincing way. Wrong numbers and unsupported explanations of causes are typical.
- **Source data**: A table or document you know is correct. You check the AI's answer against it.
- **Month-on-month change**: How much this month rose or fell compared with last month: (this month - last month) / last month.

## Key points
- Recalculate numbers from the source data. Asking the AI "Is this right?" is not a check
- For any explanation of a cause, find the row in the source data that supports it
- Run the check in a new chat, and let a person make the final call using the source data

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Open the sample monthly P&L** — In the web app, open monthly_pl_2026.csv from Sample files and copy the header and the September and October rows (fictional data).
5. **Open ACC-010 in the web app and fill in both fields** — Put the three copied rows in Source data and the input example text as the AI answer to check.
6. **Build the prompt, copy it and send it in a new chat** — Open a new chat so the earlier conversation does not influence the check.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
7. **Recalculate the rows marked wrong yourself** — Work out the growth rate and the fall in operating profit, and check in the source whether payroll went up.
8. **Write and save your own verification checklist** — Sum up what you checked today in five items or fewer and keep it where you see it before using AI text.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-010）
```text
You are a strict reviewer. Check every number and fact in the "AI answer" below against the "Source data" only.

# Output format
Table: No | Statement in the answer | Value in source | Recalculation | Verdict (correct / wrong / cannot be confirmed from source)
Then summarize "what needs fixing".

# Rules
- Anything not in the source data is "cannot be confirmed from source", even if it sounds right.
- Always show the formula for calculations.

# Source data
[PASTE HERE]

# AI answer
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/monthly_pl_2026.csv`

## 9. Example output
| No | Statement | Value in source | Recalculation | Verdict |
|---|---|---|---|---|
| 1 | Revenue 93,500.00 | 93,500.00 | - | correct |
| 2 | Up 7.2% | Up 6.25% | (93,500.00-88,000.00)/88,000.00 | wrong |
| 3 | Operating profit fell about 4,600 | Fell 4,605.00 | 5,100.00-495.00 | correct (rounded) |
| 4 | Mainly because payroll increased | No payroll data | - | cannot be confirmed from source |

What needs fixing
- The growth rate is 6.25%, not 7.2%
- The cause of the profit drop cannot be stated from this data. Check line-item data before giving a cause

## 10. Output checklist
- [ ] Revenue rose 6.25% ((93,500.00-88,000.00)/88,000.00), not 7.2%
- [ ] Operating profit fell 4,605.00 (5,100.00-495.00)
- [ ] Payroll was 19,000.00 in both months, so it was not the cause
- [ ] Advertising rose from 2,200.00 to 6,100.00 (up 3,900.00)
- [ ] I saved my own verification checklist

## 11. Common mistakes and fixes
- **The payroll row was marked "cannot be confirmed"** → The source data is missing the payroll column. Paste the header and both month rows again as they are.
- **The AI's recalculation does not match yours** → Trust your own calculation and send: "Recheck each formula one by one."
- **The checking AI guessed a cause that is not in the source data** → Send: "Mark anything not in the source data as 'cannot be confirmed'."
- **You checked in the same chat and the earlier answer influenced it** → Open a new chat and paste the prompt again.
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Rewrite the commentary without the errors
```text
Fix every item you marked 'wrong' or 'cannot be confirmed' in the table above, and write a three-sentence monthly comment based only on the source data. When you give a cause, put the line item and amount you relied on in brackets.
```
### Draft your own verification checklist
```text
Turn the things an accountant should check before using AI-written text into a five-item checklist. Include recalculating numbers, checking totals, evidence for causes, information not in the source, and who makes the final check.
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d07.mp4`
- Short video: short-d07 (not yet produced)

## 14. Quick quiz
1. How do you check whether the numbers in an AI answer are right?
   - (a) Ask the same AI "Is this right?"
   - (b) Recalculate them yourself from the source data
   - (c) Ask again in different words
2. The AI wrote that operating profit fell mainly because payroll increased. What do you do first?
   - (a) Use it in the report as is
   - (b) Check in the source data whether payroll went up
   - (c) Delete just the cause
3. Where should you send the verification prompt?
   - (a) In the chat that wrote the answer
   - (b) In a new chat
   - (c) Either is fine

<details><summary>Answers</summary>

1. (b) An AI checking itself can miss errors. Recalculate numbers from the source data.
2. (b) Check the row behind any cause. In the sample, payroll did not change, so the statement was wrong.
3. (b) The same chat tends to repeat its earlier answer, so check in a new chat.

</details>


*All company names and data are fictional.*
