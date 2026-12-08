# Your AI answers depend on 5 boxes

## Scene 1 (hook)
- 画面: {"headline": "Asked AI for help,\ngot a wall of text?", "sub": "Day 2 | Prompt basics for accounting"}
- ナレーション: You asked AI to sort your expenses, and got a wall of text back?

## Scene 2 (before)
- 画面: {"headline": "\"Categorize these expenses\"...", "bullets": ["Different format every time", "Can't tell if the count or total is right", "Unfamiliar account names"]}
- ナレーション: The problem is missing information. With just 'categorize these expenses', the AI doesn't know the format or the rules.

## Scene 3 (demo)
- 画面: {"label": "Demo (re-created screen)", "user": "# Role\nA bookkeeper at a small business\n# Goal\nSuggest an account for each expense\n# Output format\nTable: Date | Description | Amount | Account | Reason\n# Rules\nIf unsure, write \"needs review\"\n# Material\n(paste 20 expense lines)", "ai_table": [["Description", "Amount", "Account"], ["Taxi to client meeting", "23.80", "Travel"], ["Client dinner, 4 people", "242.00", "Entertainment"], ["Internal meeting lunch", "64.80", "Meeting expenses"], ["Laptop x1", "1,650.00", "Needs review"]]}
- ナレーション: So fill in five boxes: role, goal, output format, rules, and material. Now you get a table you can paste straight into Excel.

## Scene 4 (result)
- 画面: {"headline": "Check the total with SUM", "big": "3,287.46 matches", "bullets": ["Lines: 20", "Needs review: laptop (a person decides)"]}
- ナレーション: Finally, check the total with Excel's SUM. Three thousand two hundred eighty-seven dollars and forty-six cents. It matches. A person decides the one item marked needs review.

## Scene 5 (cta)
- 画面: {"headline": "5-box template\n+ practice data", "sub": "Free | Link in bio", "note": "Works with ChatGPT, Claude, Gemini / free plans OK"}
- ナレーション: The five-box template and practice data are free. Get them from the link in bio.
