#!/usr/bin/env bash
# Untuk video yang bunyi latarnya kuat (gosok kuali, air, kipas): cari jeda & ayat pada audio yang
# DIBERSIHKAN (RNNoise) – senyap pada audio asal tak dikesan sebab bunyi latar.
# Guna: speech-islands.sh <video> <outdir>
# Output: <outdir>/clean16.wav, <outdir>/islands.txt ("mula tamat: teks" setiap pulau suara) dan senarai di skrin.
# Masukkan senyap antara pulau yang tak perlu ke REMOVE; semak sempadan dengan energy.py <outdir>/clean16.wav.
set -euo pipefail
vid="$1"; out="$2"; mkdir -p "$out"
RNN=~/.cache/style1/cb.rnnn
[ -f "$RNN" ] || { mkdir -p "$(dirname "$RNN")"; curl -sSL -o "$RNN" https://raw.githubusercontent.com/GregorR/rnnoise-models/master/conjoined-burgers-2018-08-28/cb.rnnn; }
B=/root/.cache/hyperframes/whisper/whisper.cpp/build/bin
M=/root/.cache/hyperframes/whisper/models/ggml-small.bin
ffmpeg -nostdin -v error -y -i "$vid" -vn -af "highpass=f=80,arnndn=m=$RNN,lowpass=f=12000" -ar 16000 -ac 1 "$out/clean16.wav"
python3 -I - "$out/clean16.wav" > "$out/list.txt" <<'PY'
import wave, array, math, sys
w = wave.open(sys.argv[1]); p = array.array('h', w.readframes(w.getnframes())); h = 480
db = [20 * math.log10(math.sqrt(sum(v * v for v in p[i:i + h]) / len(p[i:i + h])) / 32768 + 1e-9) for i in range(0, len(p), h)]
isl, st = [], None
for i, v in enumerate([x >= -45 for x in db] + [False]):
    t = i * h / 16000
    if v and st is None: st = t
    if not v and st is not None: isl.append([st, t]); st = None
m = []
for a, b in isl:
    if m and a - m[-1][1] < 0.25: m[-1][1] = b
    else: m.append([a, b])
for a, b in m:
    if b - a > 0.12: print(f"{a:.2f} {b:.2f}")
PY
: > "$out/islands.txt"
# ffmpeg/whisper mesti -nostdin / </dev/null dalam gelung, kalau tak ia makan senarai.
while read -r a b; do
  ffmpeg -nostdin -v error -y -ss "$(python3 -c "print(max(0,$a-0.08))")" -to "$(python3 -c "print($b+0.08)")" \
    -i "$out/clean16.wav" -af apad=pad_dur=1 "$out/isl.wav"
  t=$(LD_LIBRARY_PATH=$B $B/whisper-cli -m "$M" -f "$out/isl.wav" -l ms -nt --prompt "Haa, okay." </dev/null 2>/dev/null | tr -d '\n')
  echo "$a $b:$t" | tee -a "$out/islands.txt"
done < "$out/list.txt"
