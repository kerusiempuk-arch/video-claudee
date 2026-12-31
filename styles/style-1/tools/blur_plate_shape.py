"""Style 1 – kaburkan plate BESAR ikut BENTUK plate (4 bucu), walaupun kamera bergerak, plate senget atau separuh keluar frame.

Bila guna: kereta itu sendiri subjek video (cuci cermin, servis, aksesori) – plate besar & nampak hampir sepanjang video.
Cara: SIFT padankan plate + logo sekeliling dengan frame rujukan; frame tanpa padanan ikut optical flow dari frame terdekat
(depan & belakang). Kulit tangan di depan plate dibiarkan tajam. Hanya --range yang diberi diproses (selari).

Guna (dari root repo, venv .venv-style1 ada opencv):
  .venv-style1/bin/python -I styles/style-1/tools/blur_plate_shape.py <raw.mp4> <out.mp4> \
      --ref 24:411,1553,964,1520,968,1669,427,1740 --ref 58:... --range 18:29 --range 33.4:49 [--check c.jpg]
  --ref T:x1,y1,x2,y2,x3,y3,x4,y4   saat (video ASAL) + bucu plate kiri-atas, kanan-atas, kanan-bawah, kiri-bawah
                                    (piksel penuh 1080x1920). Beri 2–4 rujukan: jarak/sudut berbeza, kering & basah.
  --range A:B                       bahagian yang DIPAKAI sahaja (lebihkan ~0.3 s setiap hujung)
  --check                           helaian OUTPUT setiap 0.4 s – LIHAT semua; plate masih terbaca -> tambah --ref di situ.
Output = 30 fps tetap (masa ikut pts asal), audio disalin. Guna <out.mp4> sebagai RAW untuk build.py dan cover.py.
Rujukan: projects/glass_polish.py.
"""
import argparse, subprocess
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np

W, H, S, MIN = 1080, 1920, .5, 12


def upright(f):
    return cv2.rotate(f, cv2.ROTATE_90_CLOCKWISE) if f.shape[1] > f.shape[0] else f


def half(f):
    return cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), None, fx=S, fy=S, interpolation=cv2.INTER_AREA)


def flow(g0, g1, q):
    """Gerakkan 4 bucu q (piksel penuh) dari frame g0 ke g1."""
    q = q * S; m = np.zeros_like(g0); h, w = m.shape
    (x0, y0), (x1, y1) = q.min(0), q.max(0)
    x0, x1, y0 = min(x0, w - 140), max(x1, 140), min(y0, h - 160)
    cv2.rectangle(m, (int(max(0, x0 - 90)), int(max(0, y0 - 110))), (int(min(w, x1 + 90)), int(min(h, y1 + 60))), 255, -1)
    p = cv2.goodFeaturesToTrack(g0, 250, .01, 6, mask=m)
    if p is None:
        return None
    lk = dict(winSize=(25, 25), maxLevel=4)
    n, s, _ = cv2.calcOpticalFlowPyrLK(g0, g1, p, None, **lk)
    b, _, _ = cv2.calcOpticalFlowPyrLK(g1, g0, n, None, **lk)
    ok = (s.ravel() == 1) & (np.linalg.norm((b - p).reshape(-1, 2), axis=1) < 1)
    if ok.sum() < 8:
        return None
    M, _ = cv2.estimateAffinePartial2D(p[ok], n[ok], ransacReprojThreshold=2)
    return None if M is None else cv2.transform(q[None].astype(np.float32), M)[0] / S


def job(a):
    raw, i0, i1, refs = a
    cv2.setNumThreads(1)
    sift = cv2.SIFT_create(2500, contrastThreshold=.02); bf = cv2.BFMatcher()
    c = cv2.VideoCapture(raw); R = []
    for i, q in refs:
        c.set(cv2.CAP_PROP_POS_FRAMES, i); g = half(upright(c.read()[1])); q = np.float32(q) * S
        (x0, y0), (x1, y1) = q.min(0), q.max(0); m = np.zeros_like(g)
        cv2.rectangle(m, (int(x0 - 15), int(y0 - 75)), (int(x1 + 15), int(y1 + 12)), 255, -1)
        kp, d = sift.detectAndCompute(g, m)
        R.append((np.float32([p.pt for p in kp]), d, q))
    c.set(cv2.CAP_PROP_POS_FRAMES, i0); G, st = [], []
    for i in range(i0, i1 + 1):
        ok, f = c.read()
        if not ok:
            break
        g = half(upright(f)); G.append(g); kp, d = sift.detectAndCompute(g, None); best = (0, None)
        if d is not None and len(kp) > 5:
            P = np.float32([p.pt for p in kp])
            for rp, rd, q in R:
                mm = [x[0] for x in bf.knnMatch(rd, d, k=2) if len(x) == 2 and x[0].distance < .75 * x[1].distance]
                if len(mm) < 6:
                    continue
                M, inl = cv2.estimateAffine2D(rp[[x.queryIdx for x in mm]], P[[x.trainIdx for x in mm]], ransacReprojThreshold=4)
                if M is not None and inl.sum() > best[0] and .2 < np.linalg.det(M[:, :2]) < 5:
                    best = (int(inl.sum()), cv2.transform(q[None], M)[0] / S)
        st.append(best[1] if best[0] >= MIN else None)
    n = len(G)

    def run(order):
        r, age, pv = [None] * n, [1e9] * n, None
        for i in order:
            if st[i] is not None:
                r[i], age[i] = st[i], 0
            elif pv is not None and r[pv] is not None:
                r[i], age[i] = flow(G[pv], G[i], r[pv]), age[pv] + 1
            pv = i
        return r, age
    (f, af), (b, ab) = run(range(n)), run(range(n - 1, -1, -1)); out, lost = {}, []
    for i in range(n):
        if f[i] is None and b[i] is None:
            lost.append(i0 + i); continue
        if f[i] is None or b[i] is None:
            out[i0 + i] = f[i] if b[i] is None else b[i]
        else:
            t = (ab[i] + 1e-6) / (af[i] + ab[i] + 2e-6); out[i0 + i] = f[i] * t + b[i] * (1 - t)
    return out, lost, sum(x is not None for x in st), n


def blur(f, q):
    c = q.mean(0); q = c + (q - c) * 1.04
    x0, y0 = np.maximum(q.min(0).astype(int) - 12, 0); x1, y1 = np.minimum(q.max(0).astype(int) + 12, [W, H])
    if x1 - x0 < 5 or y1 - y0 < 5:
        return
    r = f[y0:y1, x0:x1]; h, w = r.shape[:2]; m = np.zeros((h, w), np.float32)
    cv2.fillPoly(m, [np.int32(q - [x0, y0])], 1.0)
    hs = cv2.cvtColor(cv2.medianBlur(r, 9), cv2.COLOR_BGR2HSV)
    sk = ((hs[..., 0] < 18) & (hs[..., 1] > 75) & (hs[..., 2] > 70)).astype(np.uint8)
    sk = cv2.morphologyEx(sk, cv2.MORPH_OPEN, np.ones((25, 25), np.uint8))
    m = cv2.GaussianBlur(m * (1 - sk), (0, 0), 3)[..., None]
    sm = cv2.resize(r, (max(1, w // 60), max(1, h // 45)), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(cv2.resize(sm, (w, h), interpolation=cv2.INTER_LINEAR), (0, 0), 14)
    f[y0:y1, x0:x1] = (r * (1 - m) + sm * m).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("raw"); ap.add_argument("out"); ap.add_argument("--check")
    ap.add_argument("--ref", action="append", required=True); ap.add_argument("--range", action="append", required=True)
    a = ap.parse_args()
    pts = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "frame=pts_time", "-of", "csv=p=0", a.raw],
                         capture_output=True, text=True).stdout.split()
    pts = np.array([float(x.strip(",")) for x in pts if x.strip(",")])
    idx = lambda t: int(max(0, np.searchsorted(pts, float(t) + 1e-3, side="right") - 1))
    refs = []
    for r in a.ref:
        t, v = r.split(":"); v = [float(x) for x in v.split(",")]
        if len(v) != 8:
            raise SystemExit(f"--ref {r}: perlu 8 nombor (4 bucu)")
        refs.append((idx(t), np.array(v).reshape(4, 2)))
    # pecah tempoh panjang (~6 s) supaya semua teras dipakai; tindih 1 s supaya optical flow ada pangkal
    jobs, own = [], []
    for r in a.range:
        A, B = [idx(t) for t in r.split(":")]; k = max(1, round((B - A) / 180)); e = np.linspace(A, B + 1, k + 1).astype(int)
        for u, v in zip(e[:-1], e[1:]):
            jobs.append((a.raw, int(max(A, u - 30)), int(min(B, v + 30)), refs)); own.append((u, v))
    quads = {}
    with ProcessPoolExecutor(4) as ex:
        for (u, v), (o, lost, ns, n) in zip(own, ex.map(job, jobs)):
            quads.update({i: q for i, q in o.items() if u <= i < v}); lost = [i for i in lost if u <= i < v]
            print(f"# {pts[u]:.1f}-{pts[v - 1]:.1f}s: {ns}/{n} frame padan terus" +
                  (f"  !! {len(lost)} frame TIADA kedudukan ({pts[lost[0]]:.2f}-{pts[lost[-1]]:.2f}s) – tambah --ref" if lost else ""), flush=True)
    o = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                          "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], stdin=subprocess.PIPE)
    c = cv2.VideoCapture(a.raw); n, tiles, inr = 0, [], [tuple(map(float, r.split(":"))) for r in a.range]
    for i in range(len(pts)):
        ok, f = c.read()
        if not ok:
            break
        f = upright(f)
        if i in quads:
            blur(f, quads[i])
        nx = pts[i + 1] if i + 1 < len(pts) else pts[i] + 1 / 30
        while n / 30 < nx - pts[0] - 1e-3:
            if a.check and n % 12 == 0 and any(x <= n / 30 <= y for x, y in inr):
                t = cv2.resize(f, (216, 384)); cv2.putText(t, f"{n / 30:.1f}", (4, 24), 0, .8, (0, 255, 255), 2); tiles.append(t)
            o.stdin.write(f.tobytes()); n += 1
    o.stdin.close(); o.wait()
    if tiles:
        while len(tiles) % 12:
            tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(a.check, np.vstack([np.hstack(tiles[k:k + 12]) for k in range(0, len(tiles), 12)]))
    print(f"# {len(quads)} frame dikaburkan -> {a.out}")


if __name__ == "__main__":
    main()
