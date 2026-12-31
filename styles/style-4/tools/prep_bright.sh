#!/usr/bin/env bash
# Sediakan salinan RAW: 30 fps + bahagian gelap dicerahkan (dinding cerah, muka gelap). Suara tidak disentuh.
# Guna: styles/style-4/tools/prep_bright.sh raw.mp4 raw_b.mp4 [--no-bright | --soft]
#   --soft = cerah lembut (muka gelap depan jubin/dinding PUTIH – kecerahan penuh jadi pudar)
# Kemudian guna raw_b.mp4 sebagai RAW untuk build + cover, dan BRIGHTEN = None dalam config projek.
set -euo pipefail
[ $# -ge 2 ] || { sed -n 2,5p "$0"; exit 1; }
vf="fps=30"
case "${3:-}" in
  --no-bright) ;;
  --soft) vf="$vf,curves=all='0/0 0.1/0.135 0.3/0.36 0.6/0.62 1/0.98',eq=saturation=1.06" ;;
  *) vf="$vf,curves=all='0/0 0.1/0.16 0.3/0.40 0.6/0.67 1/1',eq=saturation=1.15" ;;
esac
ffmpeg -v error -y -i "$1" -vf "$vf" -c:v libx264 -preset veryfast -crf 14 -g 15 -pix_fmt yuv420p -c:a copy "$2"
echo "-> $2"
