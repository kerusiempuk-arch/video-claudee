"""Cari titik di mana "aa" yang melekat (tiada jeda) bertukar jadi perkataan, cth "aa walaupun".
Cetak setiap 20 ms: masa:aras dBFS/kadar lintas sifar (ZCR, sesaat). Vokal "aa" ZCR tinggi & rata; bila ZCR jatuh
mendadak (n-, w-, l-, m-) di situlah perkataan mula = tamat REMOVE. Banding dalam klip yang sama, bukan nilai mutlak.
Guna: python3 -I aa-split.py <a16k.wav> <dari_s> <hingga_s>"""
import sys, wave, array, math
w = wave.open(sys.argv[1]); sr = w.getframerate()
d = array.array("h", w.readframes(w.getnframes()))
lo, hi, H = float(sys.argv[2]), float(sys.argv[3]), 0.02
out = []
for i in range(round((hi - lo) / H)):
    t = lo + i * H
    s = d[int(t * sr):int((t + H) * sr)]
    if len(s) < 2:
        break
    db = 20 * math.log10(max(1, math.sqrt(sum(x * x for x in s) / len(s))) / 32768)
    zc = sum((a > 0) != (b > 0) for a, b in zip(s, s[1:])) / (len(s) / sr)
    out.append(f"{t:.2f}:{db:.0f}/{zc:.0f}")
print(" ".join(out))
