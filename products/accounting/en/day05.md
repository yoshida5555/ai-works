# Day 5｜Working with Excel and spreadsheets (let AI write formulas, then check them)

- Version: 1.0.0（2026-12-10） / Time: 15min / Paid
- Expert review: Not required (no accounting, tax or audit judgments)

## 1. The problem this solves
You don't know functions like SUMIFS or COUNTIF, so you total accounts and count entries with a calculator or by hand, which takes time.

## 2. Before / After
- **Before**: You filter the expense list and add up each account with a calculator. You repeat this every month, and it's hard to notice a missed line.
- **After**: Describe the totals you need in plain words and get ready-to-paste formulas plus a way to check them without formulas. You use a formula only after its answer matches the status-bar sum.

## 3. What you'll make
AI-written formulas and a test table

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / Excel or Google Sheets

## 5. Plan needed
Can be completed on a free plan (you share only the column layout with the AI, not the data).

## Key terms
- **Function / formula**: A ready-made calculation such as "=SUM(C2:C21)" that you type into a cell.
- **Cell range**: The first and last cells used in a calculation, such as "C2:C21": column C from row 2 to row 21.
- **SUMIFS**: A function that adds only the rows that meet a condition. Example: add amounts only where the account is "Travel".
- **Status bar**: The strip at the very bottom of the Excel window. When you select cells it shows their sum and count, which you can use to check without formulas.

## Key points
- Give the AI only the column layout and what you want. It can write formulas without your amounts or names
- Always check a formula's answer another way: filter plus the status-bar sum
- If the answers don't match, first suspect the range (does it reach the last row?) and the condition text (is it spelled exactly the same?)

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Open the sample expense list** — In the web app, open Sample files, download expenses_2026-10_answer.csv and open it in Excel (or Google Sheets). Column A is Date, B Description, C Amount, D Account; data is in rows 2-21 (fictional data).
5. **Open ACC-012 in the web app and fill in the form** — Enter your app, the table layout (column letters, headings, row range) and the totals you need (total amount, total for Travel, number of entries, entries of 100.00 or more). Don't enter the amounts themselves.
6. **Click Build prompt -> Copy -> paste into the AI and send** — Same as the common steps.
7. **Paste the formulas into F2-F5** — Copy the formula column and paste into empty cells (such as F2). If numbers appear, it worked. If you see an error, check Common mistakes.
8. **Check without formulas and save the test table** — Select C2:C21 and read the sum in the status bar, then filter column D to "Travel" and read the sum. Confirm each matches the formula, and save the results as a table.
9. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
10. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
11. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
12. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-012）
```text
Write formulas for [PASTE HERE]. I am not familiar with formulas.

# Table layout
[PASTE HERE]

# What I want
[PASTE HERE]

# Output
1. For each item: cell to enter | formula (ready to copy) | what it does (one plain sentence)
2. Test table: how to check each answer without formulas (filters, the sum shown in the status bar, etc.)
3. Three common errors (such as #VALUE!) and how to fix them

# Rules
- Do not use columns or rows that are not in the layout.
- Only use functions available in [PASTE HERE].
- Do not write the calculated results (I will check them in my own sheet).
```

## 8. Practice data
- `sample-data/en/expenses_2026-10_answer.csv`

## 9. Example output
1. Formulas
| What | Cell | Formula | What it does |
|---|---|---|---|
| Total amount | F2 | =SUM(C2:C21) | Adds rows 2-21 of column C |
| Total for Travel | F3 | =SUMIFS(C2:C21,D2:D21,"Travel") | Adds column C only where column D is "Travel" |
| Number of entries | F4 | =COUNTA(B2:B21) | Counts rows with a description |
| Entries of 100.00 or more | F5 | =COUNTIF(C2:C21,">=100") | Counts rows where column C is 100 or more |

2. Test table (answers with the sample data)
| Formula | Value you should see | How to check without formulas |
|---|---|---|
| Total amount | 3,287.46 | Select C2:C21 and read "Sum" in the status bar |
| Total for Travel | 348.20 | Filter column D to "Travel", select column C, read "Sum" |
| Number of entries | 20 | Read "Count" in the status bar |
| Entries of 100.00 or more | 5 | Filter column C to "100 or more" and count the rows |

3. Common errors
- #VALUE!: amounts stored as text -> select the column and use "Convert to Number"
- Result is 0: spaces before/after the account name -> make a helper column with =TRIM(D2)
- #NAME?: misspelled function name -> retype it

## 10. Output checklist
- [ ] The total-amount formula matches the status-bar sum when you select C2:C21 (3,287.46 with the sample data)
- [ ] The Travel total (348.20 with the sample data) matches the sum after filtering column D
- [ ] Number of entries is 20 and entries of 100.00 or more is 5 (sample data)
- [ ] Formula ranges reach the last row of data (row 21)
- [ ] You did not paste real amounts, customer names or personal names into the AI

## 11. Common mistakes and fixes
- **Pasting the formula shows #NAME?** → Check the function name, commas and brackets for typos or non-standard characters and retype them. If it still appears, tell the AI "I get #NAME?. My app is ...".
- **The Travel total is 0** → Check that the condition text matches the account name in the table exactly. If there are leading or trailing spaces, ask the AI "Also show me how to remove spaces in column D".
- **You added rows but the total didn't change** → The range (C2:C21) doesn't include the new rows. Widen it, or ask the AI "How can the range grow automatically when rows are added?" (it will suggest using a Table).
- **The AI wrote the values you should see, and they differ from your sheet** → The AI hasn't seen your sheet. Ignore its numbers and trust the values you checked with filters and the status bar.
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Build a summary of totals by account
```text
In the same table, I want a summary of total amount per account in column D. Show me two ways, with numbered steps: (1) with functions, listing unique account names in column H and totals in column I, and (2) with a PivotTable. Do not write calculated results.
```
### Have a formula explained
```text
Explain what this formula does, piece by piece, for someone who doesn't know functions. Finish with one way to check its answer without formulas.

=SUMIFS(C2:C21,D2:D21,"Travel",A2:A21,">=2026-10-16")
```

## 13. Videos
- Explainer video: explainer-d05 (not yet produced)
- Short video: short-d05 (not yet produced)

## 14. Quick quiz
1. When asking AI to write Excel formulas, what should you give it?
   - (a) All your expense data
   - (b) The column layout and the totals you need
   - (c) Customer names and amounts
2. Which is a good way to check that an AI-written formula is right?
   - (a) Ask the AI "Is this correct?"
   - (b) Calculate separately with filters and the status-bar sum, and compare
   - (c) Type the formula twice
3. SUMIFS returns 0 for an account. What should you check first?
   - (a) Whether the condition text exactly matches the account name in the table
   - (b) Restart the computer
   - (c) Switch to a different AI service

<details><summary>Answers</summary>

1. (b) Formulas can be written from the column layout alone. You don't need to paste real data.
2. (b) Checking means getting the same answer by a different method.
3. (a) Spaces or spelling differences that leave no matching rows are the most common cause.

</details>


*All company names and data are fictional.*
