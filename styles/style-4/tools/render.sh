#!/usr/bin/env bash
# Render laju Style 4: 4 worker + headless-shell (~2 fps berbanding ~0.7 fps mod lalai).
# Guna: styles/style-4/tools/render.sh <folder hf> <draft|high> <output.mp4>
# Jalankan di latar (3–8 minit) dan JANGAN serentak dengan `check`.
set -euo pipefail
[ $# -eq 3 ] || { echo "Guna: $0 <folder hf> <draft|high> <output.mp4>" >&2; exit 2; }
OUT=$(realpath -m "$3")
W=${WORKERS:-$(nproc)}; [ "$W" -gt 4 ] && W=4
SH=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell 2>/dev/null | tail -1 || true)
if [ -n "$SH" ]; then
  export PUPPETEER_EXECUTABLE_PATH="$SH" CHROME_PATH="$SH" CHROME_BIN="$SH" PRODUCER_HEADLESS_SHELL_PATH="$SH" HYPERFRAMES_BROWSER_PATH="$SH"
fi   # tiada headless-shell → pelayar lalai (lebih perlahan)
cd "$1"
exec node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs render -q "$2" --workers "$W" -o "$OUT"
