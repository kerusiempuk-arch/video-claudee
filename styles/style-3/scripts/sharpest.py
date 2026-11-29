"""Cari frame paling TAJAM (kurang kabur) untuk cover.
Guna: python3 -I sharpest.py <video> <dari_s> <hingga_s> [langkah_s=0.1]
Cetak 8 masa terbaik (skor tepi tinggi = lebih tajam). Pilih yang produk + muka jelas, semak dengan mata."""
import io, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter

vid, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
step = float(sys.argv[4]) if len(sys.argv) > 4 else 0.1
res, t = [], a
while t <= b + 1e-6:
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", vid, "-frames:v", "1",
                          "-vf", "scale=540:-1", "-f", "image2pipe", "-vcodec", "png", "-"],
                         capture_output=True).stdout
    if png:
        g = Image.open(io.BytesIO(png)).convert("L").filter(ImageFilter.FIND_EDGES)
        res.append((float(np.asarray(g, dtype=float).var()), round(t, 2)))
    t += step
for s, t in sorted(res, reverse=True)[:8]:
    print(f"t={t:6.2f}  tajam={s:7.1f}")
