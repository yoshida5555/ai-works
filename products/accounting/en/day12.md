# Day 12｜Business emails (draft 3 emails: a payment reminder, an invoice reissue request and an internal request)

- Version: 1.0.0（2026-12-21） / Time: 10min / Paid
- Expert review: Not required (no accounting, tax or audit judgments)

## 1. The problem this solves
Awkward emails, such as payment reminders or reissue requests, take 20 to 30 minutes each because you keep second-guessing the wording.

## 2. Before / After
- **Before**: You reuse phrases from old emails, retype the amounts and dates by hand, and ask your manager to check the wording.
- **After**: Enter the facts and the deadline, and you get a warm draft and a businesslike draft. You only check the facts, names and company rules, then send.

## 3. What you'll make
3 unsent draft emails (a payment check, an invoice reissue request and an internal request for documents; a person sends them)

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / Your usual email app

## 5. Plan needed
Can be completed on a free plan.

## Key terms
- **Payment reminder**: Asking again for a payment or document that is past due. The first one is written gently.
- **Crossed in the mail**: They have already paid, but you have not seen it yet. Add "If you have already paid, please disregard this email".
- **Draft**: An email not yet sent. Save the AI's text as a draft and send it yourself after checking.

## Key points
- Write the facts (dates, amounts, document names) yourself, accurately
- Check every amount, date and document number in the AI's text against the facts you entered
- Add the names and signature and send it yourself, following your company's reminder rules

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Email 1: in ACC-008, click "Fill in all examples"** — This is the payment reminder example. The facts are "Payment for the invoice due October 31 (1,210.00) has not been received as of November 5" and the deadline is "Thursday, November 12". Build the prompt and send it to the AI.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
5. **Email 2: invoice reissue request** — Look at invoice_kawasemi_2026-10.txt, change the type, and enter the facts "We have lost the original of invoice KS-2026-1031 (total 1,210.00, due November 30) and would like it reissued" and the deadline "Friday, November 20".
6. **Email 3: internal request for documents** — For the line "2026-10-05 Client dinner, 4 people, 242.00" in the expense list, set the recipient to the sales team member, enter the facts "Please submit the original receipt and a note of the client names and number of attendees" and the deadline "Friday, November 6".
7. **Check amounts, dates, weekdays and numbers** — Check that they match the facts you entered and that no new numbers were added.
8. **Choose a draft, add names and signature, and save it** — Check your company's reminder rules, then send it yourself from your own email app.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-008）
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

## 8. Practice data
- `sample-data/en/invoice_kawasemi_2026-10.txt`
- `sample-data/en/expenses_2026-10.csv`

## 9. Example output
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

## 10. Output checklist
- [ ] Email 1: 1,210.00 and Thursday, November 12 match the facts
- [ ] Email 2: KS-2026-1031, 1,210.00 and Friday, November 20 match the invoice
- [ ] Email 3: October 5, 4 people and 242.00 match the expense list
- [ ] No amounts, dates or conditions were added
- [ ] Add names and signature yourself and send it yourself

## 11. Common mistakes and fixes
- **The AI wrote conditions you did not enter, such as "we will charge late interest"** → Send: "Rewrite the email using only the facts I gave. Do not mention interest, legal action or any other condition that is not in the facts."
- **The email sounds as if it is blaming the recipient** → Send: "This is the first reminder, so use a gentle tone that allows for the payment having crossed in the mail. Do not use words like 'urgent' or 'repeatedly'."
- **The weekday of the deadline is wrong (for example, Friday, November 12)** → Check the calendar and send: "The deadline is Thursday, November 12. Correct the date and weekday exactly as I entered them." Always check dates and weekdays yourself too.
- **The email is long and the request is hard to find** → Send: "State the request (what and by when) in the first sentence and keep the body under 80 words."
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Write a second reminder when there is no reply after the deadline
```text
I sent Email 1 (Draft A), but there has been no reply after the deadline. Write a second reminder. Mention the date and content of the first email and keep allowing for the possibility that payment crossed in the mail. Make the request slightly clearer than the first one, and do not add interest, legal action or any other condition I have not written.
```
### Build a set of email templates for your company
```text
Based on these 3 emails, create fill-in templates using brackets ([Recipient], [Date], [Amount], [Document], [Deadline]). Write one subject line and body for each type, and end with a 3-line pre-send checklist (amounts, dates, recipient, company rules).
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d12.mp4`
- Short video: short-d12 (not yet produced)

## 14. Quick quiz
1. When the AI drafts a reminder email, what do you do with amounts and dates?
   - (a) Let the AI guess them
   - (b) Enter them yourself and check them against the AI's text
   - (c) Leave them blank because you can ask the recipient later
2. What matters most in a first payment reminder?
   - (a) Point out the delay firmly
   - (b) State the facts and deadline clearly while allowing for a crossed payment
   - (c) Always include the late interest amount
3. What is the right way to send the AI's text?
   - (a) Have it sent straight from the AI screen
   - (b) Save it as a draft, check the facts, recipient and company rules, then send it yourself
   - (c) Forward it to your manager to send

<details><summary>Answers</summary>

1. (b) The AI can make up numbers that are not in the facts. Enter the facts yourself and check each amount, date and document number in the text it returns.
2. (b) The payment may already have been made. State the facts and deadline, and add "If you have already paid, please disregard this email". Conditions such as interest are added by a person only when company rules set them.
3. (b) Always send from your own email app after checking the content. Follow your company's rules on who sends reminders and when.

</details>


*All company names and data are fictional.*
