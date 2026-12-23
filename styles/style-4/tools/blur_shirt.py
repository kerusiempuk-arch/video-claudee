"""Style 4 – kaburkan logo/tulisan pada baju dalam video mentah (jejak logo setiap frame), SEBELUM build.py.
Kawasan logo diisi dengan warna baju (kabur besar); tangan (warna kulit) dan produk di depan baju (keys) kekal tajam.

Guna (dari root repo): .venv-style1/bin/python -I styles/style-4/tools/blur_shirt.py <raw.mp4> <projects/nama.py> <out.mp4> [--track]
  --track   jejak logo (SIFT, ~1 minit) → <out>.track.json; tak perlu ulang bila hanya keys/manual/zoom diubah.
Lepas itu guna <out.mp4> sebagai RAW untuk build.py dan cover.py. Rujukan: projects/set_tap.py.

BLUR_SHIRT dalam config (koordinat dalam 540x960, masa = video ASAL):
  refs    [(masa, (cx, cy, rx, ry)), …] 1–3 frame di mana logo jelas + elips yang menutup SELURUH logo (saiz/sudut berbeza)
  start   mula kabur (saat); end pilihan
  track_from  padanan sebelum masa ini diabaikan (padanan palsu); lalai = start
  manual  {masa: (cx, cy, rx, ry)} bila logo masuk/keluar frame dan jejak gagal
  gaps    [(a, b)] logo tiada dalam frame (close-up produk) → elips ikut gerakan keluar/masuk
  zoom    pembesaran elips (lalai 1.12); zooms [(a, b, z)] ikut masa (tulisan masih terkeluar → besarkan)
  keys    {masa: (x1,y1, x2,y2, x3,y3, lebar1, lebar2) | None} produk panjang di depan logo: hujung, tengah, pangkal +
          separuh lebar setiap bahagian. Setiap ~0.2 s (0.03–0.1 s bila gerak laju); antara keys dijejak auto. None = tiada produk.
  arm_edge  [(a, b)] tulisan gelap melekat di tepi lengan
"""
import cv2, json, os, runpy, subprocess, sys
import numpy as np
from multiprocessing import Pool
RAW, PROJ, OUT = sys.argv[1:4]
B = runpy.run_path(PROJ)["BLUR_SHIRT"]
TJ = OUT + ".track.json"
FPS = 30
cv2.setNumThreads(1)   # elak kebuntuan fork dalam Pool
REFS, MAN, KEYS = B["refs"], B.get("manual", {}), B.get("keys", {})
_n, _d = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", RAW], text=True).strip().strip(",").split("/")
CFR30 = abs(int(_n) / int(_d) - FPS) < .1   # sudah 30 fps → guna frame asal; selain itu tukar ke 30 fps
START, END = B.get("start", 0.0), B.get("end", 1e9)
within = lambda t, spans: any(a < t < b for a, b in spans)


def reader(w, h):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", RAW, *(["-fps_mode", "passthrough"] if CFR30 else []), "-vf", ("" if CFR30 else f"fps={FPS},") + f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3: return
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)


def init(refs):
    global R
    cv2.setNumThreads(1); s = cv2.SIFT_create(3000, contrastThreshold=.02); R = []
    for g, (cx, cy, rx, ry) in refs:
        m = np.zeros_like(g); cv2.ellipse(m, (cx, cy), (rx, ry), 0, 0, 360, 255, -1)
        k, d = s.detectAndCompute(g, m); R.append((np.float32([q.pt for q in k]), d))


def match(g):
    k, d = cv2.SIFT_create(3000, contrastThreshold=.02).detectAndCompute(g, None); best = [0, None]
    if d is None: return best
    for (pr, dr), (_, (cx, cy, rx, ry)) in zip(R, REFS):
        good = [x[0] for x in cv2.BFMatcher().knnMatch(dr, d, k=2) if len(x) == 2 and x[0].distance < .78 * x[1].distance]
        if len(good) < 8: continue
        A, inl = cv2.estimateAffine2D(pr[[a.queryIdx for a in good]], np.float32([k[a.trainIdx].pt for a in good]), ransacReprojThreshold=5)
        if A is not None and inl.sum() > best[0] and .4 < np.sqrt(abs(np.linalg.det(A[:, :2]))) < 4:
            # elips = pusat + dua paksi
            best = [int(inl.sum()), [*(A @ [cx, cy, 1]), *(A[:, :2] @ [rx, 0]), *(A[:, :2] @ [0, ry])]]
    return best


def track():
    fr = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in reader(540, 960)]
    with Pool(4, init, ([(fr[int(t * FPS)], e) for t, e in REFS],)) as p:
        json.dump(p.map(match, fr, chunksize=8), open(TJ, "w"))


def fit(job):
    """Kedudukan mata tap pada frame i: padan potongan mata tap dari dua KEYS terdekat (template + mask)."""
    t, g, near = job; best = (-1, None); u = (t - near[0][0]) / max(1e-6, near[1][0] - near[0][0])
    ip = (1 - u) * near[0][1] + u * near[1][1]
    if min(abs(t - near[0][0]), abs(t - near[1][0])) < .012: return ip
    g = g.astype(np.float32); R0 = 34; pad = cv2.copyMakeBorder(g, 300, 300, 300, 300, cv2.BORDER_REPLICATE)
    for _, kv, kg in near:
        c = (kv[0:2] + kv[4:6]) / 2; ci = (ip[0:2] + ip[4:6]) / 2; d = kv[4:6] - kv[0:2]; di = ip[4:6] - ip[0:2]
        base = np.degrees(np.arctan2(di[1], di[0]) - np.arctan2(d[1], d[0])); sc = np.clip(np.hypot(*di) / np.hypot(*d), .8, 1.25)
        for da in (-6, -3, 0, 3, 6):
            M = cv2.getRotationMatrix2D((float(c[0]), float(c[1])), -(base + da), float(sc))
            pts = np.stack([M @ [*kv[j:j + 2], 1] for j in (0, 2, 4)]); o = pts.min(0) - 30; wh = np.minimum(pts.max(0) - o + 30, 620).astype(int)
            M2 = M.copy(); M2[:, 2] -= o; T = cv2.warpAffine(kg.astype(np.float32), M2, tuple(int(v) for v in wh))
            mk = np.zeros(T.shape, np.float32); q = [tuple(int(v) for v in x - o) for x in pts]
            cv2.line(mk, q[0], q[1], 1, int(2 * kv[6])); cv2.line(mk, q[1], q[2], 1, int(2 * kv[7]))
            mk *= cv2.warpAffine(np.ones_like(kg, np.float32), M2, (T.shape[1], T.shape[0]))
            p0 = np.round(ci - c + o + 300).astype(int); y, x = p0[1] - R0, p0[0] - R0
            if min(x, y) < 0: continue
            I = pad[y:y + wh[1] + 2 * R0, x:x + wh[0] + 2 * R0]
            if I.shape[0] < wh[1] + 8 or I.shape[1] < wh[0] + 8 or mk.sum() < 200: continue
            r = np.nan_to_num(cv2.matchTemplate(I, T, cv2.TM_CCOEFF_NORMED, mask=mk), nan=-1, posinf=-1, neginf=-1)
            yy, xx = np.mgrid[:r.shape[0], :r.shape[1]]; r = r - .15 * (np.hypot(xx - R0, yy - R0) / R0) ** 2 - .004 * abs(da)
            _, v, _, l = cv2.minMaxLoc(r)
            if v > best[0]:
                sh = np.array([x + l[0], y + l[1]]) - 300 - o
                best = (v, np.concatenate([(pts + sh).ravel(), ip[6:]]))
    return best[1] if best[0] > .45 else ip


def main():
    if "--track" in sys.argv: track()
    tr = json.load(open(TJ)); n = len(tr)
    good = {i: v[1] for i, v in enumerate(tr) if v[0] >= 14 and i >= B.get("track_from", START) * FPS}
    for t, (cx, cy, rx, ry) in MAN.items(): good[int(t * FPS)] = [cx, cy, rx, 0, 0, ry]
    xs = sorted(good); E = np.array([[np.interp(i, xs, [good[x][k] for x in xs]) for k in range(6)] for i in range(n)])
    E = np.stack([np.median(E[max(0, i - 2):i + 3], axis=0) for i in range(n)])
    # logo keluar bingkai (close-up produk)
    for g0, g1 in B.get("gaps", []):
        a, b = max(x for x in xs if x < g0 * FPS), min(x for x in xs if x > g1 * FPS)
        for i in range(a + 1, b):
            E[i] = E[a] + (E[a] - E[a - 6]) / 6 * (i - a) if i - a < b - i else E[b] + (E[b] - E[b + 6]) / 6 * (b - i)
    kt = sorted(KEYS); small = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in reader(540, 960)]; jobs = {}
    for i in range(n):
        t = i / FPS; lo = [x for x in kt if x <= t + 1e-6]; hi = [x for x in kt if x > t + 1e-6]
        if lo and hi and KEYS[lo[-1]] is not None and KEYS[hi[0]] is not None:
            jobs[i] = (t, small[i], [(x, np.array(KEYS[x], float), small[min(n - 1, int(round(x * FPS)))]) for x in (lo[-1], hi[0])])
    with Pool(4, cv2.setNumThreads, (1,)) as p: TAP = dict(zip(jobs, p.map(fit, jobs.values(), chunksize=4)))
    json.dump({"E": E.tolist(), "TAP": {k: v.tolist() for k, v in TAP.items()}}, open(TJ + ".tap", "w"))
    # 4 bahagian serentak, kemudian cantum
    cut = [n * k // 4 for k in range(5)]
    with Pool(4) as p: p.starmap(part, [(k, cut[k], cut[k + 1]) for k in range(4)])
    open(OUT + ".txt", "w").write("".join(f"file '{os.path.abspath(OUT)}.{k}.mp4'\n" for k in range(4)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", OUT + ".txt", "-i", RAW, "-map", "0:v", "-map", "1:a", "-c", "copy", OUT], check=True)
    for k in range(4): os.remove(f"{OUT}.{k}.mp4")
    os.remove(OUT + ".txt")


def part(k, a, b):
    cv2.setNumThreads(1); d = json.load(open(TJ + ".tap")); E = np.array(d["E"]); TAP = {int(i): v for i, v in d["TAP"].items()}
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                            "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-threads", "1", "-preset", "veryfast", "-crf", "13",
                            "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", f"{OUT}.{k}.mp4"], stdin=subprocess.PIPE)
    for i, f in enumerate(reader(1080, 1920)):
        if i >= b: break
        if i >= a: enc.stdin.write(blur(i / FPS, f, E[i], TAP.get(i)).tobytes())
    enc.stdin.close(); assert enc.wait() == 0


ANG = np.linspace(0, 2 * np.pi, 72)


def blur(t, f, e, k):
    if t < START or t > END or e[1] + abs(e[5]) * 1.2 < 0 or e[0] - abs(e[2]) * 1.2 > 540: return f
    s = cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA); z = next((z for a, b, z in B.get("zooms", []) if a <= t < b), B.get("zoom", 1.12))
    m = np.zeros((960, 540), np.uint8); q = e[:2] + z * (np.outer(np.cos(ANG), e[2:4]) + np.outer(np.sin(ANG), e[4:6]))
    cv2.fillPoly(m, [q.astype(np.int32)], 255)
    ycc = cv2.cvtColor(cv2.GaussianBlur(s, (5, 5), 0), cv2.COLOR_BGR2YCrCb).astype(int)
    skin = ((ycc[..., 1] - ycc[..., 2] > 21) & (ycc[..., 0] > 25)).astype(np.uint8) * 255
    skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    occ = np.zeros_like(skin)   # tangan sahaja (kawasan besar), lubang dalam diisi
    for c in cv2.findContours(skin, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(c) > 2500: cv2.drawContours(occ, [c], -1, 255, -1)
    if within(t, B.get("arm_edge", [])):   # tulisan gelap melekat di tepi lengan bukan kulit
        edge = cv2.dilate(occ, np.ones((3, 3), np.uint8)) - cv2.erode(occ, np.ones((23, 23), np.uint8))
        occ[(edge > 0) & (ycc[..., 1] - ycc[..., 2] < 34) & (ycc[..., 0] < 75)] = 0
    if k is not None:
        P = [tuple(int(round(v)) for v in k[j:j + 2]) for j in (0, 2, 4)]
        cv2.line(occ, P[0], P[1], 255, int(2 * k[6])); cv2.line(occ, P[1], P[2], 255, int(2 * k[7]))
    # isian = kabur besar warna baju; piksel dakwat gelap diberi berat kecil supaya bulatan tak jadi gelap
    free = (cv2.dilate(m, np.ones((15, 15), np.uint8)) > 0) & (cv2.dilate(occ, np.ones((5, 5), np.uint8)) == 0); Y = ycc[..., 0].astype(np.float32)
    ref = np.percentile(Y[free], 65) if free.sum() > 50 else 128.
    w = free * np.clip((Y / ref - .55) / .3, .02, 1).astype(np.float32); sg = .2 * np.hypot(e[2], e[3]) / 4
    sm = cv2.resize(s.astype(np.float32) * w[..., None], (135, 240), interpolation=cv2.INTER_AREA); ws = cv2.resize(w, (135, 240), interpolation=cv2.INTER_AREA)
    bl = (cv2.GaussianBlur(sm, (0, 0), sg) + 1e-3 * ref) / (cv2.GaussianBlur(ws, (0, 0), sg)[..., None] + 1e-3)
    al = cv2.GaussianBlur(m, (0, 0), 4).astype(np.float32) / 255 * (1 - cv2.GaussianBlur(occ, (0, 0), 1.2).astype(np.float32) / 255)
    al = cv2.resize(al, (1080, 1920))[..., None]; bl = cv2.resize(bl, (1080, 1920), interpolation=cv2.INTER_CUBIC)
    return np.clip(f * (1 - al) + bl * al + .5, 0, 255).astype(np.uint8)


if __name__ == "__main__": main()
