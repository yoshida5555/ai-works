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
## ACC-011 Turn a contract into a key terms table (payment, renewal, termination)

| ID | ACC-011 |
|---|---|
| Roles | Accountant / Finance staff |
| Task | Contract reading |
| Level | Medium |
| Purpose | Pull only the money and deadline terms out of a long contract, with article numbers and exact quotes, so nothing is missed |
| What you need | Contract text / Your side of the contract (e.g. Client / Provider) |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Pasting text works on free plans. Long contracts (roughly 20+ pages) may exceed free-plan input limits, so paste them a few articles at a time |
| Last checked | 2026-12-09 |
| Version | 1.0.0 |
| Check status | Example output written by the producer (Claude). Numbers checked automatically against the sample data. Not yet tested in consumer apps |

```text
You are an assistant helping an accountant. Read the contract below and list, as a table, the terms that accounting needs to track. We are the "[PASTE HERE]" in the contract.

# Table columns
Item | Term (short) | Article | Exact quote from the contract

# Items to always check
Fees | Extra fees | Payment terms (invoice date, due date, who pays transfer fees) | Term | Auto-renewal and conditions | Deadline to give notice to stop renewal | Termination | Late-payment interest | Liability cap | Confidentiality period | Subcontracting

# Especially want to know
[PASTE HERE]

# Rules
- If an item is not in the contract, write "not stated". Do not guess.
- If you calculated a date or amount yourself, mark it "(calculated)" and show the formula.
- Quote the contract word for word.
- After the table, list "Items not stated" and "Points to check with legal or an expert". Do not judge legal validity.

# Contract
[PASTE HERE]
```

**Form fields (Level 2)**: `party`=Your side of the contract (as the contract names it), `focus`=Anything you especially want to know (optional), `contract`=Contract text (hide company and personal names before pasting)

**Example input**
```json
{
 "party": "Client (the party buying the service)",
 "focus": "Deadline to stop auto-renewal",
 "contract": "(sample-data/en/service_agreement_shirasagi.txt)"
}
```

**Example output**

| Item | Term | Article | Quote |
|---|---|---|---|
| Fees | 2,200.00 per month, excluding sales tax; tax paid in addition | Art. 3(1) | "The fee is 2,200.00 per month, excluding sales tax." |
| Extra fees | 80.00 per hour, excluding tax, for hours over 20 in a month | Art. 3(2) | "If work on the Services exceeds 20 hours in a month, the Client pays an additional 80.00 per hour, excluding tax, for the excess hours." |
| Payment terms | Invoiced at month end; paid by the last day of the following month. We (Client) pay transfer fees | Art. 4 | "...paid by bank transfer...by the last day of the following month. The Client bears transfer fees." |
| Term | April 1, 2026 to March 31, 2027 | Art. 5 | "This agreement runs from April 1, 2026 to March 31, 2027." |
| Auto-renewal | Yes. Renews for 1 year at a time on the same terms unless written notice is given | Art. 5 | "Unless either party gives written notice at least 3 months before the end of the term, it renews automatically for another 1 year" |
| Deadline to stop renewal | By December 31, 2026 (calculated: 3 months before March 31, 2027) | Art. 5 | Same as above |
| Termination | Client may terminate with 60 days' written notice. Termination by the Provider: not stated | Art. 8 | "The Client may terminate this agreement by giving the Provider written notice at least 60 days in advance." |
| Late-payment interest | 14.6% per year | Art. 6 | "late-payment interest at 14.6% per year" |
| Liability cap | Total fees paid in the 6 months before the month of the damage; no cap for willful misconduct or gross negligence. (calculated: 2,200.00 x 6 months = 13,200.00, if there were no extra fees) | Art. 10 | "capped at the total fees the Client paid the Provider in the 6 months before the month in which the damage occurred" |
| Confidentiality period | 3 years after the agreement ends | Art. 9 | "This obligation survives for 3 years after the agreement ends." |
| Subcontracting | Needs the Client's prior written consent | Art. 7 | "only with the Client's prior written consent" |

Items not stated
- How fees can be changed
- Termination by the Provider
- Governing law and court for disputes

Points to check with legal or an expert
- How "at least 3 months before" is counted (is December 31, 2026 right?)
- Whether the liability cap includes tax and extra fees

**How to check**
- Each amount, date and rate in the table matches the quoted text
- You recalculated every "(calculated)" item yourself
- You searched the contract for each "not stated" item to confirm it really is missing
- Deadlines such as the renewal notice date are in your team calendar

**Cautions**
- Before entering a real contract, check your company's AI policy and the contract's confidentiality clause. If not allowed, practice on a copy with names and amounts hidden.
- AI cannot judge whether a contract is valid or favorable. Contract law differs by country; legal judgment belongs to your legal team or a qualified lawyer.

---
## ACC-012 Describe the total you need and get Excel formulas plus a way to check them

| ID | ACC-012 |
|---|---|
| Roles | Accountant |
| Task | Spreadsheet formulas |
| Level | Easy |
| Purpose | Get working formulas without knowing functions, just by describing the totals you need, plus a way to confirm the answers are right |
| What you need | How your table is laid out (column names and contents) / What you want to total or count |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Works on free plans (you share only the column layout, not the data) |
| Last checked | 2026-12-09 |
| Version | 1.0.0 |
| Check status | Example output written by the producer (Claude). Numbers checked automatically against the sample data. Not yet tested in consumer apps |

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

**Form fields (Level 2)**: `app`=Spreadsheet app, `columns`=Table layout (column letters, headings, row range), `goal`=What you want to calculate (bullet points)

**Example input**
```json
{
 "app": "Excel (Microsoft 365)",
 "columns": "Column A Date, Column B Description, Column C Amount (incl. tax), Column D Account. Headings in row 1, data in rows 2-21 (sample-data/en/expenses_2026-10_answer.csv)",
 "goal": "- Total amount\n- Total for Travel\n- Number of entries\n- Number of entries of 100.00 or more"
}
```

**Example output**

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

**How to check**
- The formula result matches the filter + status-bar sum
- Ranges (such as C2:C21) reach the last row of data
- The condition text (account name) matches the table exactly

**Cautions**
- You don't need to paste real amounts or names; the column layout is enough for the AI to write formulas.
- The "value you should see" column is for the course sample data. In your own sheet, check with filters and the status-bar sum.

---
## ACC-013 Clean up bank statement descriptions and match them to customer names

| ID | ACC-013 |
|---|---|
| Roles | Accountant |
| Task | Data cleanup |
| Level | Medium |
| Purpose | Turn abbreviated, inconsistent bank descriptions into your official customer and supplier names so you can total and match them |
| What you need | Bank statement (CSV contents) / List of customers and suppliers (official names) |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Works on free plans (up to about 100 rows; paste larger statements in parts) |
| Last checked | 2026-12-09 |
| Version | 1.0.0 |
| Check status | Example output written by the producer (Claude). Numbers checked automatically against the sample data. Not yet tested in consumer apps |

```text
Clean up the descriptions in the bank statement below and match each one to an official name from the list.

# Output table
Date | Original description | Cleaned description | Counterparty (official name from the list) | Deposit | Withdrawal | Confidence (high / medium / low)

# Rules
- Make descriptions easy to read: normal capitalization, no codes or truncation marks.
- If the counterparty is not in the list, leave that column blank and write only what the description shows (rent, payroll, etc.).
- If two or more names in the list look similar, set confidence to medium or lower and show both candidates.
- Do not change any amount. Leave out the "Opening balance" row and use it for the check.
- After the table, calculate "Check: opening balance + total deposits - total withdrawals = balance on the last row" and write match / no match.

# Customer and supplier list
[PASTE HERE]

# Bank statement
[PASTE HERE]
```

**Form fields (Level 2)**: `partners`=Customer and supplier list (one official name per line), `statement`=Bank statement (paste the CSV contents; remove account numbers)

**Example input**
```json
{
 "partners": "Aozora Trading Co.\nMidori Industries Ltd.\nYamanami Store\nKogera Trading Co.\nKogera Industries Ltd.",
 "statement": "(sample-data/en/bank_statement_2026-10.csv)"
}
```

**Example output**

| Date | Original description | Cleaned description | Counterparty | Deposit | Withdrawal | Confidence |
|---|---|---|---|---|---|---|
| 2026-10-05 | TRANSFER AOZORA TRADING | Transfer from Aozora Trading | Aozora Trading Co. | 5,500.00 |  | High |
| 2026-10-10 | DIRECT DEBIT RENT | Direct debit: rent | (not in list: rent) |  | 3,300.00 | High |
| 2026-10-15 | TRANSFER MIDORI INDUSTRIES | Transfer from Midori Industries | Midori Industries Ltd. | 4,180.00 |  | High |
| 2026-10-20 | PAYROLL | Payroll | (not in list: payroll) |  | 12,500.00 | High |
| 2026-10-25 | TRANSFER YAMANAMI STORE | Transfer to Yamanami Store | Yamanami Store |  | 2,750.00 | High |
| 2026-10-25 | TRANSFER FEE | Bank transfer fee | (not in list: bank fee) |  | 6.60 | High |
| 2026-10-28 | TRANSFER KOGERA TRADING | Transfer from Kogera Trading | Kogera Trading Co. (candidate: Kogera Industries Ltd.) | 1,320.00 |  | Medium |
| 2026-10-31 | INTEREST | Interest received | (not in list: interest) | 0.12 |  | High |

Check: opening balance 32,000.00 + total deposits 11,000.12 - total withdrawals 18,556.60 = 24,443.52 -> matches the last row

Points to confirm
- The 10/28 deposit says "Trading", so Kogera Trading Co. is likely, but confirm against the invoice amount.

**How to check**
- The check says "match" and you confirmed it with a calculator
- Row count equals the original statement (excluding the opening balance)
- Medium and low confidence rows were checked against invoices or expected receipts
- No amount changed (compare side by side with the original CSV)

**Cautions**
- Remove account numbers and personal names (such as payroll recipients) before pasting.
- Even when the AI picks a counterparty, a person confirms the match against the invoice.

---
## ACC-014 Draft a journal entry and the points to check from an invoice

| ID | ACC-014 |
|---|---|
| Roles | Accountant |
| Task | Journal entry draft |
| Level | Medium |
| Purpose | Get a draft journal entry from an invoice plus a list of the account and timing questions to settle, so decisions take less preparation |
| What you need | Invoice text / How your company records sales tax / VAT / Accounts your company commonly uses |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Works on free plans |
| Last checked | 2026-12-09 |
| Version | 1.0.0 |
| Check status | Example output written by the producer (Claude). Numbers checked automatically against the sample data. Not yet tested in consumer apps |

```text
You are an assistant helping an accountant. As the company that received the invoice below, draft a journal entry. The final decision will be made by me, my manager and our accountant.

# Assumptions
- Tax recording: [PASTE HERE]
- Common accounts: [PASTE HERE]

# Output
1. Draft entry table: Date | Debit account | Debit | Credit account | Credit | Memo
2. Check: do total debits, total credits and the invoice total match?
3. Points to check: account choice, posting date, expense vs. asset, tax treatment, etc. For each, write why it is unclear and who to ask about what

# Rules
- Use only the amounts on the invoice.
- If more than one account could apply, list the candidates and mark "to confirm".
- If you mention a tax rule or standard, add "check the current version".

# Invoice
[PASTE HERE]
```

**Form fields (Level 2)**: `method`=How you record sales tax / VAT, `accounts`=Accounts you commonly use (optional), `invoice`=Invoice text (copy and paste)

**Example input**
```json
{
 "method": "Sales tax recorded separately (input tax)",
 "accounts": "Outsourcing, Advertising, Accounts payable, Input tax",
 "invoice": "(sample-data/en/invoice_kawasemi_2026-10.txt)"
}
```

**Example output**

1. Draft entry
| Date | Debit account | Debit | Credit account | Credit | Memo |
|---|---|---|---|---|---|
| 2026-10-31 | Outsourcing (to confirm) | 800.00 | Accounts payable | 1,210.00 | Kawasemi Design, product packaging design |
| 2026-10-31 | Advertising | 300.00 |  |  | Kawasemi Design, promotional flyers x2 |
| 2026-10-31 | Input tax | 110.00 |  |  | 10% |

2. Check
Total debits 800.00 + 300.00 + 110.00 = 1,210.00 / total credits 1,210.00 / invoice total 1,210.00 -> match

3. Points to check
- Packaging design: outsourcing or advertising, or capitalize as an asset? If your chart of accounts doesn't say, ask your manager
- Posting date: invoice date (10/31) or delivery date? Check the delivery note
- Input tax: can this tax be reclaimed in your country? If not, include it in the expense. Ask your accountant
- Due date 2026-11-30: add to the payment schedule

**How to check**
- Total debits, total credits and the invoice total all match
- No amount differs from the invoice
- For each "to confirm" point, you decided whether company rules, your manager or your accountant will settle it

**Cautions**
- A person makes the final decision and posts the entry. Do not enter the AI's draft into your accounting software as is.
- Accounts and tax treatment differ by country and company. The English edition of this lesson will not be sold until reviewed by a qualified local expert.

---
## ACC-015 Build KPI candidates and formulas from your monthly P&L

| ID | ACC-015 |
|---|---|
| Roles | Accountant / Finance staff |
| Task | KPI design |
| Level | Medium |
| Purpose | From monthly P&L data, list the indicators (KPIs) worth tracking each month, with Excel formulas and the latest values |
| What you need | Monthly P&L data (CSV) / Your industry and why you look at the numbers |
| Works with | ChatGPT / Claude / Gemini |
| Plan needed | Works on free plans |
| Last checked | 2026-12-09 |
| Version | 1.0.0 |
| Check status | Example output written by the producer (Claude). Numbers checked automatically against the sample data. Not yet tested in consumer apps |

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

**Form fields (Level 2)**: `business`=Industry and why you look at the numbers, `data`=Monthly P&L data (CSV contents, including the heading row)

**Example input**
```json
{
 "business": "Wholesale of household goods (fictional company). Want to know quickly why profit fell in October",
 "data": "(sample-data/en/monthly_pl_2026.csv. Pasted at A1, September is row 7 and October is row 8)"
}
```

**Example output**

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

**How to check**
- You recalculated each KPI with the Excel formula and got the same value
- Cell references (such as B8) match the rows and columns in your sheet
- "What the data shows" contains no causes that aren't in the data

**Cautions**
- These KPIs are a starting point. Agree on the final set with your manager to fit company goals and industry practice.

---
