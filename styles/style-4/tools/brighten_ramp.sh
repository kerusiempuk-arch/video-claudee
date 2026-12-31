#!/usr/bin/env bash
# Cerahkan bahagian tertentu sahaja (kamera menggelap sendiri di tengah video), naik/turun lembut. Audio tidak disentuh.
# Guna: styles/style-4/tools/brighten_ramp.sh raw_b.mp4 raw_g.mp4 MULA,TAMAT,KUAT [MULA,TAMAT,KUAT ...]
#   masa ASAL (saat); KUAT = tambahan gamma 0.2–0.35; peralihan 0.8 s di dalam setiap hujung julat; julat jangan bertindih
# Tiada julat → cetak YAVG setiap 0.25 s sahaja, untuk cari bahagian yang jatuh gelap.
set -euo pipefail
[ $# -ge 1 ] || { sed -n 2,6p "$0"; exit 1; }
if [ $# -le 2 ]; then
  ffmpeg -v error -i "$1" -vf "fps=4,scale=270:-1,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-" -f null - \
    | awk -F= '/YAVG/{printf "%.2f:%d ",n/4,$2;n++} END{print ""}'
  exit
fi
in=$1; out=$2; shift 2; g="1"
for r in "$@"; do IFS=, read -r a b k <<<"$r"; g="$g+$k*clip(min((t-$a)/0.8,($b-t)/0.8),0,1)"; done
ffmpeg -v error -y -i "$in" -vf "eq=eval=frame:gamma='$g'" -c:v libx264 -preset veryfast -crf 14 -g 15 -pix_fmt yuv420p -c:a copy "$out"
echo "-> $out"
