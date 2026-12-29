#!/usr/bin/env bash
# Jalan SELEPAS build.py: tajuk 9 & 10 ("Ada cangkuk." / "Sangkut saja.") naik ke paras dada supaya cangkuk tak tertutup.
# Guna: naik_tajuk.sh <hf dir>
set -euo pipefail
for n in 9 10; do
  f="$1/compositions/head$n.html"
  grep -q 'top:1240px' "$f"
  sed -i "s/top:1240px/top:740px/; 0,/<\/style>/s//    #head$n-k, #head$n-t { text-shadow: 0 2px 6px rgba(0,0,0,.55), 0 4px 30px rgba(0,0,0,.65); }\n<\/style>/" "$f"
done
