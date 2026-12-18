#!/usr/bin/env bash
# Semak duplikat SEBELUM muat turun (peraturan owner, semua style).
# Guna: tools/check_dup.sh "<link Google Drive atau ID>"
# Semak ID Drive dalam: fail tempatan + origin/main + SEMUA cabang remote (sesi lain).
# Keluar 1 + senarai projek kalau ID dah wujud → BATALKAN edit (jangan muat turun).
set -u
arg="${1:?guna: tools/check_dup.sh <link|ID>}"
id=$(printf '%s' "$arg" | sed -nE 's#.*/d/([A-Za-z0-9_-]+).*#\1#p; s#.*[?&]id=([A-Za-z0-9_-]+).*#\1#p' | head -1)
[ -z "$id" ] && id="$arg"
cd "$(git rev-parse --show-toplevel)"
git fetch -q origin 2>/dev/null || echo "# amaran: git fetch gagal – semakan remote mungkin lapuk" >&2
hits=$( { grep -rl -- "$id" styles/*/projects/ 2>/dev/null
          git grep -l -- "$id" $(git for-each-ref --format='%(refname)' refs/remotes/origin) -- 'styles/*/projects/*' 2>/dev/null
        } | sed -E 's#^refs/remotes/##' | sort -u )
if [ -n "$hits" ]; then
  echo "DUPLIKAT: ID $id dah pernah diedit → BATALKAN, jangan edit lagi:"
  echo "$hits" | sed 's/^/  /'
  exit 1
fi
echo "OK: ID $id belum pernah diedit."
