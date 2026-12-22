# Prompt field-test checklist（en）

<!-- 生成物：python3 quality-control/field_test.py build で再生成。手で編集しない -->

## Common checks
- [ ] The copied prompt pasted without broken or missing characters
- [ ] The answer follows the requested output format (table, headings, etc.)
- [ ] Numbers match the input/output example, or are correct when recalculated
- [ ] Unclear points are marked as 'to be confirmed' instead of guessed
- [ ] Free-plan limits (count, length, attachments) did not block the run (if they did, record it in issue_summary)

## ACC-001 Sort your tasks by how much AI can help
- Day: 1 / Version: 1.0.0 / Plan needed: Free plan is enough

**Checks (all OK = pass)**
- [ ] Payments and accounting decisions are in group C
- [ ] The 'must NOT give' column lists personal data, bank details and unpublished results
- [ ] Reasons match how your company actually works (the AI does not know your internal rules)

## ACC-002 Turn a vague request into a '5-box' prompt
- Day: 2 / Version: 1.0.0 / Plan needed: Free plan is enough

**Checks (all OK = pass)**
- [ ] The number of lines (20) matches your data
- [ ] The total matches your own SUM in Excel
- [ ] A person decided every 'needs review' line

## ACC-003 Turn rough notes into a procedure with AI touchpoints
- Day: 3 / Version: 1.0.0 / Plan needed: Free plan is enough

**Checks (all OK = pass)**
- [ ] No tasks were added that are not in your notes
- [ ] Times match your notes ('unknown' where missing)
- [ ] Approvals, payments and accounting decisions are marked ×

## ACC-004 Suggest an expense account for each line
- Day: 11 / Version: 1.0.0 / Plan needed: Free plan is enough (for more than 100 lines, a paid plan with file upload is easier)

**Checks (all OK = pass)**
- [ ] Line count (20) and total (3,287.46) match your data (check with SUM)
- [ ] Totals by account add up to the overall total
- [ ] Meeting vs entertainment split matches your company's rules
- [ ] A person decided every 'needs review' line

## ACC-005 Find the differences between the bank and the books (bank reconciliation)
- Day: 10 / Version: 1.0.0 / Plan needed: Free plan is enough

**Checks (all OK = pass)**
- [ ] Closing balances match the last row of each file
- [ ] Recalculate the adjusted balances yourself
- [ ] No 'cause unknown' items remain
- [ ] Corrections were posted only after checking the source documents

## ACC-006 Pull the fields you need from an invoice
- Day: 8 / Version: 1.0.0 / Plan needed: Pasting text works on free plans. PDF/image upload works within each service's free limits (check the limits shown in each app)

**Checks (all OK = pass)**
- [ ] The total matches the invoice
- [ ] Tax ID checked against your tax authority's registry where one exists
- [ ] Due date read correctly

## ACC-007 Write month-over-month P&L comments
- Day: 15 / Version: 1.0.0 / Plan needed: Free plan is enough

**Checks (all OK = pass)**
- [ ] Recalculate the changes yourself (is the % based on last month?)
- [ ] Causes come only from the background you gave
- [ ] No jargon the reader won't understand

## ACC-008 Write a polite email about an awkward money topic
- Day: 12 / Version: 1.0.0 / Plan needed: Free plan is enough

**Checks (all OK = pass)**
- [ ] Amounts and dates match the facts you entered
- [ ] You added the recipient's name yourself before sending
- [ ] It follows your company's reminder process

## ACC-009 Turn meeting notes into an action list with owners and deadlines
- Day: 13 / Version: 1.0.1 / Plan needed: Free plan is enough

**Checks (all OK = pass)**
- [ ] Owners and deadlines match the notes (nothing guessed)
- [ ] Re-read the notes from the top to catch missing actions

## ACC-010 Fact-check and recalculate an AI answer (hallucination check)
- Day: 7 / Version: 1.0.0 / Plan needed: Free plan is enough (run it in a new chat)

**Checks (all OK = pass)**
- [ ] Recalculate every 'wrong' item yourself
- [ ] Delete or add evidence for every 'cannot be confirmed' statement

## ACC-011 Turn a contract into a key terms table (payment, renewal, termination)
- Day: 4 / Version: 1.0.0 / Plan needed: Pasting text works on free plans. Long contracts (roughly 20+ pages) may exceed free-plan input limits, so paste them a few articles at a time

**Checks (all OK = pass)**
- [ ] Each amount, date and rate in the table matches the quoted text
- [ ] You recalculated every "(calculated)" item yourself
- [ ] You searched the contract for each "not stated" item to confirm it really is missing
- [ ] Deadlines such as the renewal notice date are in your team calendar

## ACC-012 Describe the total you need and get Excel formulas plus a way to check them
- Day: 5 / Version: 1.0.0 / Plan needed: Works on free plans (you share only the column layout, not the data)

**Checks (all OK = pass)**
- [ ] The formula result matches the filter + status-bar sum
- [ ] Ranges (such as C2:C21) reach the last row of data
- [ ] The condition text (account name) matches the table exactly

## ACC-013 Clean up bank statement descriptions and match them to customer names
- Day: 6 / Version: 1.0.0 / Plan needed: Works on free plans (up to about 100 rows; paste larger statements in parts)

**Checks (all OK = pass)**
- [ ] The check says "match" and you confirmed it with a calculator
- [ ] Row count equals the original statement (excluding the opening balance)
- [ ] Medium and low confidence rows were checked against invoices or expected receipts
- [ ] No amount changed (compare side by side with the original CSV)

## ACC-014 Draft a journal entry and the points to check from an invoice
- Day: 9 / Version: 1.0.0 / Plan needed: Works on free plans

**Checks (all OK = pass)**
- [ ] Total debits, total credits and the invoice total all match
- [ ] No amount differs from the invoice
- [ ] For each "to confirm" point, you decided whether company rules, your manager or your accountant will settle it

## ACC-015 Build KPI candidates for your own company, with formulas, from your monthly P&L
- Day: 16 / Version: 1.0.0 / Plan needed: Works on free plans

**Checks (all OK = pass)**
- [ ] You recalculated each KPI with the Excel formula and got the same value
- [ ] Cell references (such as B8) match the rows and columns in your sheet
- [ ] "What the data shows" contains no causes that aren't in the data

## ACC-016 Find unusual numbers in a monthly P&L by comparing with the average
- Day: 18 / Version: 1.0.0 / Plan needed: Works on free plans

**Checks (all OK = pass)**
- [ ] You recalculated the averages yourself (e.g. =AVERAGE(G2:G7)) and they match the table
- [ ] Items marked * really meet your rule (such as ±20%)
- [ ] Possible causes are labelled as guesses and paired with who to ask

## ACC-017 Build a 3-month cash flow plan from expected receipts and payments, and spot months that run short
- Day: 17 / Version: 1.0.0 / Plan needed: Works on free plans

**Checks (all OK = pass)**
- [ ] You recalculated each closing balance with a calculator or Excel and it matches
- [ ] Each month's opening balance equals the previous month's closing balance
- [ ] No receipts or payments were added that aren't in the plan

## ACC-018 Replace your monthly CSV import with Power Query steps
- Day: 20 / Version: 1.0.0 / Plan needed: Works on free plans (you share only the column layout, not the data)

**Checks (all OK = pass)**
- [ ] Row count, total deposits and total withdrawals after loading match what you see when you open the original CSV
- [ ] Opening balance + deposits - withdrawals equals the month-end balance
- [ ] Next month, after Refresh with the new CSV, no rows are missing or duplicated

## ACC-019 Design a one-page management dashboard from your monthly P&L
- Day: 21 / Version: 1.0.0 / Plan needed: Works on free plans

**Checks (all OK = pass)**
- [ ] The card values match what the formula cells show
- [ ] Year-to-date ranges (such as B2:B8) run from April to the latest month
- [ ] The note contains no reasons or judgments that aren't in the data

## ACC-020 Draft a monthly budget from your assumptions and list the assumptions to check
- Day: 25 / Version: 1.0.0 / Plan needed: Works on free plans

**Checks (all OK = pass)**
- [ ] You recalculated each month's operating profit as gross profit minus total SG&A
- [ ] Period totals equal the sum of the months
- [ ] No numbers that aren't in the assumptions (such as costs the AI added) slipped in
- [ ] You reviewed the "gaps" table with your manager

## ACC-021 Summarize a long financial report on one page and spot numbers that don't match
- Day: 14 / Version: 1.0.0 / Plan needed: Works on free plans

**Checks (all OK = pass)**
- [ ] You compared each number in the table with the original report
- [ ] You recalculated the rates marked "(calc.)" yourself
- [ ] You asked the author about each item under "Mismatches"
- [ ] No reasons or forecasts were added that are not in the report
