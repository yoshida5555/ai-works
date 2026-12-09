# GitHub Pages 公開準備（T-010）

**状態：準備のみ完了。公開していない。** 公開は APPROVALS.json の A-007 承認後。

## いつでも実行してよいこと（preview）
```
python3 scripts/build_site.py      # dist/site/ に公開用一式を作り、quality-control/site_readiness.md に結果を出す
```
- 全ページに `noindex`、robots.txt は全拒否。dist/ はコミットしない（.gitignore）。
- 有料 Day の本文と解説動画は公開用データから除外（目次とロック画面だけ残す）。admin.html・有料教材ファイルは含めない。
- 壊れたリンク・サイト外への相対リンク・非公開ファイルの混入・容量（1GB / 1ファイル50MB目安）を自動検査。
- web ジョブ（18:00）で毎回実行し、tests/web_smoke.py で実ブラウザ確認する。

## 公開前に必要な承認（未承認なら公開しない）
- A-007 Webアプリ・LPの公開
- A-005 特定商取引法表記の事業者情報（未記入のまま公開しない）
- A-006 価格・返金方針の確定
- A-002 会計教材の専門家レビュー（無料 Day 1〜2 を含む）

## 要判断（T-008 で扱う）
- 有料プロンプト（`free: false`）の本文は、現在の Web アプリ設計では誰でも閲覧できる。販売前に保護方法（会員認証・PDF限定など）を決める。

## 承認後の有効化手順（経営者または承認後の作業者）
1. リポジトリ Settings → Pages → Source を「GitHub Actions」にする（外部サービス設定のため承認事項）。
2. Settings → Variables に `PAGES_BASE_URL` を設定。
3. `operations/pages/deploy-pages.yml.template` を `.github/workflows/deploy-pages.yml` にコピー。
4. Actions から手動実行（workflow_dispatch）。`build_site.py --mode public` は A-007 が approved でないと失敗する。
