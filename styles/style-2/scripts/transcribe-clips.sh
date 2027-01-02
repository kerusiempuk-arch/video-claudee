#!/usr/bin/env bash
# Transkripsi banyak klip pendek sekali gus: model dimuat sekali + konteks audio pendek (8 klip ~10 s).
# Guna: transcribe-clips.sh <a16k.wav> <prompt | -> <dari,hingga> [<dari,hingga> ...]     ("-" = tanpa --prompt)
# Klip maksimum ~11 s (-ac 640). Jangan jalankan serentak dengan whisper lain (berebut CPU, jadi jauh lebih perlahan).
set -euo pipefail
w="$1"; p="$2"; shift 2
d=$(mktemp -d); trap 'rm -rf "$d"' EXIT
B=/root/.cache/hyperframes/whisper/whisper.cpp/build/bin
M=/root/.cache/hyperframes/whisper/models/ggml-small.bin
fs=(); P=(); [ "$p" = - ] || P=(--prompt "$p")
for r in "$@"; do
  ffmpeg -nostdin -v error -y -ss "${r%,*}" -to "${r#*,}" -i "$w" -af "adelay=150,apad=pad_dur=0.8" -ar 16000 -ac 1 "$d/$r.wav"
  fs+=(-f "$d/$r.wav")
done
LD_LIBRARY_PATH=$B "$B/whisper-cli" -m "$M" "${fs[@]}" -l ms -ac 640 -bs 2 -bo 2 "${P[@]}" -otxt >/dev/null 2>&1
for r in "$@"; do echo "$r: $(tr -d '\n' < "$d/$r.wav.txt")"; done
