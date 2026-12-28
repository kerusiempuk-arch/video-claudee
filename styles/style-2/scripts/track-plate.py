"""Style 2 – kaburkan plat kenderaan kecil di latar bila KAMERA BANYAK BERGERAK / orang lalu di depan (blur-plate.py guna satu
kawasan latar tetap, tersasar bila orang masuk kawasan tu). Kerja pada video MENTAH, sebelum build.py. Perlu opencv-python-headless + numpy.

  python3 -I styles/style-2/scripts/track-plate.py <raw.mp4> <out.mp4> --ref 8.2 --at 352,637 \
      --auto 7.1,8.6 --auto 28.75,30.2,361,737 \
      --keys "10.05,519,548;10.2,534,573;10.4,549,604" --fixed 11.1,11.65,8,779,60,46

  --ref T --at x,y      saat (video ASAL) plat paling jelas + PUSAT plat (piksel 1080x1920)
  --auto a,b[,x,y]      julat masa: jejak automatik (padan templat sekitar plat). Boleh ulang. x,y = pusat plat pada saat a –
                        SELALU beri untuk julat yang tak mengandungi --ref (tanpa x,y jejak boleh bermula di tempat salah)
  --keys "t,x,y;..."    pusat plat secara manual (interpolasi) bila plat separuh terlindung (celah lengan). Boleh ulang
  --fixed a,b,x,y,w,h   kotak tetap, cth plat separuh di tepi bingkai. Boleh ulang
  --box w,h             saiz kotak kabur (lalai 62,32)      --tpl l,r,v  separuh saiz templat kiri, kanan, tegak (lalai 70,40,32)
Tamatkan julat sebelum kepala/baju menutup plat, supaya kabur tak kena muka. WAJIB semak helaian crop setiap ~0.15 s bagi tiap julat.
Contoh: projects/toilet_portable.py. Output guna sebagai RAW untuk build.py & make_cover.py.
"""
import argparse, json, subprocess
import cv2, numpy as np

nums = lambda s: [float(v) for v in s.split(",")]
ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("out")
ap.add_argument("--ref", type=float); ap.add_argument("--at", type=nums)
ap.add_argument("--auto", type=nums, action="append", default=[])
ap.add_argument("--keys", action="append", default=[])
ap.add_argument("--fixed", type=nums, action="append", default=[])
ap.add_argument("--box", type=nums, default=[62, 32]); ap.add_argument("--tpl", type=nums, default=[70, 40, 32])
a = ap.parse_args()
if a.auto and (a.ref is None or a.at is None):
    ap.error("--auto perlukan --ref dan --at")
W, H = 1080, 1920
r = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                               "-of", "json", a.raw], capture_output=True, text=True).stdout)["streams"][0]["r_frame_rate"]
FPS = float(r.split("/")[0]) / float(r.split("/")[1])


def frames(t0=None, t1=None, fmt="gray"):
    cut = [] if t0 is None else ["-ss", str(t0), "-t", str(t1 - t0)]
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", *cut, "-i", a.raw, "-vf", f"scale={W}:{H}", "-r", r,
                          "-f", "rawvideo", "-pix_fmt", fmt, "-"], stdout=subprocess.PIPE)
    ch = 1 if fmt == "gray" else 3; n = W * H * ch; i = 0
    while len(d := p.stdout.read(n)) == n:
        yield (t0 or 0) + i / FPS, np.frombuffer(d, np.uint8).reshape((H, W) if ch == 1 else (H, W, 3))
        i += 1


tracks = [np.array([nums(k) for k in s.split(";") if k.strip()]) for s in a.keys]
if a.auto:
    ref = list(frames(a.ref, a.ref + 1.5 / FPS))[0][1]
    x, y = map(int, a.at); l, rr, v = map(int, a.tpl)
    x0, y0 = max(0, x - l), max(0, y - v)
    tpl = ref[y0:y + v, x0:x + rr]
    for t0, t1, *seed in a.auto:
        F = list(frames(t0, t1))   # julat pendek (beberapa saat) – ~2 MB sebingkai
        th, tw = tpl.shape

        def find(g, near=None, R=60):   # carian penuh, atau +-R px dari kedudukan bingkai sebelah
            X0, Y0, X1, Y1 = (0, 0, W, H) if near is None else (max(0, near[0] - R), max(0, near[1] - R), min(W, near[0] + tw + R), min(H, near[1] + th + R))
            _, s, _, p = cv2.minMaxLoc(cv2.matchTemplate(g[Y0:Y1, X0:X1], tpl, cv2.TM_CCOEFF_NORMED))
            return s, (p[0] + X0, p[1] + Y0)
        if seed:                   # pusat plat pada bingkai pertama julat
            p0, k0 = (int(seed[0]) - x + x0, int(seed[1]) - y + y0), 0
        else:                      # mula dari bingkai paling yakin, jejak ke dua arah
            _, p0, k0 = max(find(F[i][1]) + (i,) for i in range(0, len(F), 6))
        P = {k0: find(F[k0][1], p0)}
        for step in (1, -1):
            k = k0 + step
            while 0 <= k < len(F):
                P[k] = find(F[k][1], P[k - step][1]); k += step
        sc = [P[k][0] for k in range(len(F))]
        L = [(F[k][0], P[k][1][0] + x - x0, P[k][1][1] + y - y0) for k in range(len(F))]
        L = np.array(L, float); M = L.copy()
        for i in range(len(L)):
            M[i, 1:] = np.median(L[max(0, i - 3):i + 4, 1:], axis=0)
        jump = np.abs(np.diff(M[:, 1:], axis=0)).max() if len(M) > 1 else 0
        print(f"auto {t0}-{t1}: skor min {min(sc):.2f}, lompatan max {jump:.0f} px, plat mula ({M[0,1]:.0f},{M[0,2]:.0f}) tamat ({M[-1,1]:.0f},{M[-1,2]:.0f}) – sahkan pada bingkai" + ("  ! SEMAK – mungkin tersasar, guna --keys" if jump > 25 else ""))
        tracks.append(M)


def blur(f, x, y, bw, bh):
    x0, x1, y0, y1 = max(0, int(x - bw / 2)), min(W, int(x + bw / 2)), max(0, int(y - bh / 2)), min(H, int(y + bh / 2))
    if x1 - x0 < 10 or y1 - y0 < 10:
        return
    p = f[y0:y1, x0:x1]; q = 4
    m = np.zeros(p.shape[:2], np.float32); m[q:-q, (0 if x0 == 0 else q):(None if x1 == W else -q)] = 1
    m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]
    f[y0:y1, x0:x1] = (cv2.GaussianBlur(p, (0, 0), 9) * m + p * (1 - m)).astype(np.uint8)


w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", r, "-i", "-",
                      "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "13",
                      "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], stdin=subprocess.PIPE)
for t, f in frames(fmt="bgr24"):
    hits = [(np.interp(t, k[:, 0], k[:, 1]), np.interp(t, k[:, 0], k[:, 2]), *a.box) for k in tracks if k[0, 0] <= t <= k[-1, 0] + 1 / FPS]
    hits += [(x, y, bw, bh) for t0, t1, x, y, bw, bh in a.fixed if t0 <= t <= t1]
    if hits:
        f = f.copy()
        for h in hits:
            blur(f, *h)
    w.stdin.write(f.tobytes())
w.stdin.close(); w.wait()
print("->", a.out)
