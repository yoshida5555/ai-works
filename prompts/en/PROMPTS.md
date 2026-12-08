# Practical Prompt Library（en）

## ACC-001 Sort your tasks by how much AI can help

| ID | ACC-001 |
|---|---|
| Roles | Accountant / Finance staff |
| Task | Task inventory |
| Level | Easy |
| Purpose | Split your tasks into 'AI drafts it / AI only assists / a human does it' and pick the first task to try |
| What you need | A list of your tasks (names only) |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Free plan is enough |
| Last checked | 2026-12-08 |
| Version | 1.0.0 |
| Check status | Checked in the production environment (Claude). Not yet tested in the ChatGPT, Gemini or consumer apps |

```text
You are an adviser who knows both accounting work and AI tools.
I am a(n) [PASTE HERE]. Sort the tasks below into three groups based on how generative AI should be used.

A: AI can write the first draft (a human checks and finishes it)
B: AI only helps with research or organizing
C: A human does it without AI (decisions, approvals, highly confidential work)

# Output format
A table with these columns: Task | Group (A/B/C) | Reason (max 12 words) | Info you may give the AI | Info you must NOT give the AI
After the table, pick ONE task to try first and explain why in two lines.

# Rules
- Final accounting or tax decisions must be in group C.
- If you are unsure, write "needs checking" instead of guessing.

# My tasks
[PASTE HERE]
```

**Form fields (Level 2)**: `tasks`=Your tasks (one per line), `role`=Your role

**Example input**
```json
{
 "role": "Accountant",
 "tasks": "Checking expense claims against receipts\nIssuing and sending customer invoices\nMatching customer payments to open invoices\nPreparing the monthly trial balance and month-over-month comments\nPreparing supplier payments (bank transfer files)\nAnswering staff questions about expense rules\nDeciding the accounting treatment of new transactions\nWriting questions to our external accountant\nUpdating the fixed asset register\nPreparing the monthly report for my manager"
}
```

**Example output**

| Task | Group | Reason | Info you may give | Info you must NOT give |
|---|---|---|---|---|
| Checking expense claims | B | Matching must be checked by a person | Generic policy wording | Employee names, bank details |
| Issuing customer invoices | A | Good for drafting cover emails | Templates, fictional examples | Real invoice amounts |
| Matching customer payments | B | Can suggest name matches | Anonymized payer names | Real bank statements |
| Monthly comments on trial balance | A | Good for drafting comments | Account totals without company name | Unpublished results |
| Supplier payments | C | Mistakes are costly and hard to undo | None | Any payment file |
| Expense rule questions | A | Good for drafting answers | The relevant policy text | Individual claims |
| Accounting treatment of new deals | C | Final call belongs to people and experts | Only a summary of the issue | Contracts |
| Questions to external accountant | A | Good for structuring questions | Anonymized deal summary | Client names, amounts |
| Fixed asset register | B | Useful lives need checking | General asset classes | The register itself |
| Monthly report for manager | A | Good for outline and wording | Anonymized figures | HR or unpublished info |

Try first: month-over-month comments on the trial balance.
Why: it repeats every month, takes time, and the numbers are easy to check.

**How to check**
- Payments and accounting decisions are in group C
- The 'must NOT give' column lists personal data, bank details and unpublished results
- Reasons match how your company actually works (the AI does not know your internal rules)

**Cautions**
- Enter task names only. Do not enter real customer names or amounts.
- The grouping is a guide. Your company's AI policy always comes first.

---
## ACC-002 Turn a vague request into a '5-box' prompt

| ID | ACC-002 |
|---|---|
| Roles | Accountant / Finance staff / Office administrator |
| Task | Prompt writing |
| Level | Easy |
| Purpose | Build a prompt with all 5 parts: role, goal, output format, rules and material |
| What you need | What you want the AI to do (1-2 lines) |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Free plan is enough |
| Last checked | 2026-12-08 |
| Version | 1.0.0 |
| Check status | Checked in the production environment (Claude). Not yet tested in consumer apps |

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

**Form fields (Level 2)**: `role`=1. Role: what expert should the AI be?, `goal`=2. Goal: what do you want to make?, `material`=3. Material: data or text you give the AI, `format`=4. Output format: how do you want it back?, `rules`=5. Rules: what should the AI be careful about?

**Example input**
```json
{
 "role": "a bookkeeper at a small business",
 "goal": "suggest an expense account for each line of the expense list",
 "format": "A table I can paste into Excel (Date | Description | Amount | Suggested account | Reason), then a total by account",
 "rules": "- Mark any equipment of 1,000.00 or more as 'needs review'",
 "material": "(paste the contents of sample-data/en/expenses_2026-10.csv)"
}
```

**Example output**

| Date | Description | Amount | Suggested account | Reason |
|---|---|---|---|---|
| 2026-10-01 | Taxi to client meeting | 23.80 | Travel | Business travel |
| 2026-10-05 | Client dinner, 4 people | 242.00 | Client entertainment | Meal with clients |
| 2026-10-12 | Lunch boxes for internal meeting, 8 people | 64.80 | Meeting expenses | Internal meeting food |
| 2026-10-31 | Laptop x1 (1,650.00 incl. tax) | 1,650.00 | Needs review | Equipment of 1,000.00 or more |
| ... (20 rows in total) | | | | |

Total (20 lines): 3,287.46
Needs review: laptop 1,650.00 (check with your accountant whether to capitalize or expense it)

**How to check**
- The number of lines (20) matches your data
- The total matches your own SUM in Excel
- A person decided every 'needs review' line

**Cautions**
- If you use real data, remove customer and employee names first.

---
## ACC-003 Turn rough notes into a procedure with AI touchpoints

| ID | ACC-003 |
|---|---|
| Roles | Accountant / Finance staff |
| Task | Process mapping |
| Level | Easy |
| Purpose | Turn a process that lives in your head into a procedure anyone can follow, and mark where AI helps |
| What you need | Notes on how you do the work (bullet points are fine) / Pain points |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Free plan is enough |
| Last checked | 2026-12-08 |
| Version | 1.0.0 |
| Check status | Checked in the production environment (Claude). Not yet tested in consumer apps |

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

**Form fields (Level 2)**: `work`=Process name, `memo`=How you do it now (bullet points are fine), `pain`=Pain points

**Example input**
```json
{
 "work": "Month-end close",
 "memo": "(contents of sample-data/en/monthly_close_memo.txt)",
 "pain": "Month-over-month comments take 2 hours every month, payment matching takes 3 hours. The procedure exists only in my head"
}
```

**Example output**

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

**How to check**
- No tasks were added that are not in your notes
- Times match your notes ('unknown' where missing)
- Approvals, payments and accounting decisions are marked ×

**Cautions**
- Replace internal system names and people's names with generic words before entering.

---
## ACC-004 Suggest an expense account for each line

| ID | ACC-004 |
|---|---|
| Roles | Accountant / Freelancer |
| Task | Expense categorization |
| Level | Easy |
| Purpose | Suggest an account and reason for each expense, and separate the ones that need a decision |
| What you need | Expense list (date, description, amount) / Your chart of accounts (optional) |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Free plan is enough (for more than 100 lines, a paid plan with file upload is easier) |
| Last checked | 2026-12-08 |
| Version | 1.0.0 |
| Check status | Checked in the production environment (Claude). Numbers checked automatically against the source data. Not yet tested in consumer apps. Local accounting review required before sale |

```text
You are a bookkeeper at a small business. Suggest an expense account for each line of the list below.

# Accounts to use
[PASTE HERE]
(If blank, use accounts commonly used by small businesses.)

# Output format
1. A table I can paste into Excel: Date | Description | Amount | Suggested account | Reason (max 8 words)
2. Totals by account, plus the overall line count and total amount
3. A 'needs review' list

# Rules
- Mark anything at or above [PASTE HERE], or anything you cannot judge from the description, as "Needs review" and say what should be checked.
- Do not change any amounts.
- Do not make final tax decisions. Tax rules differ by country; this is a draft for a person to check.

# Expense list
[PASTE HERE]
```

**Form fields (Level 2)**: `accounts`=Accounts your company uses (leave blank if unsure), `threshold`=Mark as 'needs review' at or above this amount, `data`=Expense list (copy from Excel and paste)

**Example input**
```json
{
 "accounts": "",
 "threshold": "1000",
 "data": "(the 20 lines of sample-data/en/expenses_2026-10.csv)"
}
```

**Example output**

(20 rows; excerpt)
| Date | Description | Amount | Suggested account | Reason |
|---|---|---|---|---|
| 2026-10-02 | Train tickets, round trip for business trip | 294.40 | Travel | Business trip |
| 2026-10-06 | Cloud accounting software, monthly fee | 32.78 | Software subscriptions | Monthly software fee |
| 2026-10-20 | Online ads, October | 550.00 | Advertising | Ad spend |
| 2026-10-23 | Stamp duty x10 | 20.00 | Taxes & duties | Duty paid |
| 2026-10-31 | Laptop x1 (1,650.00 incl. tax) | 1,650.00 | Needs review | Equipment above threshold |

Totals by account
| Account | Amount |
|---|---|
| Travel | 348.20 |
| Office supplies | 107.58 |
| Client entertainment | 274.40 |
| Software subscriptions | 32.78 |
| Postage & communication | 67.00 |
| Books & subscriptions | 30.80 |
| Meeting expenses | 78.00 |
| Bank charges | 4.40 |
| Advertising | 550.00 |
| Training | 110.00 |
| Taxes & duties | 20.00 |
| Shipping | 14.30 |
| Needs review | 1,650.00 |
Lines: 20   Total: 3,287.46

Needs review
- Laptop 1,650.00: ask your accountant whether to capitalize it as equipment or expense it under local rules

**How to check**
- Line count (20) and total (3,287.46) match your data (check with SUM)
- Totals by account add up to the overall total
- Meeting vs entertainment split matches your company's rules
- A person decided every 'needs review' line

**Cautions**
- Account names and tax treatment differ by country and company. Follow your chart of accounts and your accountant.
- Remove personal names and card numbers before pasting.

---
## ACC-005 Find the differences between the bank and the books (bank reconciliation)

| ID | ACC-005 |
|---|---|
| Roles | Accountant |
| Task | Bank reconciliation |
| Level | Medium |
| Purpose | List why the bank balance and book balance differ, and draft a reconciliation |
| What you need | Bank statement (date, description, deposit, withdrawal, balance) / Cash book (same columns) |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Free plan is enough |
| Last checked | 2026-12-08 |
| Version | 1.0.0 |
| Check status | Checked in the production environment (Claude). Numbers checked automatically against the source data. Not yet tested in consumer apps |

```text
You are doing the bank reconciliation for [PASTE HERE]. Compare the bank statement with the cash book.

# Steps
1. Show the closing bank balance, the closing book balance and the difference
2. Match line by line on amount and date, and list every item that does not match
3. Split the differences into "book needs correcting" and "timing difference (no correction)"
4. Prepare a bank reconciliation and show with formulas that the adjusted balances agree

# Output format
- Difference table: No | Date | Item | Bank | Book | Difference | Type | Suggested action
- Bank reconciliation (with formulas)

# Rules
- Do not invent transactions. If you cannot find the cause of a difference, write "cause unknown".
- If the adjusted balances do not agree, say so clearly.

# Bank statement
[PASTE HERE]

# Cash book
[PASTE HERE]
```

**Form fields (Level 2)**: `period`=Period, `bank`=Bank statement (paste), `book`=Cash book (paste)

**Example input**
```json
{
 "period": "October 2026",
 "bank": "(sample-data/en/bank_statement_2026-10.csv)",
 "book": "(sample-data/en/cash_ledger_2026-10.csv)"
}
```

**Example output**

Closing bank balance: 24,443.52   Closing book balance: 22,880.00   Difference: 1,563.52

| No | Date | Item | Bank | Book | Difference | Type | Suggested action |
|---|---|---|---|---|---|---|---|
| 1 | 10/25 | Transfer fee | -6.60 | none | -6.60 | Correct books | Record bank charge 6.60 |
| 2 | 10/28 | Receipt from Kogera Trading | +1,320.00 | none | +1,320.00 | Correct books | Confirm and record the receipt |
| 3 | 10/31 | Interest | +0.12 | none | +0.12 | Correct books | Record interest 0.12 |
| 4 | 10/15 | Midori Industries receipt | +4,180.00 | +4,810.00 | -630.00 | Correct books | Posting error; change to 4,180.00 |
| 5 | 10/31 | Payment to Shirakaba Supply | none | -880.00 | +880.00 | Timing | Confirm on November statement |

Bank reconciliation
Book balance 22,880.00 - 6.60 + 1,320.00 + 0.12 - 630.00 = 23,563.52
Bank balance 24,443.52 - 880.00 (payment not yet processed) = 23,563.52
-> Adjusted balances agree (23,563.52)

**How to check**
- Closing balances match the last row of each file
- Recalculate the adjusted balances yourself
- No 'cause unknown' items remain
- Corrections were posted only after checking the source documents

**Cautions**
- Remove account numbers and real customer names before pasting.
- The AI's matching is a draft. Post correcting entries only after checking documents.

---
## ACC-006 Pull the fields you need from an invoice

| ID | ACC-006 |
|---|---|
| Roles | Accountant |
| Task | Invoice processing |
| Level | Easy |
| Purpose | Turn invoice text into a table of fields for your accounting software or payment list |
| What you need | Invoice text (copied from PDF, or attach the image) |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Pasting text works on free plans. PDF/image upload works within each service's free limits (check the limits shown in each app) |
| Last checked | 2026-12-08 |
| Version | 1.0.0 |
| Check status | Checked in the production environment (Claude). Numbers checked automatically. Not yet tested in consumer apps |

```text
Extract the following fields from the invoice below and show them as a table.

Fields: Supplier | Invoice number | Invoice date | Due date | Tax ID | Subtotal (before tax) | Tax amount | Tax rate | Total | Bank details

# Rules
- If a field is not on the invoice, write "not shown".
- Check that subtotal + tax = total, and finish with "Calculation check: match / no match".
- Copy numbers exactly as written.

# Invoice
[PASTE HERE]
```

**Form fields (Level 2)**: `invoice`=Invoice text (copy and paste)

**Example input**
```json
{
 "invoice": "(sample-data/en/invoice_kawasemi_2026-10.txt)"
}
```

**Example output**

| Field | Value |
|---|---|
| Supplier | Kawasemi Design Inc. (fictional company) |
| Invoice number | KS-2026-1031 |
| Invoice date | October 31, 2026 |
| Due date | November 30, 2026 |
| Tax ID | 00-0000000 (fictional) |
| Subtotal (before tax) | 1,100.00 |
| Tax amount | 110.00 |
| Tax rate | 10% |
| Total | 1,210.00 |
| Bank details | Sakura Bank (fictional), Account 0000000, Kawasemi Design Inc. |

Calculation check: 1,100.00 + 110.00 = 1,210.00 -> match

**How to check**
- The total matches the invoice
- Tax ID checked against your tax authority's registry where one exists
- Due date read correctly

**Cautions**
- Before entering real invoices, check that your company allows it. Tax ID formats and invoice rules differ by country (local review required before sale).

---
## ACC-007 Write month-over-month P&L comments

| ID | ACC-007 |
|---|---|
| Roles | Accountant / Finance staff / FP&A |
| Task | Monthly reporting |
| Level | Medium |
| Purpose | Draft variance comments for a report from this month's and last month's P&L |
| What you need | P&L for two months (line items and amounts) / Known background (optional) |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Free plan is enough |
| Last checked | 2026-12-08 |
| Version | 1.0.0 |
| Check status | Checked in the production environment (Claude). Numbers checked automatically against the source data. Not yet tested in consumer apps |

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

**Form fields (Level 2)**: `months`=Months to compare, `data`=P&L data (amount per line item), `context`=Known background (optional), `reader`=Reader

**Example input**
```json
{
 "months": "September and October 2026",
 "reader": "Manager",
 "context": "(none)",
 "data": "(September and October rows of sample-data/en/monthly_pl_2026.csv)"
}
```

**Example output**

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

**How to check**
- Recalculate the changes yourself (is the % based on last month?)
- Causes come only from the background you gave
- No jargon the reader won't understand

**Cautions**
- Before entering unpublished results, remove the company name and check your company's policy.

---
## ACC-008 Write a polite email about an awkward money topic

| ID | ACC-008 |
|---|---|
| Roles | Accountant / Office administrator |
| Task | Email writing |
| Level | Easy |
| Purpose | Write payment reminders, document requests and internal requests without sounding rude |
| What you need | Recipient / What you need to say / Deadline |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Free plan is enough |
| Last checked | 2026-12-08 |
| Version | 1.0.0 |
| Check status | Checked in the production environment (Claude). Not yet tested in consumer apps |

```text
You write clear, polite business emails for an accounting team.
Write two drafts for the email below (Draft A: warm, Draft B: businesslike).

Recipient: [PASTE HERE]
Type: [PASTE HERE]
Facts: [PASTE HERE]
Deadline: [PASTE HERE]

# Rules
- Include a subject line and body. Body under 120 words.
- Do not blame the recipient; allow for the possibility that payment crossed in the mail (e.g. "If you have already paid, please disregard this email").
- Do not invent amounts or dates that are not in the facts.
```

**Form fields (Level 2)**: `to`=Recipient (no need for the real company name), `type`=Type of email, `facts`=Facts (dates, amounts, document names), `deadline`=Deadline you are asking for

**Example input**
```json
{
 "to": "the client's accounts payable contact",
 "type": "Payment reminder",
 "facts": "Payment for the invoice due October 31 (1,210.00) has not been received as of November 5",
 "deadline": "Thursday, November 12"
}
```

**Example output**

[Draft A]
Subject: Invoice due October 31 - quick check

Hello,
I hope you are well. As of November 5 we have not yet received payment of 1,210.00 for the invoice due on October 31.
Could you check the status and let us know by Thursday, November 12?
If you have already paid, please disregard this email, and thank you.

[Draft B]
Subject: Payment status - invoice due October 31 (1,210.00)

Hello,
As of November 5 we have not received payment for the invoice above. Please confirm your expected payment date by Thursday, November 12. If payment has already been made, please disregard this message.

**How to check**
- Amounts and dates match the facts you entered
- You added the recipient's name yourself before sending
- It follows your company's reminder process

**Cautions**
- Always send from your own email after checking the content.

---
## ACC-009 Turn meeting notes into an action list with owners and deadlines

| ID | ACC-009 |
|---|---|
| Roles | Accountant / Office administrator / FP&A |
| Task | Meeting minutes |
| Level | Easy |
| Purpose | Pull decisions and action items (owner, deadline) out of rough meeting notes |
| What you need | Meeting notes |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Free plan is enough |
| Last checked | 2026-12-08 |
| Version | 1.0.1 |
| Check status | Checked in the production environment (Claude). Not yet tested in consumer apps |

```text
Organize the meeting notes below.

# Output format
1. Decisions (bullets)
2. Action items table: No | Action | Owner | Deadline | Source (short quote from the notes)
3. Open items (to decide next time)
4. Next meeting date and time

# Rules
- If the notes do not give an owner or deadline, write "not set". Do not guess.
- Copy vague deadlines such as "this month" exactly as written.

# Notes
[PASTE HERE]
```

**Form fields (Level 2)**: `memo`=Meeting notes (rough is fine)

**Example input**
```json
{
 "memo": "(sample-data/en/meeting_notes_2026-11-04.txt)"
}
```

**Example output**

1. Decisions
- Build a payer-name lookup table
- Check the tax IDs of all suppliers in the master file

2. Action items
| No | Action | Owner | Deadline | Source |
|---|---|---|---|---|
| 1 | Build payer-name lookup table | Tanaka | 11/14 | "Tanaka will build a payer-name lookup table. By 11/14." |
| 2 | Check tax IDs of all suppliers | Suzuki | Within this month | "Suzuki will check the tax IDs... Within this month." |
| 3 | Ask Sales why advertising jumped | Sato (manager) | Next week's managers' meeting | "Owner: Sato, at next week's managers' meeting." |
| 4 | Think about the expense cutoff proposal | Everyone | Next meeting (11/18) | "Everyone to think about it before next meeting." |

3. Open items
- Whether to set the expense claim cutoff to the 25th

4. Next meeting: 11/18 (Wed) 10:00

**How to check**
- Owners and deadlines match the notes (nothing guessed)
- Re-read the notes from the top to catch missing actions

**Cautions**
- Do not enter notes that include sensitive HR or performance topics.

---
## ACC-010 Fact-check and recalculate an AI answer (hallucination check)

| ID | ACC-010 |
|---|---|
| Roles | Accountant / Finance staff / Auditor |
| Task | Output checking |
| Level | Medium |
| Purpose | Check every number and fact in an AI-written text against the source data |
| What you need | Source data / The AI-written text |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Free plan is enough (run it in a new chat) |
| Last checked | 2026-12-08 |
| Version | 1.0.0 |
| Check status | Checked in the production environment (Claude). Numbers checked automatically. Not yet tested in consumer apps |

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

**Form fields (Level 2)**: `source`=Source data (the correct information), `output`=AI answer to check

**Example input**
```json
{
 "source": "Revenue Sep 88,000.00 / Oct 93,500.00; Operating profit Sep 5,100.00 / Oct 495.00",
 "output": "October revenue was 93,500.00, up 7.2% on the previous month. Operating profit fell by about 4,600, mainly because payroll increased."
}
```

**Example output**

| No | Statement | Value in source | Recalculation | Verdict |
|---|---|---|---|---|
| 1 | Revenue 93,500.00 | 93,500.00 | - | correct |
| 2 | Up 7.2% | Up 6.25% | (93,500.00-88,000.00)/88,000.00 | wrong |
| 3 | Operating profit fell about 4,600 | Fell 4,605.00 | 5,100.00-495.00 | correct (rounded) |
| 4 | Mainly because payroll increased | No payroll data | - | cannot be confirmed from source |

What needs fixing
- The growth rate is 6.25%, not 7.2%
- The cause of the profit drop cannot be stated from this data. Check line-item data before giving a cause

**How to check**
- Recalculate every 'wrong' item yourself
- Delete or add evidence for every 'cannot be confirmed' statement

**Cautions**
- This check is also done by AI. A person must make the final check against the source data.

---
