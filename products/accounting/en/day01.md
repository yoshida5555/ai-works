# Day 1｜What AI can and cannot do in accounting work

- Version: 1.0.0（2026-12-08） / Time: 10min / Free
- Expert review: Pending (must be checked by a qualified reviewer before release)

## 1. The problem this solves
Everyone talks about generative AI, but you don't know which of your accounting tasks it should be used for, and which it shouldn't.

## 2. Before / After
- **Before**: You feel AI could help, but can't decide what to try first, so you don't use it at all. You also worry you might use it in a risky way.
- **After**: You have a table that sorts your tasks into 'AI drafts it / AI only assists / a human does it', and you've picked one task to try tomorrow.

## 3. What you'll make
Your 'AI task sorting table' (about 10 tasks) and one task to try first

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini

## 5. Plan needed
Can be completed on a free plan. Paid plans (for example Claude Pro, USD 20 per month as listed in August 2026) are not needed.

## Key terms
- **Generative AI**: AI that writes text and tables for you, such as ChatGPT, Claude and Gemini.
- **Prompt**: The message you write to ask the AI for something.
- **Hallucination**: When AI writes something that sounds right but is wrong. That's why a person must check.

## Key points
- AI is good at: first drafts, summaries, organizing tables, rephrasing explanations, structuring procedures
- AI is weak at: up-to-date laws and tax rules, guaranteed-correct math, judging your company's internal situation
- Never hand to AI: executing payments, approvals, final accounting and tax decisions (these are human jobs)

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Open the sample task list** — Download my_tasks_list.txt from "Sample files" in the web app (to use your own tasks, write task names only, one per line).
5. **Build prompt ACC-001 with the form** — Open ACC-001 in the web app, paste the list into "Your tasks", choose "Your role" and click "Build prompt". In the PDF, copy the prompt below and replace [PASTE HERE].
6. **Paste into the AI and send** — Follow the common steps "Paste and send".
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
7. **Paste the table into your notes or Excel** — Select and copy the AI's table, then paste it into Excel.
8. **Check it with the checklist** — Go through the checklist below and change any grouping that doesn't fit your company.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-001）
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

## 8. Practice data
- `sample-data/en/my_tasks_list.txt`

## 9. Example output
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

## 10. Output checklist
- [ ] Executing payments, approvals and accounting decisions are in 'C: a human does it'
- [ ] The 'must NOT give' column includes personal data, bank account numbers and unpublished results
- [ ] The reasons fit how your company actually works (the AI doesn't know your rules)
- [ ] The first task to try repeats every month and is easy to check

## 11. Common mistakes and fixes
- **You sent real customer names or amounts** → You can't unsend it. From now on, enter task names only, and report it if your company requires. Also check each service's setting for not using chats for training.
- **Every task came back as A** → Send: "Please put any task that involves approval or judgment in group C."
- **You got paragraphs instead of a table** → Send: "Please give me that as a table."
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Turn the table into next week's trial plan
```text
For the group A tasks in the table above, make a plan to try one per day next week. For each task, give the day, the sample to use, and how I'll judge success (time or accuracy) in a table.
```
### Draft team rules for using AI
```text
Based on the 'must NOT give' column above, draft AI usage rules for our accounting team in 10 bullet points or fewer. Write it as a draft for my manager to decide on.
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d01.mp4`
- Short video: `video-factory/renders/en/short-d01.mp4`

## 14. Quick quiz
1. Which task should a human do instead of AI?
   - (a) Drafting month-over-month comments
   - (b) Executing a supplier payment
   - (c) Organizing meeting notes
2. Which information must you NOT enter into AI?
   - (a) The task name 'checking expense claims'
   - (b) A supplier's bank account number
   - (c) Fictional sample data
3. What is a hallucination?
   - (a) When AI writes something wrong that sounds right
   - (b) When AI answers slowly
   - (c) The name of an AI price plan

<details><summary>Answers</summary>

1. (b) Payments are costly to get wrong and hard to undo, so a person does them.
2. (b) Confidential data such as bank details never goes into external services.
3. (a) That's why a person always checks AI answers.

</details>

## Sources
- [PCA調査（Web担当者Forum記事）経理・総務の生成AI活用](https://webtan.impress.co.jp/n/2025/04/10/48942)（2026-12-08）
- [生成AI主要サービスの料金（Business Insider Japan 2026-08-13）](https://www.businessinsider.jp/article/2608-how-much-did-major-generative-ai-service-fees/)（2026-12-08）

*All company names and data are fictional.*
