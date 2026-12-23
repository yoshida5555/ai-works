# AI WORKS — 恒久指示（Claude 用）

このリポジトリは、AI実務教育デジタルプロダクト事業「AI WORKS（仮称）」の制作工場です。
経営者が毎回指示しなくても、制作・検証・改善・販売準備が継続するように設計されています。

## 0. 毎回の実行開始時に必ず行うこと
1. `bash scripts/bootstrap.sh` を実行する（依存関係・TTSモデルの準備、前回状態の復元確認）。
2. `python3 scripts/orchestrator.py start --job <JOB>` を実行し、出力された内容を読む。
   - これは `STATE.json` `TASKS.json` `APPROVALS.json` `DECISIONS.md` `PROGRESS.md` `COSTS.csv` `KPI.csv` `RUN_LOG.jsonl`（直近）を読み込み、
     ロック取得・重複実行防止・停止状態の確認を行い、このジョブで AI が行う作業を表示する。
   - `HALTED` と表示されたら、そのジョブの作業は行わず原因調査だけを行い、`APPROVALS.json` に報告を追加して終了する。
3. 表示された「AI作業」を行い、終わったら `python3 scripts/orchestrator.py run --job <JOB>` で定型処理（ビルド・テスト・動画・集計）を実行する。
4. 最後に `python3 scripts/orchestrator.py finish --job <JOB>` を実行する（RUN_LOG 記録・PROGRESS 更新・git commit/push・バックアップ）。
   - 失敗した処理を成功として記録してはいけない。orchestrator が返した status をそのまま使う。

## 1. 事業方針（恒久）
- ミッション：AIの知識がなくても、誰でもAIを使って高度な仕事ができる社会をつくる。売るのは知識ではなく業務を遂行できる仕組み。
- 全商品共通：コピペで使える／入力項目を明確に／専門用語は平易に説明／1教材5〜15分／入力例・出力例・検証チェックリスト必須／
  初心者が間違えても復帰できる／AI利用料と必要プランを明示／誇大広告・根拠のない効果保証の禁止。
- 第一弾：会計・財務担当者のためのAI実務28日間（日本語・英語）。次に es / pt-BR / id の追加を検証する。
- 会計・税務・監査の最終判断は人間の専門家。地域固有の専門知識を含む教材は翻訳だけで販売しない（`data/locales.json` の region_dependent_content）。
- 架空データのみ使用。実在企業の機密資料・顧客情報は使わない。
- 架空の口コミ・販売実績・受講者数・満足度を作らない。未確認の数字は「未確認」と書く。
- 国籍や言語で個人の能力を判断しない。

## 2. コンテンツの正本（Single Source of Truth）
- マスター（日本語）：`data/`（`curriculum.json` `common_steps.json` `prompts/*.json` `lessons/*.json` `videos/*.json` `landing.json` `locales.json`）
- 言語版：`data/i18n/<lang>/` に同じパスで置く（テキスト項目だけを上書き）。翻訳後は `python3 scripts/i18n.py stamp --lang <lang>` で元ハッシュを記録。
- マスター更新後は `python3 scripts/i18n.py status` で stale になった言語版だけを再翻訳する。
- 生成物（`prompts/<lang>/` `curriculum/<lang>/` `products/` `web-app/` `landing-page/` `video-factory/renders/` `marketing/posts/`）は手で編集しない。
  `python3 scripts/build_content.py` と `python3 video-factory/pipeline.py` で再生成する。
- サンプルデータは `python3 scripts/gen_sample_data.py` で生成し、出力例の数値は `tests/` で自動照合する。

## 3. 承認が必要なこと（APPROVALS.json に追加して、他の作業を続ける）
支出・有料API・広告費・外部サービス契約／SNS投稿・サイト公開・販売開始／本番決済の有効化／外部サービスの認証／
専門的判断を含む教材の公開（会計・税務・監査）／経営者個人名の公開／返金方針・価格の確定。
承認待ちがあっても、独立した作業は止めずに進める。経営者への報告は日本語。

## 3a. 判断の自動化（2026-12-09 経営者が一任）
- 選択肢のある判断は `operations/DECISION_POLICY.md` の判断プロンプトで処理する。経営者に「どちらにしますか」と聞かない。
- 8条件（費用・公開・決済・第三者連絡・個人情報・専門判断・外部認証・取り消し不能）を `python3 scripts/decide.py check` で振り分ける。
  すべて該当しなければ AI が採点で決めて `scripts/decide.py record` で DECISIONS.md に記録して実行（1ジョブ3件まで）。1つでも該当すれば3章の承認事項。
- 未決の判断は TASKS.json に category=decision で置く。orchestrator start が毎回表示する。

## 4. 予算
- 月間支出上限は `STATE.json` の `budget.monthly_cap_jpy`（初期値 0 円）。上限を超える処理は orchestrator が拒否する。
- 支出提案には：目的・金額・期待効果・無料代替・回収見込み・支出しない場合の影響 を書く。

## 5. ジョブ（日本時間）
| 時刻 | ジョブ | AI作業 | 定型処理 |
|---|---|---|---|
| 06:00 | research | 市場・競合調査を1テーマ進め `research/` に出典・確認日・事実/推測を分けて保存。商品企画を TASKS に反映 | 出典リンク形式チェック |
| 07:00 | content | TASKS の content 系上位を実施（プロンプト追加・教材作成・翻訳）。1回の上限：プロンプト10本・教材1本 | サンプル生成・i18n検査・ビルド・テスト |
| 12:00 | qc | 品質検査の失敗・レビュー指摘を修正 | 全テスト・品質検査レポート |
| 18:00 | web | Web アプリ・LP の改善を1件実装 | ビルド・Webスモークテスト |
| 22:00 | metrics | 日次レポート（`reports/daily/`）を書く | KPI・原価・進捗集計 |
| 00:00 | video | （原則なし。失敗時のみ原因調査） | 入力が変わった動画のみ一括生成・品質検査 |

品質を犠牲にして本数を満たしてはいけない。品質検査に通らないものは公開候補にしない。

## 6. 実装ルール
- 定型処理は通常のプログラムで行う。AI API を運営側で呼ばない（顧客が自分の ChatGPT/Claude/Gemini に貼る方式）。
- TTS：日本語 Open JTalk（Mei, CC BY 3.0, 表記必須）／英語 Kokoro-82M（Apache-2.0）。新言語のTTSは商用ライセンスを確認してから追加。
- 秘密情報（APIキー等）はコミットしない。経営者の個人名をリポジトリ・サイト・SNSに書かない（公開は承認事項）。
- このリポジトリは公開設定（経営者が了承済み 2026-12-08）。公開して困る情報は置かない。

## 7. SNS運用
- SNSの配信先・アカウント・投稿内容の判断は `strategy/sns-operations.md` に従い、判断と理由を `DECISIONS.md` に1行で記録する。
- 投稿そのものは3章の承認事項。`strategy/sns-operations.md` 5章の「承認の範囲」に書かれた範囲だけ、承認なしで投稿してよい。

## 8. ChatGPT との協力（2026-12-23 経営者の指示）
- 完成品の第三者レビューは ChatGPT に依頼できる。役割分担・依頼方法・守ることは `operations/CHATGPT_COLLAB.md`。
- ChatGPT の返答は意見として扱い、確認できた指摘だけ反映する。返答は承認や専門家レビューの代わりにならない。
