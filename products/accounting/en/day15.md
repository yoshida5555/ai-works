# Day 15｜Financial statement analysis (month-over-month comments backed by numbers)

- Version: 1.0.1（2026-12-24） / Time: 12min / Paid
- Expert review: Pending (must be checked by a qualified reviewer before release)

## 1. The problem this solves
Every month it takes time to explain what changed in the P&L and by how much. You are also unsure how to write about causes.

## 2. Before / After
- **Before**: You calculate the changes in a spreadsheet and write each comment from scratch. Where the reason is unclear, you fill the gap with something that sounds likely.
- **After**: Paste two months of P&L and get a table of changes and draft comments. You only check the math and ask the right people about causes.

## 3. What you'll make
Three month-over-month comments (math checked, with "needs checking" and who to ask wherever the cause is unknown)

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / A calculator (to check changes in amount and %)

## 5. Plan needed
Can be completed on a free plan.

## Key terms
- **Change %**: How much a number moved from last month. Divide the change by last month's amount.
- **Point**: The unit for a gap between two percentages. From 40% to 37% is "down 3 points".
- **SG&A**: The costs of selling and running the company, such as payroll, rent and advertising.

## Key points
- Always divide by last month's amount to get the change %
- Check the change in operating profit by adding up its parts
- The data shows what changed. To learn why, ask a person

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Paste two months of P&L into ACC-007 and send** — Enter "September and October 2026" in "Months to compare". Paste the header and the September and October rows of monthly_pl_2026.csv into "P&L data". Choose "Manager" as the reader, enter "none" for the background, and send it to the AI.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
5. **Recalculate the change %** — For advertising, 3,900.00 / 2,200.00 is an increase of 177.27%. Check that the AI divided by the September amount.
6. **Check the fall in operating profit by its parts** — Gross profit fell 605.00, advertising rose 3,900.00 and other SG&A rose 100.00. Together that is 4,605.00, so it matches.
7. **Look at how causes are written** — The background was "none", so "needs checking" is the right answer for causes. If a sentence states a cause as fact, it is the AI's guess, so correct it.
8. **Add one line of background and send again** — meeting_notes_2026-11-04.txt says Sales will be asked about advertising. Enter "Checking with Sales why advertising rose" as the background and finish the comments.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-007）
```text
You are an accountant at a small company. Compare the P&L for [PASTE HERE] and write comments for the [PASTE HERE].

# Steps
1. Table of change in amount and % for each line (show the formula)
2. Calculate the change in gross margin and operating profit
3. Write 3 comments, biggest impact first

# Rules
- Only use causes stated in the background. For anything else, write "needs checking" and suggest who to ask.
- Numbers must be exact. Percentages to 2 decimal places.
- End with a bullet list of "points to check".

# Background
[PASTE HERE]

# Data
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/monthly_pl_2026.csv`
- `sample-data/en/meeting_notes_2026-11-04.txt`

## 9. Example output
| Line | Sep | Oct | Change | Change % |
|---|---|---|---|---|
| Revenue | 88,000.00 | 93,500.00 | +5,500.00 | +6.25% |
| Cost of sales | 52,800.00 | 58,905.00 | +6,105.00 | +11.56% |
| Gross profit | 35,200.00 | 34,595.00 | -605.00 | -1.72% |
| Advertising | 2,200.00 | 6,100.00 | +3,900.00 | +177.27% |
| Total SG&A | 30,100.00 | 34,100.00 | +4,000.00 | +13.29% |
| Operating profit | 5,100.00 | 495.00 | -4,605.00 | -90.29% |

Gross margin: 40.00% -> 37.00% (down 3.00 points)

Comments
1) Operating profit fell 4,605.00 to 495.00, mainly because advertising rose 3,900.00 and the cost-of-sales ratio went up.
2) Revenue grew 6.25%, but cost of sales grew 11.56%, so gross margin fell from 40.00% to 37.00%. Cause needs checking (ask purchasing about unit costs and product mix).
3) Advertising was about 2.8 times last month. Reason needs checking (ask sales about the campaign and how results will be measured).

Points to check
- Why the cost-of-sales ratio increased
- Why advertising increased, and the outlook from November

## 10. Output checklist
- [ ] Operating profit fell 4,605.00 (5,100.00 to 495.00)
- [ ] The parts add up to 4,605.00
- [ ] Advertising change is 177.27% (divided by September)
- [ ] Gross margin went from 40.00% to 37.00%
- [ ] Unknown causes say "needs checking" and who to ask

## 11. Common mistakes and fixes
- **The change in advertising is shown as 63.93%** → It was divided by the October amount. Send: "Recalculate each change % by dividing the change by last month's amount."
- **A cause you never gave appears, such as "because we stepped up advertising"** → Send: "Change any cause that is not in the background to 'needs checking' and suggest who to ask."
- **The comment says gross margin "fell 3%"** → The gap between two percentages is in points, so "down 3.00 points" is correct. Send: "Write differences between percentages in points."
- **The comments compare other months** → You may have pasted every month. Start a new chat and paste only the header and the two months you want to compare.
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Split the fall in gross profit into two parts
```text
Split the change in gross profit above into these two parts and show the formulas. (1) From higher revenue: change in revenue x last month's gross margin. (2) From the change in margin: this month's revenue x the difference in gross margin. Then check that (1) plus (2) equals the change in gross profit. Do not guess at causes.
```
### Turn open points into questions
```text
Turn the "points to check" above into questions, grouped by the person to ask. Ask one thing per question and state which line changed and by how much. Do not use wording that blames the person.
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d15.mp4`
- Short video: short-d15 (not yet produced)

## 14. Quick quiz
1. Advertising was 2,200.00 in September and 6,100.00 in October. What is the month-over-month change?
   - (a) Up 63.93%
   - (b) Up 177.27%
   - (c) Up 277.27%
2. Revenue rose but gross profit fell. What can you say from the data alone?
   - (a) A supplier raised its prices
   - (b) More items were sold at a discount
   - (c) Cost of sales rose more than revenue
3. The report is due and nobody has told you why advertising rose. What do you write?
   - (a) Have the AI write the most likely reason
   - (b) The amount of the increase, and that the reason is being checked
   - (c) Nothing about advertising

<details><summary>Answers</summary>

1. (b) Divide the increase of 3,900.00 by last month's 2,200.00. 63.93% comes from dividing by this month by mistake, and 277.27% is this month as a percentage of last month.
2. (c) Revenue rose 5,500.00 and cost of sales rose 6,105.00. This data cannot tell you whether price increases or discounts are the reason. Ask the people in charge.
3. (b) Keep the numbers you know apart from what you don't know yet. A guess written as a reason may have to be corrected later.

</details>


*All company names and data are fictional.*
