#!/usr/bin/env bash
# portable_toilet2: "Por-" di saat pertama terlalu perlahan selepas RNNoise.
# Jalankan SELEPAS build.py: ganti 0.60–1.20 s voice.m4a dengan audio asal (tanpa denoise) ×2.2.
# Usage: portable_toilet2_voicefix.sh work/<nama>/raw.mp4 work/<nama>/hf
set -euo pipefail
RAW="$1"; HF="$2"
[ -f "$HF/voice_denoised.m4a" ] || cp "$HF/voice.m4a" "$HF/voice_denoised.m4a"
W='min(1,max(0,(t-0.60)/0.03))*min(1,max(0,(1.20-t)/0.04))'
ffmpeg -v error -y -i "$HF/voice_denoised.m4a" -i "$RAW" -filter_complex \
 "[0:a]volume='1-$W':eval=frame[v];[1:a]highpass=f=80,lowpass=f=12000,aresample=48000,aformat=channel_layouts=stereo,volume='2.2*$W':eval=frame[r];[v][r]amix=inputs=2:normalize=0:duration=first[a]" \
 -map "[a]" -c:a aac -b:a 192k "$HF/voice.m4a"
