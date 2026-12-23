#!/usr/bin/env bash
# Video ini sahaja: tikar hijau pucat → kapsyen dalam pil gelap supaya perkataan putih/hijau jelas.
# Usage: tikar_camping_post.sh <work_dir/hf>   (selepas build.py)
set -euo pipefail
f="$1/compositions/captions.html"
grep -q 'tikar-pil' "$f" || sed -i '0,/<\/style>/s//    \/* tikar-pil *\/ .cap { width: max-content !important; left: 50% !important; transform: translateX(-50%); padding: 0 34px; border-radius: 24px; background: rgba(20,24,30,.78); }\n  <\/style>/' "$f"
# CTA: gelapkan lagi bahagian bawah supaya kicker/nama hijau jelas atas kain hijau pucat
sed -i 's/rgba(0,0,0,.05) 40%/rgba(0,0,0,.12) 40%/; s/rgba(0,0,0,.45) 62%/rgba(0,0,0,.66) 58%/; s/rgba(0,0,0,.70) 100%/rgba(0,0,0,.80) 100%/' "$1/compositions/cta.html"
