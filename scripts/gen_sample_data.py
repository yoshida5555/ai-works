#!/usr/bin/env python3
"""練習用サンプルデータ（すべて架空）を言語別に生成し、正解値を expected.json に保存する。

- 数値の構造はマスター（ja）と共通。en は通貨を USD にし、金額を 1/100（セント単位で厳密）に換算。
- 実在企業・実在人物とは無関係。教材の出力例は tests/ で expected.json と照合される。
使い方: python3 scripts/gen_sample_data.py [--lang ja|en|all]
"""
import argparse
import csv
import json
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

L = {
    "ja": {
        "company": "株式会社みなと雑貨（架空企業）", "currency": "JPY", "scale": Decimal(1),
        "h_exp": ["日付", "摘要", "金額（税込）"], "h_exp_ans": "勘定科目（模範案）",
        "h_bank": ["日付", "摘要", "入金", "出金", "残高"],
        "h_pl": ["月", "売上高", "売上原価", "売上総利益", "人件費", "地代家賃", "広告宣伝費", "その他販管費", "販管費合計", "営業利益"],
        "expenses": [
            ("タクシー代 渋谷→品川 取引先訪問", 2380, "旅費交通費"),
            ("新幹線 東京→大阪 往復 出張", 29440, "旅費交通費"),
            ("コピー用紙 A4 5箱", 3960, "消耗品費"),
            ("取引先との会食 4名", 24200, "交際費"),
            ("クラウド会計ソフト 月額利用料", 3278, "支払手数料"),
            ("切手・レターパック", 1720, "通信費"),
            ("スマートフォン通信料 10月分", 4980, "通信費"),
            ("経理実務の書籍", 3080, "新聞図書費"),
            ("社内会議用 弁当 8名", 6480, "会議費"),
            ("USBメモリ 2個", 2178, "消耗品費"),
            ("振込手数料", 440, "支払手数料"),
            ("取引先への手土産", 3240, "交際費"),
            ("電車代 Suicaチャージ 外回り", 3000, "旅費交通費"),
            ("ウェブ広告費 10月分", 55000, "広告宣伝費"),
            ("セミナー参加費 インボイス実務", 11000, "研修費"),
            ("収入印紙 200円×10枚", 2000, "租税公課"),
            ("事務所の蛍光灯交換", 4620, "消耗品費"),
            ("宅配便 商品サンプル発送", 1430, "荷造運賃"),
            ("カフェ 打合せ 2名 取引先", 1320, "会議費"),
            ("ノートPC 1台 税込165,000円", 165000, "要確認（工具器具備品/少額減価償却資産の判定）"),
        ],
        "bank": ["前月繰越", "振込 ｱｵｿﾞﾗｼｮｳｼﾞ(ｶ", "口座振替 家賃", "振込 ﾐﾄﾞﾘｺｳｷﾞｮｳ(ｶ", "給与振込", "振込 ﾔﾏﾅﾐｼｮｳﾃﾝ", "振込手数料", "振込 ｺｹﾞﾗｼｮｳｼﾞ(ｶ", "受取利息"],
        "book": ["前月繰越", "売掛金回収 あおぞら商事", "10月分家賃", "売掛金回収 みどり工業", "10月分給与", "買掛金支払 やまなみ商店", "買掛金支払 しらかば物産（11/1銀行処理予定）"],
        "h_cash": ["区分", "項目", "2026-11", "2026-12", "2027-01"], "cash_kinds": ("期首", "入金", "出金"),
        "cash_items": ["10月末の預金残高（銀行明細より）", "売掛金の回収", "仕入代金の支払", "給与・社会保険料（12月は賞与を含む）",
                       "家賃", "広告宣伝費", "その他経費", "保守委託料（しらさぎシステム・税込）", "借入金の返済"],
        "rec_items": ["振込手数料 帳簿未記帳", "こげら商事からの入金 帳簿未記帳", "受取利息 帳簿未記帳", "みどり工業 入金額の転記誤り", "しらかば物産への支払 銀行未処理（期末日後処理）"],
    },
    "en": {
        "company": "Minato Goods Co. (fictional company)", "currency": "USD", "scale": Decimal("0.01"),
        "h_exp": ["Date", "Description", "Amount (incl. tax)"], "h_exp_ans": "Suggested account (model answer)",
        "h_bank": ["Date", "Description", "Deposit", "Withdrawal", "Balance"],
        "h_pl": ["Month", "Revenue", "Cost of sales", "Gross profit", "Payroll", "Rent", "Advertising", "Other SG&A", "Total SG&A", "Operating profit"],
        "expenses": [
            ("Taxi to client meeting", 2380, "Travel"),
            ("Train tickets, round trip for business trip", 29440, "Travel"),
            ("Copy paper A4, 5 boxes", 3960, "Office supplies"),
            ("Client dinner, 4 people", 24200, "Client entertainment"),
            ("Cloud accounting software, monthly fee", 3278, "Software subscriptions"),
            ("Postage stamps and envelopes", 1720, "Postage & communication"),
            ("Mobile phone plan, October", 4980, "Postage & communication"),
            ("Book on accounting practice", 3080, "Books & subscriptions"),
            ("Lunch boxes for internal meeting, 8 people", 6480, "Meeting expenses"),
            ("USB flash drives x2", 2178, "Office supplies"),
            ("Bank transfer fee", 440, "Bank charges"),
            ("Gift for client visit", 3240, "Client entertainment"),
            ("Transit card top-up, sales visits", 3000, "Travel"),
            ("Online ads, October", 55000, "Advertising"),
            ("Seminar fee: invoicing compliance", 11000, "Training"),
            ("Stamp duty x10", 2000, "Taxes & duties"),
            ("Office light bulb replacement", 4620, "Office supplies"),
            ("Courier: product samples", 1430, "Shipping"),
            ("Coffee meeting with client, 2 people", 1320, "Meeting expenses"),
            ("Laptop x1 (1,650.00 incl. tax)", 165000, "Needs review (capitalize as equipment or expense?)"),
        ],
        "bank": ["Opening balance", "TRANSFER AOZORA TRADING", "DIRECT DEBIT RENT", "TRANSFER MIDORI INDUSTRIES", "PAYROLL", "TRANSFER YAMANAMI STORE", "TRANSFER FEE", "TRANSFER KOGERA TRADING", "INTEREST"],
        "book": ["Opening balance", "Receipt from Aozora Trading", "October rent", "Receipt from Midori Industries", "October payroll", "Payment to Yamanami Store", "Payment to Shirakaba Supply (bank to process Nov 1)"],
        "h_cash": ["Type", "Item", "2026-11", "2026-12", "2027-01"], "cash_kinds": ("Opening", "In", "Out"),
        "cash_items": ["Bank balance at Oct 31 (per bank statement)", "Collections from customers", "Payments to suppliers",
                       "Payroll and social insurance (Dec includes bonus)", "Rent", "Advertising", "Other expenses",
                       "Maintenance fee (Shirasagi Systems, incl. tax)", "Loan repayment"],
        "rec_items": ["Bank fee not recorded in books", "Receipt from Kogera Trading not recorded in books", "Interest not recorded in books", "Midori Industries receipt posted with wrong amount", "Payment to Shirakaba Supply not yet processed by bank (timing)"],
    },
}
FILES = {"tasks": "my_tasks_list.txt", "memo": "monthly_close_memo.txt", "mtg": "meeting_notes_2026-11-04.txt",
         "inv": "invoice_kawasemi_2026-10.txt", "contract": "service_agreement_shirasagi.txt"}
# 契約書サンプル（Day 4 / ACC-011）の条件。金額は ja 基準（en は scale で換算）
CONTRACT = {"fee_monthly": 220000, "included_hours": 20, "overtime_rate": 8000, "late_interest_pct": "14.6",
            "start": "2026-04-01", "end": "2027-03-31", "renewal_notice_months": 3, "renewal_deadline": "2026-12-31",
            "termination_notice_days": 60, "liability_months": 6, "confidentiality_years": 3}

DATES_EXP = ["2026-10-01", "2026-10-02", "2026-10-03", "2026-10-05", "2026-10-06", "2026-10-07", "2026-10-08",
             "2026-10-10", "2026-10-12", "2026-10-14", "2026-10-15", "2026-10-16", "2026-10-18", "2026-10-20",
             "2026-10-21", "2026-10-23", "2026-10-25", "2026-10-27", "2026-10-29", "2026-10-31"]
OPENING = 3_200_000
BANK = [("2026-10-01", 0, 0), ("2026-10-05", 550000, 0), ("2026-10-10", 0, 330000), ("2026-10-15", 418000, 0),
        ("2026-10-20", 0, 1250000), ("2026-10-25", 0, 275000), ("2026-10-25", 0, 660), ("2026-10-28", 132000, 0),
        ("2026-10-31", 12, 0)]
BOOK = [("2026-10-01", 0, 0), ("2026-10-05", 550000, 0), ("2026-10-10", 0, 330000), ("2026-10-15", 481000, 0),
        ("2026-10-20", 0, 1250000), ("2026-10-25", 0, 275000), ("2026-10-31", 0, 88000)]
REC_DELTA = [("bank", -660), ("bank", 132000), ("bank", 12), ("book", 63000), ("book", -88000)]
MONTHS = ["2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09", "2026-10"]
SALES = [8200000, 8450000, 8100000, 8700000, 7900000, 8800000, 9350000]
COGS = [4920000, 5070000, 4860000, 5220000, 4740000, 5280000, 5890500]
SGA = [[1850000, 1850000, 1880000, 1880000, 1880000, 1900000, 1900000], [330000] * 7,
       [180000, 200000, 190000, 210000, 160000, 220000, 610000], [520000, 540000, 510000, 530000, 500000, 560000, 570000]]

# 資金繰り予定（Day 17 / ACC-017）。期首は銀行明細の10月末残高。金額は ja 基準
CASH_IN = [("in", [8800000, 9350000, 8900000])]
CASH_OUT = [[5280000, 5890500, 5500000], [1900000, 3100000, 1900000], [330000] * 3, [610000, 250000, 200000],
            [570000] * 3, [242000] * 3, [300000] * 3]
CASH_MIN = 1_000_000  # 社内ルール上の最低残高（例）
# 予算の前提（Day 25 / ACC-020）
BUDGET = {"months": ["2026-11", "2026-12", "2027-01"], "sales": [9000000, 9600000, 8400000], "cogs_rate": 60,
          "ad_rate": 3, "people": 1900000, "rent": 330000, "other": 560000}

# 上期決算報告書（Day 14 / ACC-021）。当上期は月次損益の4〜9月合計、前年同期・通期計画・借入金は架空の追加データ（ja 基準）
HALF_PREV = {"sales": 47500000, "cogs": 28310000, "people": 10850000, "rent": 1980000, "ad": 1050000, "other": 3020000}
HALF_PLAN = {"sales": 103000000, "op": 5000000}
HALF_LOAN = 9600000
HALF_WRONG_OP_PCT = 12  # 本文にわざと入れた誤り（表から計算すると 10.04%）。受講者が照合で見つける練習用
REPORT_FILE = "half_year_report_2026.txt"
REPORT = {
    "ja": """株式会社みなと雑貨（架空企業）
2026年度上期 決算報告書（社内用・架空）
対象期間：2026年4月1日〜2026年9月30日　作成日：2026年10月20日　単位：円

1. 上期の概況
当上期の売上高は{sales}円となり、前年同期の{p_sales}円を上回りました。営業利益は{op}円で、前年同期から約{wrong}%の増加です。一方、売上総利益率は{gm}%で、前年同期の{p_gm}%を下回りました。

2. 損益の状況
項目 | 当上期 | 前年同期 | 増減
売上高 | {sales} | {p_sales} | {d_sales}
売上原価 | {cogs} | {p_cogs} | {d_cogs}
売上総利益 | {gross} | {p_gross} | {d_gross}
販管費合計 | {sga} | {p_sga} | {d_sga}
営業利益 | {op} | {p_op} | {d_op}

3. 販管費の内訳
人件費は{people}円（前年同期 {p_people}円）、地代家賃は{rent}円（同 {p_rent}円）、広告宣伝費は{ad}円（同 {p_ad}円）、その他販管費は{other}円（同 {p_other}円）です。人件費の増加は、6月と9月に行った昇給によるものです。

4. 財務の状況
2026年9月末の預金残高は{cash}円、借入金残高は{loan}円です。借入金は毎月{repay}円ずつ返済しています。

5. 通期の見通し
通期計画は売上高{plan_sales}円、営業利益{plan_op}円で、期初の計画を据え置きます。上期の進捗率は、売上高が{prog_sales}%、営業利益が{prog_op}%です。

6. 下期の課題
・仕入先2社から、10月以降の値上げの打診を受けています。利益への影響額は算定中です。
・通期計画を見直すかどうかは、11月の取締役会で判断します。
""",
    "en": """Minato Goods Co. (fictional company)
First-Half Financial Report, FY2026 (internal, fictional)
Period: April 1, 2026 to September 30, 2026. Prepared: October 20, 2026. Amounts in USD.

1. Overview
Revenue for the first half was {sales}, up from {p_sales} in the same period last year. Operating profit was {op}, an increase of about {wrong}% year over year. Gross margin was {gm}%, down from {p_gm}% a year earlier.

2. Profit and loss
Item | This half | Same half last year | Change
Revenue | {sales} | {p_sales} | {d_sales}
Cost of sales | {cogs} | {p_cogs} | {d_cogs}
Gross profit | {gross} | {p_gross} | {d_gross}
Total SG&A | {sga} | {p_sga} | {d_sga}
Operating profit | {op} | {p_op} | {d_op}

3. SG&A breakdown
Payroll was {people} (last year {p_people}), rent {rent} (last year {p_rent}), advertising {ad} (last year {p_ad}) and other SG&A {other} (last year {p_other}). Payroll rose because of pay raises in June and September.

4. Financial position
At the end of September 2026, bank deposits were {cash} and loans were {loan}. The loan is being repaid at {repay} per month.

5. Full-year outlook
The full-year plan is revenue of {plan_sales} and operating profit of {plan_op}, unchanged from the start of the year. First-half progress is {prog_sales}% for revenue and {prog_op}% for operating profit.

6. Second-half issues
- Two suppliers have proposed price increases from October. The effect on profit is still being calculated.
- The board will decide in November whether to revise the full-year plan.
""",
}

TEXTS = {
    "ja": {
        "tasks": "私の担当業務（経理・架空）\n1. 経費精算のチェック（領収書と申請内容の突合）\n2. 請求書の発行と送付\n3. 売掛金の入金消込\n4. 月次試算表の作成と前月比コメント\n5. 取引先への支払い（振込データ作成）\n6. 社内からの経費ルールの問い合わせ対応\n7. 新しい取引の会計処理の判断\n8. 税理士への質問メールの作成\n9. 固定資産台帳の更新\n10. 部長向け月次報告資料の作成\n",
        "memo": "月次決算の進め方（経理担当メモ・架空）\n・毎月1営業日目：銀行明細をネットバンキングからCSVでダウンロード\n・会計ソフトに取り込んで、未登録の取引を手入力\n・経費精算はExcelで集計、領収書と突合（紙とPDFが混在）\n・2営業日目：売掛金の入金消込。入金名義がカタカナで取引先名と一致しないことが多い\n・請求書は営業から届くPDFを見て売上計上。届くのが遅れることがある\n・3営業日目：試算表を出して前月と比較、大きく動いた科目をメモ\n・部長に試算表とコメントをメールで報告（毎回ゼロから文章を書いている）\n・4営業日目：部長からの質問に回答、修正があれば再出力\n・困りごと：前月比コメントに毎月2時間、消込に3時間かかる。手順が自分の頭の中にしかない\n",
        "mtg": "経理部 定例ミーティング（2026/11/04）メモ・架空\n参加：佐藤（部長）、田中、鈴木\n・10月の月次は4営業日目に完了の見込み。消込に時間がかかっている。田中さんが入金名義の対応表を作ることに。11/14までに。\n・インボイス登録番号の確認漏れが1件あった。鈴木さんが取引先マスタの番号を全件確認する。今月中。\n・広告宣伝費が前月から大きく増えた件、営業部に理由を確認する。担当は佐藤部長、来週の部長会で。\n・経費精算の締め日を毎月25日に統一する案。次回までに各自意見を考えておく。\n・次回は11/18（水）10時から。\n",
        "inv": "請求書\n発行日：2026年10月31日\n請求書番号：KS-2026-1031\n株式会社みなと雑貨（架空企業） 御中\n\n株式会社かわせみデザイン（架空企業）\n登録番号：T0000000000000（架空の番号）\n東京都架空区サンプル町1-2-3\n\n下記の通りご請求申し上げます。\nお支払期限：2026年11月30日\n振込先：さくら銀行（架空） 本店 普通 0000000 カ）カワセミデザイン\n\n品目                       数量   単価       金額\n商品パッケージデザイン       1   80,000    80,000\n販促チラシ制作              2   15,000    30,000\n小計（10%対象）                         110,000\n消費税（10%）                            11,000\n合計                                    121,000\n",
        "contract": "業務委託契約書（サンプル・架空）\n\n株式会社みなと雑貨（架空企業。以下「甲」）と株式会社しらさぎシステム（架空企業。以下「乙」）は、次のとおり契約を結ぶ。\n\n第1条（目的）\n甲は、甲の在庫管理システムの保守業務（以下「本業務」）を乙に委託し、乙はこれを受託する。\n\n第2条（業務内容）\n本業務の内容は、障害対応、問い合わせ対応、月1回の稼働報告とする。\n\n第3条（委託料）\n1. 委託料は月額220,000円（税抜）とし、消費税は別途甲が負担する。\n2. 本業務の作業時間が1か月あたり20時間を超えた場合、超えた時間について1時間あたり8,000円（税抜）を追加で支払う。\n\n第4条（支払方法）\n甲は、毎月末日締めで当月分の委託料を、翌月末日までに乙の指定する銀行口座へ振り込んで支払う。振込手数料は甲の負担とする。\n\n第5条（契約期間）\n本契約の期間は、2026年4月1日から2027年3月31日までとする。ただし、期間満了の3か月前までに甲乙いずれからも書面による申し出がないときは、同一条件でさらに1年間更新し、以後も同様とする。\n\n第6条（遅延損害金）\n甲が委託料の支払を遅延したときは、支払期日の翌日から支払済みまで、年14.6%の割合による遅延損害金を支払う。\n\n第7条（再委託）\n乙は、甲の書面による事前の承諾を得た場合に限り、本業務の一部を第三者に再委託できる。\n\n第8条（中途解約）\n甲は、60日前までに乙に書面で通知することにより、本契約を解約することができる。\n\n第9条（秘密保持）\n甲および乙は、本契約に関して知り得た相手方の秘密情報を第三者に開示してはならない。この義務は本契約終了後も3年間存続する。\n\n第10条（損害賠償）\n乙が本契約に関して甲に損害を与えた場合の賠償額は、損害発生月の直前6か月間に甲が乙に支払った委託料の合計額を上限とする。ただし、乙に故意または重大な過失がある場合はこの限りでない。\n\n第11条（協議）\n本契約に定めのない事項は、甲乙誠実に協議して定める。\n\n2026年3月20日\n甲：株式会社みなと雑貨（架空企業）\n乙：株式会社しらさぎシステム（架空企業）\n",
    },
    "en": {
        "tasks": "My responsibilities (accounting, fictional)\n1. Checking expense claims against receipts\n2. Issuing and sending customer invoices\n3. Matching customer payments to open invoices\n4. Preparing the monthly trial balance and month-over-month comments\n5. Preparing supplier payments (bank transfer files)\n6. Answering staff questions about expense rules\n7. Deciding the accounting treatment of new transactions\n8. Writing questions to our external accountant\n9. Updating the fixed asset register\n10. Preparing the monthly report for my manager\n",
        "memo": "How I do the month-end close (accountant's notes, fictional)\n- Day 1: download the bank statement as CSV from online banking\n- Import into the accounting software and key in unmatched transactions by hand\n- Total expense claims in Excel and match to receipts (mix of paper and PDF)\n- Day 2: match customer payments to invoices. Payer names on the bank statement often don't match customer names\n- Record sales from invoice PDFs sent by the sales team. They sometimes arrive late\n- Day 3: run the trial balance, compare with last month, note accounts that moved a lot\n- Email the trial balance and comments to my manager (I write the text from scratch every month)\n- Day 4: answer my manager's questions, re-run reports if anything changes\n- Pain points: month-over-month comments take 2 hours every month, payment matching takes 3 hours. The procedure exists only in my head\n",
        "mtg": "Finance team weekly meeting (2026-11-04) notes, fictional\nAttendees: Sato (manager), Tanaka, Suzuki\n- October close is on track to finish on day 4. Payment matching is taking long. Tanaka will build a payer-name lookup table. By 11/14.\n- One supplier tax ID was not checked. Suzuki will check the tax IDs of all suppliers in the master file. Within this month.\n- Advertising jumped vs last month; ask Sales why. Owner: Sato, at next week's managers' meeting.\n- Proposal to set the expense claim cutoff to the 25th of each month. Everyone to think about it before next meeting.\n- Next meeting: 11/18 (Wed) 10:00.\n",
        "inv": "INVOICE\nInvoice date: October 31, 2026\nInvoice no.: KS-2026-1031\nBill to: Minato Goods Co. (fictional company)\n\nFrom: Kawasemi Design Inc. (fictional company)\nTax ID: 00-0000000 (fictional)\n1-2-3 Sample Street, Fictional City\n\nPayment due: November 30, 2026\nBank: Sakura Bank (fictional), Account 0000000, Kawasemi Design Inc.\n\nItem                         Qty   Unit price    Amount\nProduct packaging design       1       800.00    800.00\nPromotional flyer design       2       150.00    300.00\nSubtotal                                       1,100.00\nSales tax (10%)                                  110.00\nTotal                                          1,210.00\n",
        "contract": "SERVICE AGREEMENT (sample, fictional)\n\nThis agreement is between Minato Goods Co. (fictional company, the \"Client\") and Shirasagi Systems Inc. (fictional company, the \"Provider\").\n\nArticle 1 (Purpose)\nThe Client engages the Provider to maintain the Client's inventory management system (the \"Services\").\n\nArticle 2 (Scope)\nThe Services consist of incident response, answering inquiries and one monthly operations report.\n\nArticle 3 (Fees)\n1. The fee is 2,200.00 per month, excluding sales tax. Sales tax, if any, is paid by the Client in addition.\n2. If work on the Services exceeds 20 hours in a month, the Client pays an additional 80.00 per hour, excluding tax, for the excess hours.\n\nArticle 4 (Payment)\nFees are invoiced as of the last day of each month and paid by bank transfer to the Provider's designated account by the last day of the following month. The Client bears transfer fees.\n\nArticle 5 (Term)\nThis agreement runs from April 1, 2026 to March 31, 2027. Unless either party gives written notice at least 3 months before the end of the term, it renews automatically for another 1 year on the same terms, and likewise thereafter.\n\nArticle 6 (Late payment)\nIf the Client pays late, the Client pays late-payment interest at 14.6% per year from the day after the due date until payment.\n\nArticle 7 (Subcontracting)\nThe Provider may subcontract part of the Services only with the Client's prior written consent.\n\nArticle 8 (Termination for convenience)\nThe Client may terminate this agreement by giving the Provider written notice at least 60 days in advance.\n\nArticle 9 (Confidentiality)\nEach party shall not disclose the other party's confidential information learned under this agreement to any third party. This obligation survives for 3 years after the agreement ends.\n\nArticle 10 (Liability)\nThe Provider's liability for damages under this agreement is capped at the total fees the Client paid the Provider in the 6 months before the month in which the damage occurred, except in cases of the Provider's willful misconduct or gross negligence.\n\nArticle 11 (Good-faith discussion)\nMatters not covered by this agreement will be settled by good-faith discussion between the parties.\n\nMarch 20, 2026\nClient: Minato Goods Co. (fictional company)\nProvider: Shirasagi Systems Inc. (fictional company)\n",
    },
}


def money(v, lang):
    d = Decimal(v) * L[lang]["scale"]
    return int(d) if L[lang]["scale"] == 1 else d.quantize(Decimal("0.01"))


def num(x):
    return float(x) if isinstance(x, Decimal) else x


def w_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        wr = csv.writer(f)
        wr.writerow(header)
        wr.writerows(rows)


def gen(lang):
    c = L[lang]
    out = ROOT / "sample-data" / lang
    out.mkdir(parents=True, exist_ok=True)
    m = lambda v: money(v, lang)  # noqa: E731
    exp = {"lang": lang, "company": c["company"], "currency": c["currency"]}

    rows = [(DATES_EXP[i], d, m(a)) for i, (d, a, _) in enumerate(c["expenses"])]
    w_csv(out / "expenses_2026-10.csv", c["h_exp"], rows)
    w_csv(out / "expenses_2026-10_answer.csv", c["h_exp"] + [c["h_exp_ans"]],
          [r + (c["expenses"][i][2],) for i, r in enumerate(rows)])
    by = {}
    for _, a, acc in c["expenses"]:
        by[acc] = by.get(acc, 0) + a
    exp["expenses"] = {"count": len(rows), "total": num(m(sum(a for _, a, _ in c["expenses"]))),
                       "by_account": {k: num(m(v)) for k, v in by.items()}}

    def ledger(rows, names):
        b, res = OPENING, []
        for (d, i, o), n in zip(rows, names):
            b += i - o
            res.append((d, n, m(i), m(o), m(b)))
        return res, b
    br, bank_end = ledger(BANK, c["bank"])
    kr, book_end = ledger(BOOK, c["book"])
    w_csv(out / "bank_statement_2026-10.csv", c["h_bank"], br)
    w_csv(out / "cash_ledger_2026-10.csv", c["h_bank"], kr)
    adj_book = book_end - 660 + 132000 + 12 - 63000
    adj_bank = bank_end - 88000
    assert adj_book == adj_bank
    exp["bank_rec"] = {"bank_end": num(m(bank_end)), "book_end": num(m(book_end)),
                       "difference": num(m(bank_end - book_end)), "adjusted_balance": num(m(adj_book)),
                       "items": [{"item": n, "side": s, "amount": num(m(v))}
                                 for n, (s, v) in zip(c["rec_items"], REC_DELTA)]}

    pl = []
    for i, mo in enumerate(MONTHS):
        sg = sum(x[i] for x in SGA)
        pl.append((mo, SALES[i], COGS[i], SALES[i] - COGS[i], SGA[0][i], SGA[1][i], SGA[2][i], SGA[3][i], sg,
                   SALES[i] - COGS[i] - sg))
    w_csv(out / "monthly_pl_2026.csv", c["h_pl"], [(r[0],) + tuple(m(x) for x in r[1:]) for r in pl])
    keys = ["sales", "cogs", "gross", "people", "rent", "ad", "other", "sga", "op"]
    sep, octo = pl[5], pl[6]
    assert round((octo[1] - sep[1]) / sep[1] * 100, 2) == 6.25
    assert round(sep[3] / sep[1] * 100, 2) == 40.0 and round(octo[3] / octo[1] * 100, 2) == 37.0
    exp["monthly_pl"] = {"sep": {k: num(m(v)) for k, v in zip(keys, sep[1:])},
                         "oct": {k: num(m(v)) for k, v in zip(keys, octo[1:])},
                         "gross_margin_sep": "40.00", "gross_margin_oct": "37.00",
                         "sales_change": num(m(octo[1] - sep[1])), "sales_change_pct": "6.25",
                         "ad_change": num(m(octo[6] - sep[6])), "op_change": num(m(octo[9] - sep[9]))}

    for k, fn in FILES.items():
        (out / fn).write_text(TEXTS[lang][k], encoding="utf-8")
    exp["invoice"] = {"number": "KS-2026-1031", "subtotal": num(m(110000)), "tax": num(m(11000)),
                      "total": num(m(121000)), "due": "2026-11-30"}
    C = CONTRACT
    exp["contract"] = {"fee_monthly": num(m(C["fee_monthly"])), "included_hours": C["included_hours"],
                       "overtime_rate": num(m(C["overtime_rate"])), "late_interest_pct": C["late_interest_pct"],
                       "start": C["start"], "end": C["end"], "renewal_notice_months": C["renewal_notice_months"],
                       "renewal_deadline": C["renewal_deadline"], "termination_notice_days": C["termination_notice_days"],
                       "liability_months": C["liability_months"], "liability_cap_at_current_fee": num(m(C["fee_monthly"] * C["liability_months"])),
                       "confidentiality_years": C["confidentiality_years"]}
    # KPI（Day 16 / ACC-015）：売上高に対する比率（%・小数2桁、四捨五入）
    pct = lambda a, b: str((Decimal(a) / Decimal(b) * 100).quantize(Decimal("0.01"), rounding="ROUND_HALF_UP"))  # noqa: E731
    exp["kpi"] = {mon: {"gross_margin": pct(r[3], r[1]), "ad_ratio": pct(r[6], r[1]), "op_margin": pct(r[9], r[1]),
                        "sga_ratio": pct(r[8], r[1])} for mon, r in (("sep", sep), ("oct", octo))}
    # 銀行明細の整形（Day 6 / ACC-013）：入金明細の取引先と金額
    exp["bank_payers"] = [{"desc": c["bank"][i], "deposit": num(m(BANK[i][1])), "withdrawal": num(m(BANK[i][2]))}
                          for i in range(1, len(BANK))]
    # 異常値検出（Day 18 / ACC-016）：10月を4〜9月平均と比較（±20%以上を候補）、原価率の変化
    q2 = lambda x: str(Decimal(x).quantize(Decimal("0.01"), rounding="ROUND_HALF_UP"))  # noqa: E731
    base = pl[:6]
    exp["anomaly"] = {"threshold_pct": 20, "items": {}}
    for j, k in enumerate(keys, start=1):
        avg = Decimal(sum(r[j] for r in base)) / 6
        exp["anomaly"]["items"][k] = {"avg": num(money(avg.quantize(Decimal(1), rounding="ROUND_HALF_UP"), lang)) if lang == "ja" else num((avg * L[lang]["scale"]).quantize(Decimal("0.01"), rounding="ROUND_HALF_UP")),
                                      "oct": num(m(octo[j])), "dev_pct": q2((Decimal(octo[j]) / avg - 1) * 100)}
    exp["anomaly"]["flagged"] = [k for k, v in exp["anomaly"]["items"].items() if abs(Decimal(v["dev_pct"])) >= 20]
    exp["anomaly"]["cogs_rate_base"] = sorted({pct(r[2], r[1]) for r in base})
    exp["anomaly"]["cogs_rate_oct"] = pct(octo[2], octo[1])
    # 資金繰り（Day 17 / ACC-017）
    opening = bank_end
    rows_c = [(c["cash_kinds"][0], c["cash_items"][0], m(opening), "", "")]
    rows_c.append((c["cash_kinds"][1], c["cash_items"][1]) + tuple(m(v) for v in CASH_IN[0][1]))
    for n, vals in zip(c["cash_items"][2:], CASH_OUT):
        rows_c.append((c["cash_kinds"][2], n) + tuple(m(v) for v in vals))
    w_csv(out / "cash_plan_inputs_2026-11.csv", c["h_cash"], rows_c)
    bal, months_c = opening, []
    for i in range(3):
        inn = CASH_IN[0][1][i]; outt = sum(v[i] for v in CASH_OUT)
        start = bal; bal = bal + inn - outt
        months_c.append({"start": num(m(start)), "in": num(m(inn)), "out": num(m(outt)), "net": num(m(inn - outt)),
                         "end": num(m(bal)), "below_min": bal < CASH_MIN})
    exp["cash_plan"] = {"min_balance": num(m(CASH_MIN)), "months": months_c}
    # ダッシュボード（Day 21 / ACC-019）：4〜10月累計
    exp["dashboard"] = {"ytd_sales": num(m(sum(SALES))), "ytd_op": num(m(sum(r[9] for r in pl))),
                        "oct_sales": num(m(octo[1])), "oct_op": num(m(octo[9])), "oct_op_margin": pct(octo[9], octo[1]),
                        "ytd_op_margin": pct(sum(r[9] for r in pl), sum(SALES))}
    # 予算（Day 25 / ACC-020）
    B = BUDGET; bm = []
    for i, mo in enumerate(B["months"]):
        sa = B["sales"][i]; cg = sa * B["cogs_rate"] // 100; ad = sa * B["ad_rate"] // 100
        sg = B["people"] + B["rent"] + ad + B["other"]
        bm.append({"month": mo, "sales": num(m(sa)), "cogs": num(m(cg)), "gross": num(m(sa - cg)), "ad": num(m(ad)),
                   "sga": num(m(sg)), "op": num(m(sa - cg - sg))})
    exp["budget"] = {"assumptions": {k: (num(m(v)) if k in ("people", "rent", "other") else v) for k, v in B.items() if k not in ("sales",)},
                     "sales_in": [num(m(v)) for v in B["sales"]], "months": bm,
                     "total_sales": num(m(sum(B["sales"]))),
                     "total_op": num(m(sum(sa - sa * B["cogs_rate"] // 100 - (B["people"] + B["rent"] + sa * B["ad_rate"] // 100 + B["other"]) for sa in B["sales"])))}
    # 上期決算報告書（Day 14 / ACC-021）
    H = {k: sum(r[j] for r in base) for j, k in enumerate(keys, start=1)}
    V = dict(HALF_PREV); V["gross"] = V["sales"] - V["cogs"]
    V["sga"] = V["people"] + V["rent"] + V["ad"] + V["other"]; V["op"] = V["gross"] - V["sga"]
    f2 = lambda v: f"{m(v):,}"  # noqa: E731
    pcts = {"gm": pct(H["gross"], H["sales"]), "p_gm": pct(V["gross"], V["sales"]),
            "prog_sales": pct(H["sales"], HALF_PLAN["sales"]), "prog_op": pct(H["op"], HALF_PLAN["op"])}
    (out / REPORT_FILE).write_text(REPORT[lang].format(
        **{k: f2(H[k]) for k in keys}, **{"p_" + k: f2(V[k]) for k in keys},
        **{"d_" + k: f"{m(H[k] - V[k]):+,}" for k in keys}, **pcts, wrong=HALF_WRONG_OP_PCT,
        cash=f2(OPENING), loan=f2(HALF_LOAN), repay=f2(CASH_OUT[-1][0]),
        plan_sales=f2(HALF_PLAN["sales"]), plan_op=f2(HALF_PLAN["op"])), encoding="utf-8")
    exp["half_report"] = {"cur": {k: num(m(H[k])) for k in keys}, "prev": {k: num(m(V[k])) for k in keys},
                          "change": {k: num(m(H[k] - V[k])) for k in keys},
                          "change_pct": {k: pct(H[k] - V[k], V[k]) for k in ("sales", "op")}, **pcts,
                          "stated_op_change_pct": str(HALF_WRONG_OP_PCT), "cash": num(m(OPENING)), "loan": num(m(HALF_LOAN)),
                          "plan_sales": num(m(HALF_PLAN["sales"])), "plan_op": num(m(HALF_PLAN["op"]))}
    (out / "expected.json").write_text(json.dumps(exp, ensure_ascii=False, indent=2), encoding="utf-8")
    return exp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="all")
    a = ap.parse_args()
    for lg in (list(L) if a.lang == "all" else [a.lang]):
        e = gen(lg)
        print(lg, "expenses total", e["expenses"]["total"], "bank adjusted", e["bank_rec"]["adjusted_balance"])


if __name__ == "__main__":
    main()
