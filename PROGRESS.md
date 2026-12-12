# 開発進捗

## Phase 記録（2026-12-08 初回実行）
- Phase 1 環境確認・市場調査：完了（Python 3.13 / Node 22 / FFmpeg / Chrome / 日本語・英語TTS）。調査は research/ に保存。SNS・Udemyの定量データは未取得。
- Phase 2 商品設計：完了（strategy/）。
- Phase 3 教材・プロンプト：Day 1〜3（日英）・プロンプト10種（日英）・サンプルデータ（日英）完了。Day 4〜28 は未作成。
- Phase 4 動画：パイプライン実装済み。ショート日英各3本・解説動画日英各3本を生成（結果は quality-control/latest.md）。
- Phase 5 Web：プロンプトライブラリWebアプリMVP（日英・言語別URL）。購入・会員認証・サーバー集計は未実装。
- Phase 6 LP：日英LP・法務ページ下書き。決済は未接続（承認待ち）。
- Phase 7 品質検査：自動検査を実装・実行。専門家・ネイティブ・実地検証は人のレビュー待ち。
- Phase 8 需要検証準備：無料PDF（日英）完成。配布チャネルは承認待ち。
- Phase 9 承認事項：APPROVALS.json に整理。

## 実行履歴（自動追記）
- 2026-12-09 00:55 JST `video` → **failed** 初回: QC不合格7本の修正後再生成
- 2026-12-09 00:56 JST `video` → **failed** QC不合格2本の修正後再生成
- 2026-12-09 00:57 JST `video` → **failed** en short-d01 はみ出し修正
- 2026-12-09 00:57 JST `web` → **succeeded** 初回: ビルドとWebスモークテスト
- 2026-12-09 00:58 JST `qc` → **failed** 初回: 全テストと品質検査レポート
- 2026-12-09 00:59 JST `video` → **succeeded** 文字の自動縮小（多言語のはみ出し対策）を追加
- 2026-12-09 00:59 JST `qc` → **succeeded** 動画全12本合格後の品質検査
- 2026-12-09 01:00 JST `web` → **succeeded** LPのスマホ幅で長い英単語のはみ出し対策（CIで検出）
- 2026-12-09 01:02 JST `metrics` → **succeeded** scheduled run (fresh session) verification
- 2026-12-09 05:50 JST `research` → **succeeded** T-006 一次データ第1回：ITUネット利用率・AI3社提供国・Stripe対応国
- 2026-12-09 07:01 JST `content` → **succeeded** Day 4 教材（契約書読解・日英）とプロンプト ACC-011〜015（日英）、サンプル契約書、数値照合テスト6件を追加
- 2026-12-09 11:52 JST `qc` → **succeeded** T-003 実地検証の手順書・検証票自動生成・log.csv様式・qc集計を追加、プロンプト本数の固定表記を解消、A-008追加
- 2026-12-09 17:48 JST `web` → **succeeded** T-010 GitHub Pages公開準備：scripts/build_site.py（dist/site生成・有料Day本文と解説動画の除外・リンク/容量/混入検査・preview noindex・public はA-007承認必須）、デプロイ雛形 operations/pages（未有効化）、web_smokeに公開用サイト検査を追加（83/83）
- 2026-12-09 21:54 JST `metrics` → **succeeded** 日次レポート更新：Day4・ACC-015まで、承認待ち8件、支出0円
- 2026-12-10 00:13 JST `video` → **succeeded** 
- 2026-12-10 05:51 JST `research` → **succeeded** T-006 一次データ第2回：国連人口・推定ネット利用者数・日本からの越境決済（Stripe Managed Payments の対象・税務代行範囲・手数料）
- 2026-12-10 07:02 JST `content` → **succeeded** Day 5 教材（Excel関数と検算・日英）とプロンプト ACC-016〜020（異常値・資金繰り・Power Query・ダッシュボード・予算／日英）、資金繰り予定サンプル、数値照合テスト6件を追加。T-002完了
- 2026-12-10 11:53 JST `qc` → **succeeded** T-014 逆翻訳チェック（重要56項目・qc集計に追加）とネイティブレビュー依頼文・全文シート自動生成、A-010追加。ACC-002の5つの箱の番号食い違い（フォーム③材料 vs 本文⑤材料）を日英で修正、英語版の訳抜け3件を補正
- 2026-12-10 17:49 JST `web` → **succeeded** T-009 利用状況・フィードバックの匿名集計：件数のみの要約（privacy.js・同意初期オフ・送信内容表示・伏せ字・未接続時は通信ゼロ）、admin書き出し、scripts/usage_aggregate.py（厳密検査・少数セル非表示）、テスト追加（Webスモーク+11項目×4、単体4件）、A-011追加
- 2026-12-10 21:53 JST `metrics` → **succeeded** 日次レポート 2026-12-10：Day5・ACC-020まで、動画7本/言語合格、承認待ち11件、支出0円
- 2026-12-11 00:20 JST `video` → **failed** 動画再生成4本中3本合格（ja/en explainer-d02、en explainer-d05）、ja explainer-d05 は尺超過(350.6秒>330秒)で不合格→T-016追加
- 2026-12-11 05:54 JST `research` → **succeeded** T-006 一次データ第3回：国別の生成AI利用率（Microsoft AI Diffusion 2026 Q1・Q2公表分、11か国）と推定利用者数の目安、スコア表のAI教育需要欄に補助指標として反映
- 2026-12-11 07:06 JST `content` → **succeeded** Day 6 教材（銀行明細の表記ゆれ整形・日英、ACC-013連携、チェックリスト数値テスト追加）と T-016 修正（Day 5 文短縮で ja explainer-d05 317.2秒・合格、explainer-d06 ja/en も事前生成し合格）
- 2026-12-11 11:50 JST `qc` → **succeeded** Day 6 の逆翻訳チェック3項目を記録（59/59・要修正0）。自動検査すべて合格（Webスモーク119/119、動画 ja/en explainer-d05・d06 合格）。Day 5・6 は会計判断を含まないため専門家レビュー対象外を確認、新規承認事項なし
- 2026-12-11 17:48 JST `web` → **succeeded** T-017 学習データの書き出し・読み込み・消去（#/mydata）：進捗・お気に入り・ご意見をJSONで保存/復元（重複なし・不正項目は読み飛ばし・購入状態/利用ログ/同意は読み込まない・通信なし）、消去は画面内2段階確認。Webスモーク159/159
- 2026-12-11 21:53 JST `metrics` → **succeeded** 日次レポート 2026-12-11：Day6・動画9本/言語合格、00:20 video失敗(ja d05尺超過)は07:06に解消、承認待ち11件、支出0円
- 2026-12-12 00:12 JST `video` → **succeeded** 入力変更なし：再生成0本。既存18本（ja/en 各9本）すべて品質検査合格
- 2026-12-12 05:54 JST `research` → **succeeded** T-006 一次データ第4回：購買力（1人当たりGDP PPP、IMF WEO 2026年10月版、11か国・日本比）を二次出典2件一致で取得（IMF原本は接続不可で未照合）。統計付録PDFに国別値なしを確認。スコア表の支払意思欄に補助指標として反映
- 2026-12-12 07:04 JST `content` → **succeeded** Day 7 教材（AI出力の検証・ハルシネーション対策、日英、ACC-010連携、月次損益9・10月で前月比6.25%・営業利益減460,500・人件費不変を照合するテスト追加、専門家レビュー待ちA-002に追加）。解説動画 explainer-d07 を事前生成し日英とも品質検査合格（ja 275.3秒・en 256.9秒）。T-001 完了
- 2026-12-12 11:50 JST `qc` → **succeeded** Day 7 の逆翻訳チェック3項目を記録（62/62・要修正0）。自動検査すべて合格（Webスモーク159/159、動画 ja/en 各10本合格、explainer-d07 含む）。専門判断が必要な新規項目なし（Day 7 は A-002 に含まれ済み）
