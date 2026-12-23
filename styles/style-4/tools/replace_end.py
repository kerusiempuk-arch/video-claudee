"""Ganti hujung ayat yang tak jelas (angin / berpaling, cth. "di beg kuning") dengan sebutan owner dari video lain.
Owner mesti setuju dahulu. Hasilnya video asal + audio baru – guna sebagai RAW untuk build.py dan cover.py.

  python3 -I styles/style-4/tools/replace_end.py <raw.mp4> <video_lain.mp4> <masa_raw> <masa_lain> <panjang> <out.mp4>
  cth.: ... raw.mp4 paip.mp4 30.14 41.34 0.68 raw_fix.mp4

masa_raw / masa_lain = titik yang SAMA dalam kedua-dua ayat (jeda tepat sebelum "di"); semak spektrogram kedua-duanya.
Kekuatan disamakan ikut 0.36 s sebelum titik sambung (perkataan sama, "dapatkan", jalur 500–4000 Hz).
Audio asal selepas titik sambung dibuang (senyap), jadi guna hanya untuk ayat TERAKHIR.
"""
import os, subprocess, sys, tempfile
import numpy as np

SR = 48000


def load(p):
    b = subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(b, np.float32).astype(float)


def level(x):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < 500) | (f > 4000)] = 0
    return np.sqrt(np.mean(np.fft.irfft(X, len(x)) ** 2)) + 1e-9


raw, donor, ta, tb, dur, out = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:6]), sys.argv[6]
if os.path.abspath(raw) == os.path.abspath(out):
    sys.exit("out mesti fail lain daripada raw")
o, d = load(raw), load(donor)
a, b, n, ref, x, fade = (int(v * SR) for v in (ta, tb, dur, 0.36, 0.02, 0.08))
if a < ref or b < ref or n <= fade or a >= len(o) or b + n > len(d):
    sys.exit("masa di luar video")
gain = float(np.clip(level(o[a - ref:a]) / level(d[b - ref:b]), 0.25, 4))
seg = d[b:b + n] * gain
seg[-fade:] *= np.linspace(1, 0, fade)
seg = seg[:len(o) - a]
if len(seg) < n:
    print("! klip lebih panjang daripada video – hujungnya terpotong")
new = np.zeros(len(o))
new[:a] = o[:a]
w = np.linspace(0, 1, x)
new[a:a + len(seg)] = seg
new[a:a + x] = o[a:a + x] * (1 - w) + seg[:x] * w
with tempfile.NamedTemporaryFile(suffix=".f32") as t:
    t.write(np.clip(new, -1, 1).astype(np.float32).tobytes())
    t.flush()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", t.name,
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", out], check=True)
print(f"gain {20 * np.log10(gain):.1f} dB, klip {ta:.2f}–{ta + len(seg) / SR:.2f}s -> {out}")
