"""Kaburkan logo/tulisan baju dalam video Set Mata Tap (projek styles/style-4/projects/set_tap.py).
Guna: .venv-style1/bin/python -I tools/blur_shirt_set_tap.py <raw.mp4> <out.mp4> <track.json> [--track]
--track: jejak logo dahulu (SIFT, ~1 minit) dan simpan track.json. Tangan (warna kulit) dan mata tap (KEYS) kekal tajam.
Koordinat dalam 540x960; masa = video ASAL.
"""
import cv2, json, os, subprocess, sys
import numpy as np
from multiprocessing import Pool
RAW, OUT, TJ = sys.argv[1:4]
FPS = 30
cv2.setNumThreads(1)   # elak kebuntuan fork dalam Pool
REFS = [(25.8, (312, 396, 128, 146)), (13.4, (277, 581, 160, 196)), (12.8, (379, 641, 170, 200))]
MAN = {8.1: (800, 560, 165, 200), 8.3: (660, 560, 170, 200), 8.4: (610, 625, 175, 260), 8.47: (550, 640, 180, 255), 8.535: (497, 645, 178, 245), 11.45: (610, 600, 150, 185), 11.65: (645, 590, 150, 185), 11.8: (610, 600, 150, 190)}
# masa: hujung mata tap, mula chuck, hujung chuck, separuh lebar (batang, chuck)
K = lambda a, b, c, w=9, v=14: (*a, *b, *c, w, v)
KEYS = {
 8.7: K((250,505),(410,535),(520,550),14,20), 8.8: K((190,508),(348,540),(460,551),13,19), 9.0: K((109,519),(247,555),(358,590),11,17),
 9.2: K((87,455),(214,482),(309,511)), 9.4: K((72,485),(191,505),(286,529)), 9.6: K((84,489),(205,506),(290,526)),
 9.8: K((106,475),(218,492),(305,508)), 10.0: K((116,476),(237,497),(312,510)), 10.2: K((122,497),(220,511),(302,525)),
 10.4: K((160,524),(260,540),(340,548)), 10.6: K((220,504),(321,520),(406,529)), 10.8: K((302,487),(408,504),(495,514)),
 11.0: K((429,501),(545,519),(640,535)), 11.1: K((500,505),(610,525),(700,535)), 11.12: None,
 13.1: None, 13.13: K((500,565),(620,610),(700,630)), 13.2: K((444,548),(560,590),(640,615)), 13.4: K((337,477),(459,519),(533,541),10,16),
 13.6: K((299,517),(423,541),(500,560),10,16), 13.8: K((283,532),(408,562),(503,578),10,16), 14.0: K((223,456),(354,479),(452,496),10,16),
 14.2: K((143,501),(277,493),(365,486),10,15), 14.4: K((73,522),(208,514),(264,511)), 14.6: K((40,498),(144,499),(218,495)),
 14.8: K((44,503),(156,511),(214,512)), 15.0: K((32,491),(164,496),(222,497)),
 15.0333: K((70,490),(163,486),(230,484)), 15.0667: K((73,491),(168,482),(231,473)), 15.1: K((84,487),(178,471),(241,462)),
 15.1333: K((94,462),(189,444),(252,434)), 15.1667: K((94,424),(194,415),(262,410)), 15.2: K((110,383),(208,380),(285,377)),
 15.4: K((164,342),(273,347),(342,350)), 15.6: K((172,391),(278,387),(341,383)), 15.8: K((167,473),(265,457),(328,450)),
 16.0: K((163,554),(258,520),(319,508)), 16.2: K((164,525),(257,507),(321,493)), 16.4: K((174,599),(267,581),(325,570)),
 16.6: K((228,726),(302,676),(341,646)), 16.8: K((330,747),(341,689),(356,631)), 16.8667: K((364,760),(358,687),(356,637)),
 17.0: K((362,757),(349,668),(341,621)), 17.0667: K((348,741),(342,655),(330,595)), 17.2: K((343,745),(342,665),(341,605)), 17.35: K((340,710),(340,620),(340,540)), 17.37: None,
 22.13: None, 22.15: K((330,215),(700,195),(800,190),30,40), 22.2: K((245,180),(650,162),(800,155),30,40), 22.3: K((100,350),(420,285),(560,258),22,45),
 22.4: K((0,385),(300,338),(490,320),18,38), 22.5: K((0,482),(230,435),(400,388),26,40), 22.6: K((0,515),(216,475),(410,430),26,40),
 22.7: K((0,510),(211,475),(403,427),26,40), 22.8: K((0,365),(202,354),(398,338),24,40), 22.9: K((0,410),(196,375),(392,355),26,40),
 23.0: K((0,378),(184,362),(386,343),24,40), 23.1: K((0,450),(196,415),(386,383),26,40), 23.2: K((0,480),(193,444),(380,408),26,40),
 23.3: K((0,550),(193,497),(362,456),24,38), 23.4: K((90,620),(210,568),(344,527),18,36), 23.5: K((150,650),(249,604),(344,562),18,34), 23.6: K((110,690),(275,612),(375,570),18,34),
 23.8: K((188,625),(345,560),(440,530),16,28), 23.9: K((242,602),(400,540),(500,520),16,26), 24.0: K((285,590),(415,540),(505,518),14,26),
 24.1: K((318,567),(445,520),(560,495),14,25), 24.2: K((342,508),(470,480),(600,465),13,24), 24.3: K((350,482),(475,457),(600,445),13,24),
 24.4: K((365,516),(492,483),(610,465),13,24), 24.5: K((362,473),(487,448),(600,440),13,23), 24.6: K((355,466),(480,448),(590,440),12,22),
 24.7: K((328,466),(453,454),(530,447),12,20), 24.8: K((310,473),(432,462),(480,455),11,16),
 24.9: K((302,461),(412,455),(470,450),11,16), 25.0: K((309,444),(412,441),(463,437)), 25.2: K((326,456),(415,449),(498,441)),
 25.4: K((318,480),(401,473),(481,465)), 25.6: K((313,510),(388,494),(459,484)), 25.8: K((303,543),(369,528),(463,512)),
 26.3: K((292,608),(326,604),(376,598)), 26.4: K((283,622),(331,621),(397,615)), 26.65: K((299,599),(330,594),(376,594)),
 26.9: K((272,600),(348,591),(391,586),7,12), 27.15: K((268,604),(342,593),(384,591),7,12), 27.4: K((272,589),(355,584),(389,582),7,12),
 27.65: K((254,581),(337,581),(376,581),7,12), 27.9: K((272,581),(348,581),(391,583),7,12), 28.15: K((289,579),(369,584),(406,585),7,12),
 28.4: K((301,596),(373,602),(415,602),7,12), 28.65: K((302,585),(381,595),(418,598),7,12), 28.9: K((309,596),(382,612),(423,615),7,12),
 28.9333: K((314,604),(383,620),(425,624),8,12), 29.0: K((317,621),(375,631),(425,639),8,12), 29.0333: K((320,634),(377,644),(422,649),8,12),
 29.0667: K((330,650),(381,657),(421,663),8,12), 29.1: K((341,665),(381,669),(419,672),8,12), 29.1333: K((320,674),(388,680),(425,683),8,12),
 29.1667: K((327,684),(388,687),(430,687),8,12), 29.3: K((327,684),(388,687),(430,687),8,12)}


def reader(w, h):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", RAW, "-fps_mode", "passthrough", "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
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
    good = {i: v[1] for i, v in enumerate(tr) if v[0] >= 14 and i >= 8.5 * FPS}
    for t, (cx, cy, rx, ry) in MAN.items(): good[int(t * FPS)] = [cx, cy, rx, 0, 0, ry]
    xs = sorted(good); E = np.array([[np.interp(i, xs, [good[x][k] for x in xs]) for k in range(6)] for i in range(n)])
    E = np.stack([np.median(E[max(0, i - 2):i + 3], axis=0) for i in range(n)])
    # logo keluar bingkai (tapak tangan close-up)
    a, b = max(x for x in xs if x < 19 * FPS), min(x for x in xs if x > 21 * FPS)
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
    if t < 8.1 or e[1] + abs(e[5]) * 1.2 < 0 or e[0] - abs(e[2]) * 1.2 > 540: return f
    s = cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA); z = 1.07 if t < 11.2 else 1.26 if 23.2 < t < 25 else 1.17 if 22.1 < t < 23.3 else 1.12
    m = np.zeros((960, 540), np.uint8); q = e[:2] + z * (np.outer(np.cos(ANG), e[2:4]) + np.outer(np.sin(ANG), e[4:6]))
    cv2.fillPoly(m, [q.astype(np.int32)], 255)
    ycc = cv2.cvtColor(cv2.GaussianBlur(s, (5, 5), 0), cv2.COLOR_BGR2YCrCb).astype(int)
    skin = ((ycc[..., 1] - ycc[..., 2] > 21) & (ycc[..., 0] > 25)).astype(np.uint8) * 255
    skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    occ = np.zeros_like(skin)   # tangan sahaja (kawasan besar), lubang dalam diisi
    for c in cv2.findContours(skin, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(c) > 2500: cv2.drawContours(occ, [c], -1, 255, -1)
    if 16.9 < t < 18.2:   # tulisan gelap melekat di tepi lengan bukan kulit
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
