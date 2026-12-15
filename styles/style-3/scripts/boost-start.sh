#!/usr/bin/env bash
# Kuatkan perkataan pertama yang lembut (RNNoise menenggelamkannya). Jalankan SELEPAS build.py.
# Guna:  bash styles/style-3/scripts/boost-start.sh <W> <splice> <word_from> <word_to> [gain]
#   <W>         work/<nama>  (ada raw.mp4 dan hf/voice.m4a)
#   <splice>    masa ASAL (s) untuk sambung semula ke suara denoise — pilih jeda (energy.py), cth 1.00
#   <word_from> <word_to>  perkataan lembut (masa asal), cth 0.10 0.32
#   [gain]      gandaan linear perkataan itu (default 2.8 ≈ +9 dB)
# 0–splice diambil dari audio TANPA denoise (highpass/lowpass + loudnorm sama), bunyi sebelum/selepas perkataan
# itu (sehingga +0.10 s) diperlahankan supaya bising latar tak naik. voice.m4a asal disimpan di <W>/voice_orig.m4a.
set -euo pipefail
W=$1; SP=$2; A=$3; B=$4; G=${5:-2.8}
[ -f "$W/voice_orig.m4a" ] || cp "$W/hf/voice.m4a" "$W/voice_orig.m4a"
ffmpeg -v error -y -i "$W/raw.mp4" -vn -af "highpass=f=80,lowpass=f=12000,loudnorm=I=-14:TP=-2" \
  -ar 48000 -ac 2 -c:a aac -b:a 192k "$W/voice_nodn.m4a"
C=$(python3 -c "print(round($B+0.10,3))")
ffmpeg -v error -y -i "$W/voice_nodn.m4a" -i "$W/voice_orig.m4a" -filter_complex \
  "[0:a]atrim=0:$SP,asetpts=PTS-STARTPTS,volume='if(lt(t,$A),0.2,if(lt(t,$B),$G,if(lt(t,$C),0.3,1)))':eval=frame,alimiter=limit=0.79[a];[1:a]atrim=$SP,asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[o]" \
  -map "[o]" -ar 48000 -ac 2 -c:a aac -b:a 192k "$W/hf/voice.m4a"
echo "-> $W/hf/voice.m4a (semak: python3 -I styles/style-3/scripts/energy.py <wav> 0 $SP)"
