#!/usr/bin/env bash
# 実行環境の準備（毎回の開始時に実行。冪等）。新しいクラウドセッションでも数分で同じ環境になる。
# 注意: pipefail 下で `grep -q` を使うと上流が SIGPIPE で失敗扱いになるため、出力を捨てる形で判定する。
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -c "import pyopenjtalk, kokoro_onnx, playwright, fontTools, soundfile" 2>/dev/null || pip install -q -r requirements.txt
# 日本語辞書（初回のみダウンロード）
python3 -c "import pyopenjtalk; pyopenjtalk.g2p('テスト')" >/dev/null
# 英語TTSモデル（Kokoro-82M, Apache-2.0）
KD="${AIW_KOKORO_DIR:-/opt/tts}"; mkdir -p "$KD"
[ -s "$KD/kokoro-v1.0.onnx" ] || curl -sSL -o "$KD/kokoro-v1.0.onnx" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -s "$KD/voices-v1.0.bin" ] || curl -sSL -o "$KD/voices-v1.0.bin" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
command -v ffmpeg >/dev/null || { echo "ffmpeg missing" >&2; exit 4; }
CH="${AIW_CHROME:-/usr/bin/google-chrome}"; [ -x "$CH" ] || { echo "chrome missing at $CH" >&2; exit 4; }
fc-list | grep -i ipagothic >/dev/null || { echo "IPAGothic font missing (apt-get install fonts-ipafont-gothic)" >&2; exit 4; }
git config user.email >/dev/null || git config user.email "ai-works-bot@users.noreply.github.com"
git config user.name >/dev/null || git config user.name "AI WORKS bot"
echo "bootstrap ok"
