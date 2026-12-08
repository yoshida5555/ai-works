# AI WORKS — AI実務教育デジタルプロダクト制作工場

「AIの知識がなくても、誰でもAIを使って高度な仕事ができる社会をつくる。」

職種・業務・言語を構造化データ（`data/`）に追加すると、教材・プロンプト・動画・Webアプリ・LP・PDF を自動生成し、
品質検査・記録・バックアップまで無人で回すためのリポジトリです。第一弾は **経理・財務担当者のためのAI実務28日間（日本語・英語）**。

## 成果物の場所・実行方法・確認方法
| 成果物 | 保存先 | 生成・実行 | 確認方法 |
|---|---|---|---|
| 競合・市場調査 | `research/2026-12-08_market-research.md` | research ジョブ | 出典URL・確認日・【事実】【推測】の区別 |
| 商品コンセプト・ブランド・価格 | `strategy/` | — | 文書を読む |
| 世界市場評価（枠組み） | `strategy/global-market-scoring.md` | research ジョブ | 未確認項目は未確定のまま |
| 28日カリキュラム | `data/curriculum.json` → `curriculum/{ja,en}/curriculum.md` | `python3 scripts/build_content.py` | 28日分あるか |
| Day 1〜3 教材（Web・PDF・Markdown） | `products/accounting/{ja,en}/day0N.{html,pdf,md}` | 同上 | PDFを開く／`tests/` |
| 実務プロンプト10種 | `data/prompts/` → `prompts/{ja,en}/PROMPTS.md`, `library.json` | 同上 | `python3 -m unittest discover -s tests` |
| 練習用サンプルデータ | `sample-data/{ja,en}/`（正解値 `expected.json`） | `python3 scripts/gen_sample_data.py` | テストで出力例と照合 |
| ショート動画（日英各3本）・解説動画（日英各3本） | `video-factory/renders/{ja,en}/*.mp4`（字幕・サムネ・manifest 同梱） | `python3 video-factory/pipeline.py --lang ja,en --all-shorts --all-explainers` | `*.manifest.json` の qc、`quality-control/latest.md` |
| 動画制作パイプライン | `video-factory/pipeline.py` | 同上 | 台本→絵コンテ→音声→字幕→レンダリング→品質検査→サムネ→投稿文 |
| 投稿文（タイトル・本文・ハッシュタグ・CTA・仮説） | `marketing/posts/{ja,en}/` | パイプラインが生成 | 公開は承認後 |
| プロンプトライブラリ Webアプリ MVP | `web-app/{ja,en}/index.html`、管理画面 `web-app/admin.html` | build_content.py | `python3 tests/web_smoke.py`（実ブラウザ・PC/スマホ） |
| 販売ランディングページ・法務ページ（下書き） | `landing-page/{ja,en}/` | build_content.py | ブラウザで開く。購入ボタンは無効（販売前） |
| 無料配布PDF | `products/accounting/{ja,en}/free/AIWORKS_free_prompts_{ja,en}.pdf` | build_content.py | PDFを開く |
| 品質検査結果 | `quality-control/latest.md` | `python3 quality-control/run_qc.py` | 自動検査＋人のレビュー待ち一覧 |
| 経営状態・タスク・承認待ち | `STATE.json` `TASKS.json` `APPROVALS.json` `DECISIONS.md` `PROGRESS.md` `COSTS.csv` `KPI.csv` `RUN_LOG.jsonl` | `scripts/orchestrator.py` | — |
| 経営報告 | `reports/` | metrics ジョブ | — |

## ローカルで見る
```bash
bash scripts/bootstrap.sh
python3 scripts/build_content.py
python3 -m http.server 8000   # → http://localhost:8000/web-app/ja/  /landing-page/ja/
```

## 無人運用
`CLAUDE.md` に恒久指示。Claude のスケジュール実行（日本時間 06/07/12/18/22/00 時）が各ジョブを起動し、
`scripts/orchestrator.py` がロック・リトライ・途中再開・連続失敗時の停止・支出上限・記録・git push・バックアップを行います。
GitHub Actions（`.github/workflows/ci.yml`）が push ごとにテストを実行します。

## クレジット
音声合成：Open JTalk / HTS Voice "Mei"（CC BY 3.0, 名古屋工業大学）、Kokoro-82M（Apache-2.0）。フォント：IPAゴシック（IPAフォントライセンス）、DejaVu Sans。
教材内の会社名・データはすべて架空です。
