#!/usr/bin/env bash
# Samakan kekuatan bunyi video akhir ke −14 LUFS (gambar tak disentuh).
# Usage: styles/style-4/tools/final_audio.sh <final.mp4> <hantar.mp4>
set -euo pipefail
IN="$1"; OUT="$2"
[ "$(realpath "$IN")" != "$(realpath -m "$OUT")" ] || { echo "output mesti fail lain" >&2; exit 1; }
lufs() { ffmpeg -hide_banner -nostats -i "$1" -vn -af ebur128 -f null - 2>&1 | awk '$1=="I:"{v=$2} END{print v}'; }
L=$(lufs "$IN"); G=$(awk -v l="$L" 'BEGIN{printf "%.1f", -14-l}')
ffmpeg -v error -y -i "$IN" -c:v copy -af "volume=${G}dB,alimiter=limit=0.84:level=false,aresample=48000" \
  -c:a aac -b:a 192k -movflags +faststart "$OUT"
echo "$L LUFS -> $(lufs "$OUT") LUFS (gain ${G} dB)"
