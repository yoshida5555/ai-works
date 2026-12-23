#!/usr/bin/env bash
# ChatGPT（Codex CLI・ChatGPTプラン枠）に依頼文と材料を渡し、返答を保存する。
# 使い方: bash scripts/ask_chatgpt.sh <依頼文.md> <出力先.md> [材料ファイル(.md/.txt/.csv/.pdf)...]
# ルール: operations/CHATGPT_COLLAB.md
# 終了コード: 0=成功 2=引数の誤り 3=接続情報がない 4=接続情報が古い 5=返答が得られなかった
set -euo pipefail

[ $# -ge 2 ] || { echo "使い方: $0 <依頼文.md> <出力先.md> [材料...]" >&2; exit 2; }
request=$1; out=$2; shift 2
for f in "$request" "$@"; do [ -f "$f" ] || { echo "ファイルがありません: $f" >&2; exit 2; }; done
[ -n "${CODEX_AUTH_JSON_B64:-}" ] || { echo "CODEX_AUTH_JSON_B64 がありません。クラウド環境「CODEX」で実行してください。" >&2; exit 3; }

work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
export CODEX_HOME="$work/home"; mkdir -p "$CODEX_HOME" "$work/empty"
(umask 077; printf '%s' "$CODEX_AUTH_JSON_B64" | base64 -d > "$CODEX_HOME/auth.json")
unset CODEX_AUTH_JSON_B64

# 古い接続情報を使うと Codex が更新を行い、同じ情報を使う他の環境が切れることがあるため、手前で止める。
python3 - "$CODEX_HOME/auth.json" <<'PY' || exit 4
import datetime as dt, json, sys
last = json.load(open(sys.argv[1])).get("last_refresh")
if not last:
    sys.exit("接続情報に更新日時がありません。")
age = dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(last[:19] + "+00:00")
print(f"接続情報の更新から {age.days} 日", file=sys.stderr)
if age.days >= 7:
    sys.exit("接続情報が7日以上前のものです。環境「CODEX」の CODEX_AUTH_JSON_B64 の更新が必要です。")
PY

{
  cat "$request"
  for f in "$@"; do
    printf '\n\n===== 材料: %s =====\n' "$(basename "$f")"
    case "$f" in *.pdf) pdftotext -layout "$f" - ;; *) cat "$f" ;; esac
  done
} > "$work/input.txt"

command -v codex >/dev/null || npm install -g --silent @openai/codex >&2
mkdir -p "$(dirname "$out")"
# 読み取り専用・空のフォルダで実行（リポジトリの変更やコマンドの実行は依頼しない）
timeout 900 codex exec --sandbox read-only --skip-git-repo-check --cd "$work/empty" \
  --output-last-message "$work/answer.md" - < "$work/input.txt" > "$work/log.txt" 2>&1 || {
    echo "ChatGPT への依頼に失敗しました:" >&2; tail -15 "$work/log.txt" >&2; exit 5; }
[ -s "$work/answer.md" ] || { echo "返答が空でした:" >&2; tail -15 "$work/log.txt" >&2; exit 5; }
cp "$work/answer.md" "$out"
echo "保存しました: $out（$(codex --version)、$(grep -m1 -i '^model:' "$work/log.txt" || echo 'model: 不明')）"
