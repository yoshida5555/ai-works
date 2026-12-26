# 品質検査レポート（2026-12-26 11:58 JST）

自動検査の総合判定：**合格**

## 自動検査
| 検査 | 結果 | 詳細 |
|---|---|---|
| unit_tests（構造・数値照合・禁止事項） | ✅ | OK |
| translation_qa_en（プレースホルダー・数値・未翻訳・文字化け） | ✅ | [] |
| web_smoke（PC/スマホ・主要機能） | ✅ | 507/507 passed; failed=[] |
| backtranslation_en（逆翻訳による意味チェック） | ✅ | checked 94/94; stale=0; missing=0; needs_fix=0 |
| field_test_log（実地検証の記録様式） | ✅ | OK |

## 動画
| ID | 言語 | 判定 | 尺(秒) | 制作時間(秒) | 不合格項目 |
|---|---|---|---|---|---|
| explainer-d01 | ja | passed | 276.53 | 96.02 |  |
| explainer-d02 | ja | passed | 302.47 | 103.08 |  |
| explainer-d03 | ja | passed | 235.58 | 80.6 |  |
| explainer-d04 | ja | passed | 291.56 | 143.55 |  |
| explainer-d05 | ja | passed | 317.18 | 108.75 |  |
| explainer-d06 | ja | passed | 282.22 | 107.47 |  |
| explainer-d07 | ja | passed | 275.25 | 102.91 |  |
| explainer-d08 | ja | passed | 327.81 | 158.13 |  |
| explainer-d09 | ja | passed | 322.55 | 136.97 |  |
| explainer-d10 | ja | passed | 317.6 | 118.17 |  |
| explainer-d11 | ja | passed | 304.0 | 112.17 |  |
| explainer-d12 | ja | passed | 317.94 | 126.67 |  |
| explainer-d13 | ja | passed | 272.48 | 113.03 |  |
| explainer-d14 | ja | passed | 261.77 | 109.25 |  |
| explainer-d15 | ja | passed | 291.77 | 110.48 |  |
| explainer-d16 | ja | passed | 293.03 | 143.91 |  |
| explainer-d17 | ja | passed | 324.56 | 228.27 |  |
| short-d01 | ja | passed | 42.27 | 24.82 |  |
| short-d02 | ja | passed | 46.01 | 20.81 |  |
| short-d03 | ja | passed | 37.61 | 16.57 |  |
| explainer-d01 | en | passed | 227.96 | 135.02 |  |
| explainer-d02 | en | passed | 242.13 | 143.67 |  |
| explainer-d03 | en | passed | 194.96 | 118.9 |  |
| explainer-d04 | en | passed | 247.2 | 129.65 |  |
| explainer-d05 | en | passed | 268.25 | 127.32 |  |
| explainer-d06 | en | passed | 256.75 | 123.21 |  |
| explainer-d07 | en | passed | 256.87 | 115.56 |  |
| explainer-d08 | en | passed | 290.51 | 140.24 |  |
| explainer-d09 | en | passed | 278.67 | 150.95 |  |
| explainer-d10 | en | passed | 310.47 | 224.32 |  |
| explainer-d11 | en | passed | 284.89 | 131.05 |  |
| explainer-d12 | en | passed | 283.34 | 126.4 |  |
| explainer-d13 | en | passed | 233.61 | 239.7 |  |
| explainer-d14 | en | passed | 241.18 | 204.91 |  |
| explainer-d15 | en | passed | 277.21 | 262.43 |  |
| explainer-d16 | en | passed | 254.11 | 255.8 |  |
| explainer-d17 | en | passed | 286.43 | 219.15 |  |
| short-d01 | en | passed | 31.86 | 24.19 |  |
| short-d02 | en | passed | 37.54 | 26.04 |  |
| short-d03 | en | passed | 34.42 | 23.27 |  |

## 評価観点（指示書15章）
| 観点 | 方法 | 状況 |
|---|---|---|
| 初心者でも操作できるか | 一部自動 | 手順をボタン単位に分解・用語説明あり。実ユーザーテストは未実施 |
| 実務上の有用性 | 人のレビュー待ち | 専門家・利用者の評価が必要 |
| プロンプトが実際に機能するか | 一部自動 | 制作環境(Claude)で確認済み。他AI・消費者アプリは未検証 |
| 入力例と出力例の整合 | 自動 | サンプルデータからの再計算とテストで照合 |
| 数値計算の正確性 | 自動 | Decimalで再計算しテスト |
| 最新のツール仕様との整合 | 人のレビュー待ち | UIは変わるため確認日を明記。月次で再確認タスク |
| 専門的な誤りがないか | 人のレビュー待ち | 会計・税務の判断を含む教材は専門家レビュー待ち |
| 機密情報漏洩リスク | 自動＋設計 | 全教材に入力禁止情報を表示。データは架空のみ |
| 著作権 | 設計 | 素材は自作・TTSは商用可ライセンス（表記あり）・競合文章の複製なし |
| 価格に見合う価値 | 未検証 | 顧客検証（無料配布後のアンケート）が必要 |

## 人のレビュー待ち（AIレビューだけでは保証しない）
- [ja] Day 1 専門家レビュー待ち：業務分類の妥当性（会計実務の観点）を有資格者が確認する
- [ja] Day 2 専門家レビュー待ち：勘定科目の模範解答（特に会議費／交際費、少額資産の扱い）を有資格者が確認する
- [ja] Day 3 専門家レビュー待ち：月次決算手順の一般性・妥当性を実務経験者が確認する
- [ja] Day 4 専門家レビュー待ち：契約条項の読み方（期間の数え方・損害賠償の上限など）の説明が一般的に妥当か、法務・会計の実務経験者が確認する
- [ja] Day 7 専門家レビュー待ち：営業利益の増減要因（売上原価・広告宣伝費）の読み方という会計上の解釈を含むため。経営者（会計実務経験）または有資格者のレビュー待ち（A-002）
- [ja] Day 9 専門家レビュー待ち：勘定科目の選び方（外注費・広告宣伝費）・計上日・仮払消費税等（税抜経理）の扱いという会計・税務の判断を含むため。経営者（会計実務経験）または有資格者のレビュー待ち（A-002）
- [ja] Day 10 専門家レビュー待ち：差異の区分（帳簿の修正が必要か、時期のずれか）と修正の要否という会計の判断を含むため。経営者（会計実務経験）または有資格者のレビュー待ち（A-002）
- [ja] Day 11 専門家レビュー待ち：勘定科目の判断（会議費と交際費の区分、高額な備品を資産にするか）という会計・税務の判断を含むため。経営者（会計実務経験）または有資格者のレビュー待ち（A-002）
- [ja] Day 14 専門家レビュー待ち：決算資料の数字の読み方（増減率・売上総利益率・進捗率）と、良い点・気になる点の書き方を含むため。経営者（会計実務経験）または有資格者のレビュー待ち（A-002）
- [ja] Day 15 専門家レビュー待ち：損益の増減分析（増減率・売上総利益率・営業利益の内訳の読み方）と、報告コメントの書き方を含むため。経営者（会計実務経験）または有資格者のレビュー待ち（A-002）
- [ja] Day 17 専門家レビュー待ち：資金繰り表の作り方と、残高が足りない月の読み方・上司への相談事項の書き方を含むため。経営者（会計実務経験）または有資格者のレビュー待ち（A-002）
- [en] Day 1 専門家レビュー待ち：業務分類の妥当性（会計実務の観点）を有資格者が確認する
- [en] Day 2 専門家レビュー待ち：勘定科目の模範解答（特に会議費／交際費、少額資産の扱い）を有資格者が確認する
- [en] Day 3 専門家レビュー待ち：月次決算手順の一般性・妥当性を実務経験者が確認する
- [en] Day 4 専門家レビュー待ち：A legal/accounting practitioner checks that the explanation of how to read the clauses (counting notice periods, liability caps, etc.) is generally sound. Contract law differs by country.
- [en] Day 7 専門家レビュー待ち：Includes an accounting interpretation of what drove the change in operating profit (cost of sales, advertising). Awaiting review by the owner (accounting experience) or a qualified professional (A-002).
- [en] Day 9 専門家レビュー待ち：Includes accounting and tax judgment: account choice (outsourcing vs. advertising), posting date and input tax treatment. Waiting for review by a qualified expert (A-002). Treatment differs by country, so the English edition is not sold until a qualified local expert reviews it
- [en] Day 10 専門家レビュー待ち：Includes accounting judgments on how to classify differences (book correction or timing) and whether to correct. Waiting for review by the owner (accounting experience) or a qualified professional (A-002). Practice differs by country, so the English edition is not sold until a qualified local expert reviews it.
- [en] Day 11 専門家レビュー待ち：Includes accounting and tax judgments on accounts (meeting expenses vs client entertainment, whether to capitalize expensive equipment). Waiting for review by the owner (accounting experience) or a qualified professional (A-002). Account names and capitalization thresholds differ by country, so the English edition is not sold until a qualified local expert reviews it.
- [en] Day 14 専門家レビュー待ち：Includes how to read financial figures (growth rates, gross margin, progress rate) and how to describe good points and concerns. Waiting for review by the owner (accounting experience) or a qualified professional (A-002).
- [en] Day 15 専門家レビュー待ち：Includes how to read changes in a P&L (change %, gross margin, parts of operating profit) and how to write report comments. Waiting for review by the owner (accounting experience) or a qualified professional (A-002).
- [en] Day 17 専門家レビュー待ち：Includes how to build a cash flow plan, how to read months that fall short, and what to raise with a manager. Waiting for review by the owner (accounting experience) or a qualified professional (A-002).
- [en] ACC-004 地域依存（high）：現地の会計専門家の確認まで販売不可
- [en] ACC-005 地域依存（medium）：現地の会計専門家の確認まで販売不可
- [en] ACC-006 地域依存（high）：現地の会計専門家の確認まで販売不可
- [en] ACC-011 地域依存（high）：現地の会計専門家の確認まで販売不可
- [en] ACC-014 地域依存（high）：現地の会計専門家の確認まで販売不可
- [en] ACC-017 地域依存（medium）：現地の会計専門家の確認まで販売不可
- [en] ACC-020 地域依存（medium）：現地の会計専門家の確認まで販売不可
- [ja] ChatGPT 無料プランでの実地検証：0/21 本実施・合格 0 本（未実施。手順：quality-control/field-test/README.md）
- [ja] Gemini 無料プランでの実地検証：0/21 本実施・合格 0 本（未実施。手順：quality-control/field-test/README.md）
- [en] ChatGPT 無料プランでの実地検証：0/21 本実施・合格 0 本（未実施。手順：quality-control/field-test/README.md）
- [en] Gemini 無料プランでの実地検証：0/21 本実施・合格 0 本（未実施。手順：quality-control/field-test/README.md）
- [en] 英語版のネイティブ話者レビュー未実施（依頼文・レビューシート：quality-control/native-review/。依頼は A-010 の承認後）
- [全言語] 動画ナレーションの人による試聴確認は未実施（自動検査のみ）
- [全言語] 法務ページは下書き（弁護士確認・事業者情報の記入が必要）
