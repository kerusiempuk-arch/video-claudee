"""Style 3 – kaburkan plat beberapa kereta PARKIR di latar bila KAMERA BANYAK BERGERAK (pan / senget / orang menutup
latar), SEBELUM build.py. Guna bila blur-plate-multi.py (templat huruf plat) atau penjejak latar ORB kerap gagal.

Beza: templat = BELAKANG KERETA (besar, masih padan walau plat kabur / separuh terlindung); kereta yang tak dijumpai
dalam satu frame diambil dari kedudukan kereta lain (jarak antara kereta tetap, ikut senget); baju biru / kulit di DEPAN
plat tidak dikaburkan.

Guna (dari root repo; perlu opencv-python-headless + numpy):
  python3 styles/style-3/scripts/blur-plate-track.py <raw.mp4> <out.mp4> --ref 14.0 --from 8.6 --to 27.0 \
      --car 270,605,175,150:343,676:96,54 --car 112,622,64,130:116,725:76,48 \
      [--follow 1093,801:110,64:10.4-15.95] [--point 2:8.7,42,783 …] [--hold 26.8] [--search 400,1360] [--check semak.png]

  --ref T                     saat (video ASAL) semua kereta nampak jelas
  --car x,y,w,h:px,py:bw,bh   kotak belakang kereta : pusat plat : saiz kotak kabur (piksel 1080×1920 pada --ref)
  --follow px,py:bw,bh:a-b    plat kereta di tepi frame (boleh x > 1080): ikut kereta pertama, saat a–b sahaja
  --point N:t,x,y             pusat plat kereta ke-N (1 = pertama) dibaca sendiri, bila kereta separuh di luar frame
  --hold T                    tahan frame T sampai habis (kamera jatuh ke tanah selepas ayat terakhir)
  --search y0,y1              jalur menegak tempat kereta dicari (piksel) – kecilkan supaya laju; lalai seluruh frame
  --check out.png             crop semua plat setiap 0.15 s SELEPAS kabur → out_1.png, out_2.png … LIHAT SEMUA
Kereta mesti tak bergerak. Audio disalin. Guna <out.mp4> sebagai RAW untuk build.py & make_cover.py.
Contoh: projects/clog_remover.py.
"""
import argparse, math, subprocess
from multiprocessing import Pool
import cv2, numpy as np

cv2.setNumThreads(1)
ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("out")
ap.add_argument("--ref", type=float, required=True)
ap.add_argument("--from", dest="t0", type=float, required=True)
ap.add_argument("--to", dest="t1", type=float, required=True)
ap.add_argument("--car", action="append", required=True)
ap.add_argument("--follow", action="append", default=[])
ap.add_argument("--point", action="append", default=[])
ap.add_argument("--hold", type=float)
ap.add_argument("--search", default="0,1920")
ap.add_argument("--check")
a = ap.parse_args()
W, H, S, STEP = 1080, 1920, .5, .1
nums = lambda s: [float(v) for v in s.split(",")]
CARS = [[nums(p) for p in c.split(":")] for c in a.car]
Y0, Y1 = (int(float(v) * S) for v in a.search.split(","))
GOOD, WEAK = .5, .4      # skor diterima / diterima hanya jika sepadan dengan kereta lain


def grab(v, t, scale=1.0):
    w, h = int(W * scale), int(H * scale)
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", v, "-frames:v", "1", "-vf", f"scale={w}:{h}",
                        "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(h, w, 3) if len(b) == w * h * 3 else None


def variants():
    ref, V = grab(a.raw, a.ref), []
    for n, ((x, y, w, h), (px, py), _) in enumerate(CARS):
        for sc in (.82, .88, .94, 1, 1.06, 1.12):
            for an in (-6, -3, 0, 3, 6):
                M = cv2.getRotationMatrix2D((x + w / 2, y + h / 2), an, sc * S)
                tw, th = int(w * sc * S), int(h * sc * S)
                M[0, 2] += tw / 2 - x - w / 2; M[1, 2] += th / 2 - y - h / 2
                V.append((n, sc, an, cv2.warpAffine(ref, M, (tw, th), flags=cv2.INTER_AREA), M @ np.array([px, py, 1])))
    return V


V = variants()


def find(t):
    f, best = grab(a.raw, t, S), {}
    if f is None:
        return t, best
    for n, sc, an, tp, pp in V:
        _, v, _, l = cv2.minMaxLoc(cv2.matchTemplate(f[Y0:Y1], tp, cv2.TM_CCOEFF_NORMED))
        if v > best.get(n, (0,))[0]:
            best[n] = (v, (l[0] + pp[0]) / S, (l[1] + pp[1] + Y0) / S, sc, an)
    return t, best


def offset(i, j, an):
    """Jarak plat i → plat j pada --ref, dipusing ikut senget kamera."""
    dx, dy = CARS[j][1][0] - CARS[i][1][0], CARS[j][1][1] - CARS[i][1][1]
    r = math.radians(-an)
    return dx * math.cos(r) - dy * math.sin(r), dx * math.sin(r) + dy * math.cos(r)


def smooth(L):
    """Interpolasi licin (Hermite) antara titik jejak; di luar julat = titik hujung."""
    L = np.array(sorted(L)); t, P = L[:, 0], L[:, 1:]
    D = np.gradient(P, t, axis=0) if len(t) > 1 else np.zeros_like(P)

    def g(x):
        if x <= t[0] or x >= t[-1]:
            return P[0 if x <= t[0] else -1]
        i = int(np.searchsorted(t, x) - 1); h = t[i + 1] - t[i]; u = (x - t[i]) / h
        return ((2 * u**3 - 3 * u * u + 1) * P[i] + (u**3 - 2 * u * u + u) * h * D[i]
                + (3 * u * u - 2 * u**3) * P[i + 1] + (u**3 - u * u) * h * D[i + 1])
    return g


def blur(f, cx, cy, w, h):
    x0, x1, y0, y1 = max(0, int(cx - w / 2)), min(W, int(cx + w / 2)), max(0, int(cy - h / 2)), min(H, int(cy + h / 2))
    if x1 - x0 < 10 or y1 - y0 < 10:
        return
    r = f[y0:y1, x0:x1].copy()
    hu, sa, va = cv2.split(cv2.cvtColor(r, cv2.COLOR_BGR2HSV))
    fg = ((hu > 78) & (hu < 102) & (sa > 45) & (va > 110)) | ((hu < 18) & (sa > 70) & (va > 45))   # baju biru muda / kulit
    fg = cv2.dilate(cv2.morphologyEx(fg.astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)),
                    np.ones((3, 3), np.uint8)).astype(np.float32)
    wt = (1 - fg)[..., None] + 1e-4; nx, ny = max(1, (x1 - x0) // 22), 2
    sm = (cv2.resize(r * wt, (nx, ny), interpolation=cv2.INTER_AREA).reshape(ny, nx, 3)
          / cv2.resize(wt[..., 0], (nx, ny), interpolation=cv2.INTER_AREA).reshape(ny, nx)[..., None])
    sm = cv2.GaussianBlur(cv2.resize(sm.astype(np.float32), (x1 - x0, y1 - y0)), (0, 0), 4)
    m = np.zeros(r.shape[:2], np.float32)
    m[4:-4, (0 if x0 == 0 else 4):(m.shape[1] if x1 == W else -4)] = 1
    m = (cv2.GaussianBlur(m, (0, 0), 2) * (1 - cv2.GaussianBlur(fg, (0, 0), 1)))[..., None]
    f[y0:y1, x0:x1] = (sm * m + r * (1 - m)).clip(0, 255)


def main():
    times = [round(a.t0 + k * STEP, 3) for k in range(int((a.t1 - a.t0) / STEP) + 1)]
    with Pool() as p:
        R = p.map(find, times)
    manual = {}
    for s in a.point:
        n, r = s.split(":"); t, x, y = nums(r); manual.setdefault(int(n) - 1, []).append((t, x, y))
    tracks, miss = [[] for _ in CARS], []
    for t, b in R:
        pos = {}
        for n, (v, x, y, sc, an) in b.items():
            agree = any(m != n and w[0] >= WEAK and math.dist((x + offset(n, m, an)[0], y + offset(n, m, an)[1]), w[1:3]) < 25
                        for m, w in b.items())
            if v >= GOOD or (v >= WEAK and agree):
                pos[n] = (x, y, an, v)
        if not pos:
            miss.append(t); continue
        k = max(pos, key=lambda n: pos[n][3])
        for n in range(len(CARS)):
            if n in pos:
                tracks[n].append((t, *pos[n][:2]))
            else:
                o = offset(k, n, pos[k][2]); tracks[n].append((t, pos[k][0] + o[0], pos[k][1] + o[1]))
    print(f"# {len(R)} titik, tiada kereta dijumpai: {miss}")
    for n, L in manual.items():
        lo, hi = min(p[0] for p in L) - .05, max(p[0] for p in L) + .05
        tracks[n] = [p for p in tracks[n] if not lo <= p[0] <= hi] + L
    if not all(tracks):
        raise SystemExit("GAGAL: kereta tak dijumpai langsung – pilih --ref / --car lain")
    items = [(smooth(L), c[2], (max(a.t0, min(p[0] for p in L) - STEP), a.t1)) for L, c in zip(tracks, CARS)]
    for s in a.follow:
        p, wh, rg = s.split(":"); (px, py), rng = nums(p), tuple(float(v) for v in rg.split("-"))
        dx, dy = px - CARS[0][1][0], py - CARS[0][1][1]
        items.append(((lambda t, g=items[0][0], d=(dx, dy): g(t) + np.array(d)), nums(wh), rng))
    fr = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                                  "-of", "default=nk=1:nw=1", a.raw], text=True).split()[0]
    fps = eval(fr, {"__builtins__": {}})
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.raw, "-r", fr, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                          stdout=subprocess.PIPE, bufsize=1 << 24)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", fr, "-i", "-",
                           "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:a", "copy", "-c:v", "libx264", "-preset", "veryfast",
                           "-crf", "14", "-pix_fmt", "yuv420p", a.out], stdin=subprocess.PIPE)
    i, held = 0, None
    while len(b := rd.stdout.read(W * H * 3)) == W * H * 3:
        t = i / fps; i += 1
        if a.hold is not None and t > a.hold and held:
            b = held
        elif a.t0 <= t <= a.t1:
            f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
            for g, (bw, bh), (lo, hi) in items:
                if lo <= t <= hi:
                    blur(f, *g(t), bw, bh)
            b = f.tobytes()
        held = b
        wr.stdin.write(b)
    wr.stdin.close()
    if wr.wait():
        raise SystemExit("GAGAL: ffmpeg tak dapat tulis " + a.out)
    if a.check:
        ts = np.arange(a.t0 + .05, min(a.t1, a.hold or 1e9), .15)
        F = [(t, grab(a.out, t)) for t in ts]
        for n, (g, _, (lo, hi)) in enumerate(items):
            T = []
            for t, f in F:
                if f is None or not lo <= t <= hi:
                    continue
                x, y = g(t); x, y = int(np.clip(x, -150, W + 150)) + 300, int(np.clip(y, 0, H)) + 300
                c = cv2.copyMakeBorder(f, 300, 300, 300, 300, cv2.BORDER_CONSTANT)[y - 50:y + 50, x - 80:x + 80].copy()
                cv2.putText(c, f"{t:.2f}", (2, 14), 0, .5, (0, 255, 255), 1); T.append(c)
            T += [np.zeros((100, 160, 3), np.uint8)] * (-len(T) % 12)
            cv2.imwrite(a.check.rsplit(".", 1)[0] + f"_{n + 1}.png",
                        np.vstack([np.hstack(T[k:k + 12]) for k in range(0, len(T), 12)]))
    print("->", a.out)


if __name__ == "__main__":
    main()
