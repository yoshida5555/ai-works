# Day 14｜Summarizing financial documents (one page with sources, and spotting numbers that don't match)

- Version: 1.0.0（2026-12-23） / Time: 12min / Paid
- Expert review: Pending (must be checked by a qualified reviewer before release)

## 1. The problem this solves
Financial reports are long, so finding the main points takes time. You also worry whether the numbers in a summary are right.

## 2. Before / After
- **Before**: You read the report from the start, underline it and copy out the main points. Mismatches between text and tables are easy to miss.
- **After**: Paste the report and get a one-page summary showing where each number comes from, plus a list of mismatches. You only check it against the report and ask the author.

## 3. What you'll make
One-page summary (numbers checked against the report, with 1 mismatch flagged)

## 4. AI tools needed
Any one of ChatGPT, Claude or Gemini / A calculator (to check growth rates)

## 5. Plan needed
Can be completed on a free plan.

## Key terms
- **Same period last year**: The same months one year earlier. A first half is compared with last year's first half.
- **Gross margin**: The share of revenue left after subtracting the cost of the goods sold.
- **Progress rate**: How much of the full-year plan has been reached so far, as a percentage.

## Key points
- Say who will read it and why, so the length and content fit
- Have the AI show where each number is, and compare it with the report
- Recalculate growth rates in the text from the numbers in the table

## 6. Step-by-step for beginners
1. **Open a web browser on your computer (Chrome, Edge, Safari, etc.)** — A phone works too, but tables are easier to read on a computer.
2. **Open the AI service you will use** — ChatGPT: chatgpt.com / Claude: claude.ai / Gemini: gemini.google.com. If you have no account, click "Sign up" or "Start for free" (the free plan is enough).
3. **Start a new chat** — Click "New chat" (pencil or + icon) at the top left, so earlier conversations do not affect the answer.
4. **Paste the report into ACC-021 and send** — Paste all of half_year_report_2026.txt into "Text of the financial report". For the reader, enter "My manager, 3 minutes before a meeting", then send it to the AI.
    - How to paste and send (common steps)
        1. **Click the "Copy" button below to copy the prompt** — In the web app use the Copy button. In the PDF, select all text in the box and press Ctrl+C (Cmd+C on Mac).
        2. **Click the AI's message box and paste** — Click the box at the bottom of the screen and press Ctrl+V (Cmd+V on Mac).
        3. **Replace [PASTE HERE] with your data** — For practice, paste the contents of the sample file.
        4. **Click the send button (the up arrow)** — Enter sometimes just adds a new line, so clicking the button is safest.
5. **Compare the key figures with the report** — Check that revenue of 501,500.00 and operating profit of 25,200.00 match the table in Section 2.
6. **Recalculate the growth rate** — For operating profit, 2,300.00 / 22,900.00 is about 10.04%. The text in Section 1 says "about 12%", so they don't match.
7. **Flag the mismatch and ask the author** — Neither you nor the AI can decide which is right. Mark it "to confirm" and ask the author of the report.
8. **Look for anything that was added** — The report does not say why advertising increased. If the summary gives a reason, it is the AI's guess, so delete it.

> AI services change their screens without notice. If a button has a different name or place, look for a button with the same meaning (checked 2026-12-08).
> **Never enter**: Do not enter real customer names, personal names, bank account numbers or unpublished results. Always practice with the fictional sample data, and check your company's AI policy before using AI on real work.

## 7. Ready-to-paste prompt（ACC-021）
```text
Summarize the financial report below on one page.

# Reader and purpose
[PASTE HERE]

# Output
1. In short (3 lines at most)
2. Key figures table: Item | This period | Comparison period | Change (rate) | Where in the report (section number)
3. Good points and concerns (with section numbers)
4. Mismatches: places where the text and the tables disagree (show the calculation)
5. What the report does not say
6. Questions for the author (up to 3)

# Rules
- Copy numbers exactly as in the report; do not round them. Mark any number you calculated yourself with "(calc.)".
- Recalculate every growth rate stated in the text from the table. If they differ, show both and do not decide which is right.
- Don't add reasons or forecasts that are not in the report. Write "not stated" for anything missing.
- Don't judge whether the accounting is correct or whether to invest or lend.

# Financial report
[PASTE HERE]
```

## 8. Practice data
- `sample-data/en/half_year_report_2026.txt`

## 9. Example output
1. In short
- Revenue and operating profit were both higher than in the same half last year.
- Gross margin fell from 40.40% to 40.00%.
- Two suppliers have proposed price increases; the effect on profit is still being calculated.

2. Key figures (USD)
| Item | This half | Same half last year | Change (rate) | Where |
|---|---|---|---|---|
| Revenue | 501,500.00 | 475,000.00 | +26,500.00 (calc. +5.58%) | Section 2 |
| Gross profit | 200,600.00 | 191,900.00 | +8,700.00 (calc. +4.53%) | Section 2 |
| Total SG&A | 175,400.00 | 169,000.00 | +6,400.00 (calc. +3.79%) | Section 2 |
| Operating profit | 25,200.00 | 22,900.00 | +2,300.00 (calc. +10.04%) | Section 2 |

3. Good points and concerns
- Good: operating profit has reached 50.40% of the full-year plan of 50,000.00 (Section 5)
- Concern: payroll rose from 108,500.00 to 112,400.00 because of pay raises (Section 3)
- Concern: price increases proposed by two suppliers (Section 6)

4. Mismatches
| What | Text | Calculated from the table |
|---|---|---|
| Operating profit growth | about 12% (Section 1) | 2,300.00 / 22,900.00 = 10.04% (Section 2) |

5. What the report does not say
- The effect of the price increases on profit (only "still being calculated")
- Why advertising increased

6. Questions for the author
- Which is right for operating profit growth, about 12% or 10.04%?
- When will the effect of the price increases be known?
- Why did advertising increase?

## 10. Output checklist
- [ ] Revenue 501,500.00 and operating profit 25,200.00 match the report
- [ ] Operating profit growth recalculated (10.04%)
- [ ] "About 12%" in the text is marked "to confirm"
- [ ] The effect of price increases is still "being calculated"
- [ ] No reasons or forecasts were added

## 11. Common mistakes and fixes
- **The summary just says "operating profit rose about 12%" and does not mention the mismatch** → Send: "Recalculate the growth rates in the text from the table in Section 2. Where they differ, show both numbers."
- **Numbers were rounded, such as "about 500,000"** → Send: "Do not round numbers. Write them exactly as in the report."
- **A reason that is not in the report was added, such as "the ads worked"** → Send: "Delete any sentence for which you cannot give a section number."
- **The report is too long and only part of it was read** → Paste it section by section, then send: "Combine the sections so far into one page." Check that every section number appears.
- **The answer stopped halfway** → Type "Please continue" and send.
- **The answer looks wrong or you want to start over** → Click "New chat" and paste the prompt again. Losing the old chat is fine.
- **The table looks broken** → Send: "Please output the table again as tab-separated text I can paste into Excel."

## 12. Advanced prompts
### Rewrite it for a different reader
```text
Rewrite the summary above for sales staff who don't know accounting. Add a short explanation to each technical term and do not change any numbers. Mark numbers that have a mismatch as "being confirmed".
```
### Draft an email to the author
```text
Based on the "Mismatches" and "Questions" above, draft an email to the author of the report. Say which number in which section you mean, and keep it polite without assuming the author made a mistake.
```

## 13. Videos
- Explainer video: `video-factory/renders/en/explainer-d14.mp4`
- Short video: short-d14 (not yet produced)

## 14. Quick quiz
1. The text says "about 12% growth", but the table gives 10.04%. What goes in the summary?
   - (a) 12%, because the text says so
   - (b) Both numbers, and you ask the author
   - (c) 10.04%, without telling anyone
2. The AI's summary says "advertising worked and revenue grew". What do you do first?
   - (a) Keep it, because it sounds likely
   - (b) Check where the report says so
   - (c) Ask for a more detailed reason
3. You want the AI to summarize your company's unpublished financial report. Which is right?
   - (a) First check that your company's AI rules allow it
   - (b) It is always fine once the company name is removed
   - (c) Anything is fine if it is only a summary

<details><summary>Answers</summary>

1. (b) The report alone cannot tell you which is wrong. The table could be the one with the error. Show both and ask the author.
2. (b) A reason that is not in the report may be the AI's guess. Remove any sentence that has no source in the report.
3. (a) Numbers can reveal the company even without its name. Handle unpublished results only in ways your company's rules allow.

</details>


*All company names and data are fictional.*
