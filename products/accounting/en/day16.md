# Day 16｜KPI analysis (choose three numbers to watch each month, with formulas)

- Version: 1.0.0（2026-12-25） / Time: 12min / Paid
- Expert review: Not required (no accounting, tax or audit judgments)

## 1. The problem this solves
The monthly P&L is full of numbers. You don't know which ones to watch, so you notice a fall in profit too late.

## 2. Before / After
- **Before**: You read every line from top to bottom and calculate whatever catches your eye, so the numbers you look at change from month to month.
- **After**: You have three numbers that fit your purpose, each with an Excel formula. You can check the same numbers the same way every month.

## 3. What you'll make
A list of three KPIs for your company (formula, September and October values, when to check, and who to ask when it moves)

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / Excel (Google Sheets also works), to check the AI's math

## 5. Plan needed
Can be completed on a free plan.

## Key terms
- **KPI**: A number you keep watching to see whether work is going well. Short for key performance indicator.
- **Gross margin**: The share of revenue left after cost of sales. Divide gross profit by revenue.
- **Cell reference**: The address of a box in a spreadsheet. D8 means column D, row 8.

## Key points
- Decide what you want to know before you choose numbers
- Recalculate the AI's percentages with an Excel formula
- Line up several months to learn what is normal

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Paste your purpose and seven months of P&L into ACC-015 and send** — In "Industry and why you look at the numbers", enter "Wholesale of household goods (fictional company). Want to know quickly why profit fell in October". Paste everything in monthly_pl_2026.csv, including the headings, and send it to the AI.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
5. **Check the October gross margin in Excel** — Open monthly_pl_2026.csv in Excel and type =D8/B8 in cell K8. If you see 0.37, the AI's 37.00% is right.
6. **Copy the formula to the other months** — Copy K8 and paste it into K2 to K7. April to September all show 0.4, which is 40.00%. Only October fell.
7. **Choose three of the candidates** — Keep the ones that help you learn why profit fell. In this example they are gross margin, advertising ratio and operating margin.
8. **Add when to check and who to ask** — Add two columns to your three KPIs: when you check it each month, and who you ask when it moves. Show your manager and agree on the three.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-015）
```text
Using the monthly P&L data below, suggest up to 5 KPIs (key indicators) worth tracking every month.

# Company and purpose
[PASTE HERE]

# Output
1. KPI table: KPI | What it tells you (one plain line) | Formula (in words) | Excel formula (cell references in the pasted table) | Values for the last 2 months
2. What the data shows (facts only)
3. What to find out (anything involving guesses goes here)

# Rules
- KPIs that need data not provided (customer counts, inventory, etc.) go in a separate list marked "needs more data".
- Round rates to 2 decimal places and show the formula.
- Write Excel formulas assuming the data, including headings, was pasted starting at cell A1.

# Data
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/monthly_pl_2026.csv`

## 9. Example output
1. KPI candidates
| KPI | What it tells you | Formula | Excel (October) | Sep | Oct |
|---|---|---|---|---|---|
| Gross margin | Share of revenue left after cost of sales | Gross profit / Revenue | =D8/B8 | 40.00% | 37.00% |
| Advertising ratio | How much of revenue went to advertising | Advertising / Revenue | =G8/B8 | 2.50% | 6.52% |
| SG&A ratio | Weight of all operating expenses vs. revenue | Total SG&A / Revenue | =I8/B8 | 34.20% | 36.47% |
| Operating margin | How much profit the core business keeps | Operating profit / Revenue | =J8/B8 | 5.80% | 0.53% |
| Revenue growth (MoM) | How fast revenue is growing | This month / Last month - 1 | =B8/B7-1 | - | 6.25% |

Needs more data: average order value, inventory days (no customer or inventory data)

2. What the data shows
- October revenue grew 6.25% over September, but gross margin fell from 40.00% to 37.00%
- The advertising ratio rose from 2.50% to 6.52%
- As a result, operating margin fell from 5.80% to 0.53%

3. What to find out
- Why gross margin fell (discounts, higher purchase prices, product mix? These are guesses; ask Sales and Purchasing)
- Whether the advertising shows up in sales from November

## 10. Output checklist
- [ ] Gross margin: 40.00% to 37.00% (Sep to Oct)
- [ ] Advertising ratio: 2.50% to 6.52%
- [ ] Operating margin: 5.80% to 0.53%
- [ ] Cell references match your rows and columns
- [ ] Three KPIs, each with a check date and a person to ask

## 11. Common mistakes and fixes
- **Excel gives a different answer from the AI** → Check that the headings are in row 1 and October is in row 8. If not, send this with your actual row number: "October is in row __. Correct the Excel formulas."
- **Excel shows 0.37 or 37% without two decimal places** → The math is right. On the Home tab, click the % button, then click Increase Decimal twice to show 37.00%.
- **The AI gives values for average order value or inventory days** → Your data has no customer or inventory numbers, so the AI made them up. Send: "For KPIs that need data I did not provide, give no value and list them under 'needs more data'."
- **The AI returns ten KPIs** → Send: "Rank them by how well they fit my purpose and keep only the top five. Add one line on why you chose each."
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Show the seven-month trend and the normal range
```text
From the KPIs above, calculate gross margin, advertising ratio and operating margin for every month in the data and put them in one table. Round to 2 decimal places. Below the table, give the lowest and highest value of each KPI for all months except the last one, and say whether the last month is "inside" or "outside" that range. Do not guess at causes.
```
### Turn it into a note for your manager
```text
Write a note of up to 150 words proposing to my manager that we check these three KPIs every month. For each KPI, give one line with what it tells us, the values for the last two months, and who to ask when it moves. Do not include numbers or benefits that are not in this conversation.

The three KPIs: [PASTE HERE]
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d16.mp4`
- Short video: short-d16 (not yet produced)

## 14. Quick quiz
1. In October, revenue was 93,500.00, gross profit 34,595.00 and operating profit 495.00. What is the operating margin?
   - (a) 37.00%
   - (b) 1.43%
   - (c) 0.53%
2. The advertising ratio was 2.03% to 2.50% from April to September, and 6.52% in October. What can you say from the data alone?
   - (a) October is outside the earlier range
   - (b) The advertising failed
   - (c) Advertising should stop in November
3. The AI suggests "inventory days", but your data has no inventory numbers. What do you do?
   - (a) Ask the AI to estimate the inventory
   - (b) List it under "needs more data" and get inventory data if you want to use it
   - (c) Use revenue in place of inventory

<details><summary>Answers</summary>

1. (c) Divide operating profit of 495.00 by revenue of 93,500.00. 37.00% is the gross margin, and 1.43% comes from dividing by gross profit by mistake.
2. (a) The data only shows that October is outside the normal range. To judge the advertising or decide whether to continue, talk to Sales and look at revenue from November on.
3. (b) You cannot calculate a KPI without its source data. If you need it, ask the team that holds the inventory numbers first, then add it.

</details>


*All company names and data are fictional.*
