# Day 13｜Meeting minutes and action items (turn meeting notes into a list with owners and deadlines)

- Version: 1.0.0（2026-12-22） / Time: 10min / Paid
- Expert review: Not required (no accounting, tax or audit judgments)

## 1. The problem this solves
Meeting notes stay as rough scribbles, and later nobody is sure who does what by when.

## 2. Before / After
- **Before**: You reread the notes, write up the minutes and pick out each action by hand. You notice a missed one at the next meeting.
- **After**: Paste the notes and get decisions, actions and open items separated. You only check them against the notes and settle vague deadlines.

## 3. What you'll make
An action list with owners and deadlines (4 items, checked against the notes, with vague deadlines flagged)

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / A calendar (to check the weekday of each deadline)

## 5. Plan needed
Can be completed on a free plan.

## Key terms
- **Action item**: A task agreed in a meeting. It can only start once it has an action, an owner and a deadline.
- **Decision**: Something the meeting agreed to do. A proposal alone is not a decision.
- **Open item**: Something discussed but not yet decided. It is settled at the next meeting.

## Key points
- If the notes give no owner or deadline, leave "not set" and do not let the AI guess
- Have the AI quote the notes for every action, and compare the two
- Ask the owner about vague deadlines such as "this month", and enter the date yourself

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Paste the meeting notes into ACC-009 and send** — Open meeting_notes_2026-11-04.txt and paste all of it into "Meeting notes". Build the prompt and send it to the AI.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
5. **Count the actions** — Read the notes from the top and mark each action. There are 4: Tanaka, Suzuki, Sato and everyone. Check that the AI's table also has 4.
6. **Check owners and deadlines against the notes** — Check that each quote under "Source" really is in the notes, and that the owner and deadline match, row by row.
7. **Check that decisions and open items are separated** — Setting the expense claim cutoff to the 25th is still a proposal. It belongs under open items.
8. **Flag deadlines to confirm and ask the owners** — "Within this month" and "next week's managers' meeting" have no date, and 11/14 is a Saturday. Mark these 3 "to confirm", ask each owner for a date and update the list.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-009）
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

## 8. Practice data
- `sample-data/en/meeting_notes_2026-11-04.txt`

## 9. Example output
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

## 10. Output checklist
- [ ] There are 4 actions, the same number as in the notes
- [ ] Owners and deadlines match the notes, with nothing guessed
- [ ] The proposal for the 25th is under open items
- [ ] 11/14, this month and next week's meeting are marked "to confirm"
- [ ] The next meeting is 11/18 (Wed) 10:00

## 11. Common mistakes and fixes
- **"Within this month" was changed to "11/30"** → Send: "Write deadlines exactly as they appear in the notes. Do not convert them to dates." Enter a date yourself after checking with the owner.
- **The proposal to set the cutoff to the 25th was listed as a decision** → Send: "Anything described as a 'proposal' or something to 'think about' is not a decision. Put it under open items."
- **"Everyone to think about it" is missing from the actions** → Send: "Include actions whose owner is 'everyone'. Go through the notes line by line from the top and check for anything missing."
- **Tasks or owners that are not in the notes were added** → Send: "Delete any row that you cannot support with a quote from the notes." Check yourself that each quote is in the notes.
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Draft an email sharing the list with attendees
```text
Based on the action list above, draft an email to all attendees. State the purpose in the first sentence, list the actions with one line per owner, and end with the date and time of the next meeting. Where a deadline is not a date, add "(please reply with a date)" and do not guess one.
```
### Draft the agenda for the next meeting
```text
Based on the action list and open items above, draft an agenda for the next meeting. Use a table with these columns: No | Topic | Type (action update or decision) | Speaker | What to confirm in the meeting. Do not add topics that are not in the notes, and write "not set" where the speaker is unknown.
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d13.mp4`
- Short video: short-d13 (not yet produced)

## 14. Quick quiz
1. The notes give no deadline for an action. What goes in the table?
   - (a) Let the AI pick a reasonable date
   - (b) Write "not set" and check with the owner
   - (c) Leave the action out of the list
2. Where does "Proposal to set the expense claim cutoff to the 25th. Everyone to think about it" go?
   - (a) Setting the cutoff is a decision
   - (b) Whether to set the cutoff is an open item, and thinking about it is an action
   - (c) Nowhere, because it is only a proposal
3. How do you find actions missing from the AI's list?
   - (a) Just ask the AI "Is anything missing?"
   - (b) Read the notes from the top and compare the number of actions and the quotes with the table
   - (c) If the table looks tidy, it is fine

<details><summary>Answers</summary>

1. (b) A guessed date becomes a deadline that nobody agreed to. Leave "not set", check with the owner, and then enter the date yourself.
2. (b) The cutoff is not agreed yet, so it is an open item. Thinking about it before the next meeting is an action. One topic can appear in two places.
3. (b) Even a tidy table can be missing an item. Counting the actions yourself and finding each quote in the notes is the reliable way.

</details>


*All company names and data are fictional.*
