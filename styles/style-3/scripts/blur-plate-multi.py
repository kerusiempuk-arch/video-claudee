"""Style 3 – kaburkan plat nombor kenderaan di LATAR ikut huruf plat, SEBELUM build.py.
Sesuai bila kamera bergerak dan plat kerap terlindung tangan/produk, boleh beberapa kereta serentak.

Guna (dari root repo; python3 -m venv .venv-style1 && .venv-style1/bin/pip install opencv-python-headless numpy):
  .venv-style1/bin/python -I styles/style-3/scripts/blur-plate-multi.py <raw.mp4> <out.mp4> --area 0,850,560,450 \
      --plate "2.17:84,1108,64,32:0.5-1.76,2.0-2.83" [--plate …] [--edge "15.47,50,1068;15.63,6,1092"] [--check semak.jpg]

  --plate T:x,y,w,h[:a-b,c-d]  frame (saat, video ASAL) di mana plat jelas + kotak plat (piksel penuh, sedikit longgar)
                               + julat masa plat kelihatan (saat). Tanpa julat = seluruh video (boleh tersilap kesan).
  --edge "t,lebar,y;t,lebar,y" plat separuh di tepi KIRI frame (templat tak jumpa): lebar dari tepi + pusat y, diinterpolasi.
  --area x,y,w,h               kawasan carian (kecilkan supaya laju); juga kawasan helaian semakan.
  --check out.jpg              helaian semakan → out_0.jpg, out_1.jpg … setiap --step saat (lalai 0.12). LIHAT SEMUA.
Templat penuh + separuh kiri/kanan (plat separuh terlindung); jurang <= 0.2 s diinterpolasi. Audio disalin.
Lepas tu guna <out.mp4> sebagai RAW untuk build.py & make_cover.py. Contoh: projects/stokin.py.
"""
import argparse, subprocess
import cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("out")
ap.add_argument("--plate", action="append", default=[])
ap.add_argument("--edge", action="append", default=[])
ap.add_argument("--area"); ap.add_argument("--check")
ap.add_argument("--step", type=float, default=0.12)
a = ap.parse_args()
if not a.plate and not a.edge:
    ap.error("beri --plate atau --edge")

cap = cv2.VideoCapture(a.raw)
FPS = cap.get(cv2.CAP_PROP_FPS)
fr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                     "-of", "csv=p=0", a.raw], capture_output=True, text=True).stdout.strip().strip(",")


def frames():
    c = cv2.VideoCapture(a.raw); i = 0
    while True:
        ok, f = c.read()
        if not ok:
            return
        yield i, f
        i += 1


plates = []
for p in a.plate:
    s = p.split(":")
    rng = [tuple(float(v) for v in r.split("-")) for r in s[2].split(",")] if len(s) > 2 else [(0, 1e9)]
    plates.append(dict(ref=round(float(s[0]) * FPS), box=tuple(map(int, s[1].split(","))), rng=rng, pos={}))
need = {p["ref"] for p in plates}
shape = None
for i, f in frames():                       # templat
    shape = f.shape
    for p in plates:
        if p["ref"] == i:
            x, y, w, h = p["box"]
            T = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)[y:y + h, x:x + w]
            p["parts"] = [(T, 0, .62), (T[:, w // 2 - 4:], w // 2 - 4, .75), (T[:, :w // 2 + 4], 0, .75)]
    if not need or i >= max(need):
        break
H, W = shape[:2]
AX, AY, AW, AH = map(int, a.area.split(",")) if a.area else (0, 0, W, H)

for i, f in frames():                       # 1) jejak
    act = [p for p in plates if any(s <= i / FPS <= e for s, e in p["rng"])]
    if not act:
        continue
    g = cv2.cvtColor(f[AY:AY + AH, AX:AX + AW], cv2.COLOR_BGR2GRAY)
    for p in act:
        best = None
        for t, ox, th in p["parts"]:
            for s in (.9, 1, 1.1):
                _, v, _, (mx, my) = cv2.minMaxLoc(cv2.matchTemplate(g, cv2.resize(t, None, fx=s, fy=s), cv2.TM_CCOEFF_NORMED))
                if v > th and (best is None or v - th > best[0]):
                    best = (v - th, AX + mx - ox * s, AY + my)
        if best:
            p["pos"][i] = best[1:]
for n, p in enumerate(plates):              # jurang pendek
    P = p["pos"]; ks = sorted(P)
    for u, v in zip(ks, ks[1:]):
        if 1 < v - u <= 0.2 * FPS and abs(P[u][0] - P[v][0]) < 150:
            for k in range(u + 1, v):
                r = (k - u) / (v - u); P[k] = tuple(P[u][j] * (1 - r) + P[v][j] * r for j in (0, 1))
    runs = []
    for k in sorted(P):
        if runs and k == runs[-1][1] + 1: runs[-1][1] = k
        else: runs.append([k, k])
    print(f"# plat {n}: dikaburkan (saat)", [(round(s / FPS, 2), round(e / FPS, 2)) for s, e in runs])
edge = {}
for e in a.edge:
    A = np.array([[float(v) for v in q.split(",")] for q in e.split(";")])
    for k in range(round(A[0, 0] * FPS), round(A[-1, 0] * FPS) + 1):
        edge.setdefault(k, []).append((int(np.interp(k / FPS, A[:, 0], A[:, 1])), int(np.interp(k / FPS, A[:, 0], A[:, 2]))))

wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", fr, "-i", "-",
                       "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast",
                       "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], stdin=subprocess.PIPE)
tiles, every = [], max(1, round(a.step * FPS))


def blur(f, x0, y0, x1, y1):
    x0, y0, x1, y1 = max(0, int(x0)), max(0, int(y0)), min(W, int(x1)), min(H, int(y1))
    if x1 - x0 > 3 and y1 - y0 > 3:
        z = f[y0:y1, x0:x1]
        kw = max(31, int((x1 - x0) * .55)) | 1; kh = max(17, int((y1 - y0) * .42)) | 1
        z[:] = cv2.blur(z, (kw, kh))


for i, f in frames():                       # 2) kabur
    hit = False
    for p in plates:
        if i in p["pos"]:
            x, y = p["pos"][i]; w, h = p["box"][2:]; hit = True
            blur(f, x - 4, y - 3, x + w + 8, y + h + 5)
    for w, y in edge.get(i, []):
        hit = True; blur(f, 0, y - 17, w + 4, y + 18)
    wr.stdin.write(f.tobytes())
    near = any(s - .3 <= i / FPS <= e + .3 for p in plates for s, e in p["rng"]) or hit
    if a.check and near and i % every == 0:
        t = f[AY:AY + AH, AX:AX + AW]; t = cv2.resize(t, (400, round(400 * AH / AW)))
        cv2.putText(t, f"{i / FPS:.2f}", (5, 28), 0, .9, (0, 255, 255), 2); tiles.append(t)
wr.stdin.close()
if wr.wait():
    raise SystemExit("ffmpeg gagal")
for j in range(0, len(tiles), 30):
    q = tiles[j:j + 30]; q += [np.zeros_like(q[0])] * (-len(q) % 6)
    cv2.imwrite(f"{a.check.rsplit('.', 1)[0]}_{j // 30}.jpg", np.vstack([np.hstack(q[k:k + 6]) for k in range(0, len(q), 6)]))
print("->", a.out)
