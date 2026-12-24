"""Buang logo peti sejuk di latar untuk stand_adjustable.py (jejak stiker epal, halusi ikut logo; tangan/produk kekal tajam).
Guna: .venv-style1/bin/python -I styles/style-4/projects/stand_adjustable_blur.py raw.mp4 raw_b.mp4 check.jpg"""
import sys, subprocess, numpy as np, cv2
RAW, OUT, CHK = sys.argv[1:4]
W, H, REF = 1080, 1920, 13.5
fps = subprocess.check_output("ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0".split() + [RAW], text=True).strip().strip(",")
F = eval(fps)
def frames():
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", RAW, "-fps_mode", "cfr", "-r", fps, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(W * H * 3)) == W * H * 3:
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
Y0, PADX = 800, 200
def hp(g): g = g.astype(np.float32); return g - cv2.GaussianBlur(g, (0, 0), 12)
strip, hps = [], []
for f in frames():
    s = cv2.copyMakeBorder(f[Y0:1600, 560:], 0, 0, 0, PADX, cv2.BORDER_CONSTANT, value=(90, 100, 100))
    strip.append(cv2.resize(cv2.cvtColor(s, cv2.COLOR_BGR2LAB)[:, :, 1:], None, fx=.5, fy=.5)); hps.append(hp(cv2.cvtColor(s, cv2.COLOR_BGR2GRAY)))
n = len(strip); r = int(REF * F)
# epal pada frame rujukan ~ (936,1200); logo ~ (990,980)
ax, ay = (936 - 560) // 2, (1200 - Y0) // 2; T = strip[r][ay - 38:ay + 38, ax - 38:ax + 38]
lx, ly = 990 - 560, 980 - Y0
L = hps[r][ly - 22:ly + 22, lx - 48:lx + 48]
A = np.full((n, 2), np.nan); S = np.zeros(n)
for i in range(n):
    R = cv2.matchTemplate(strip[i], T, cv2.TM_CCOEFF_NORMED); _, m, _, l = cv2.minMaxLoc(R)
    c = strip[i][l[1] + 8:l[1] + 68, l[0] + 8:l[0] + 68, 0]              # mesti betul-betul hijau (a* rendah)
    if m > .72 and (c < 120).mean() > .35: A[i] = ((l[0] + 38) * 2, (l[1] + 38) * 2); S[i] = m
def find(i, cx, cy, rx, ry):
    x0, y0 = int(max(0, cx - 48 - rx)), int(max(0, cy - 22 - ry)); R = hps[i][y0:int(cy + 22 + ry), x0:int(cx + 48 + rx)]
    if R.shape[0] < 44 or R.shape[1] < 96: return 0, 0, 0
    _, m, _, l = cv2.minMaxLoc(cv2.matchTemplate(R, L, cv2.TM_CCOEFF_NORMED)); return m, x0 + l[0] + 48, y0 + l[1] + 22
OFF = (lx - ax * 2, ly - ay * 2)
P = np.full((n, 2), np.nan); Q = np.zeros(n)
for order in (range(n), range(n - 1, -1, -1)):                            # ke depan & ke belakang
    last = None
    for i in order:
        c = []
        if last is not None: c.append(find(i, *last, 30, 26))
        if S[i]: c.append(find(i, A[i][0] + OFF[0], A[i][1] + OFF[1], 60, 45))
        m, x, y = max(c, default=(0, 0, 0))
        if m > .5: last = (x, y)
        elif last is not None and (S[i] == 0 or m < .3): last = None if m < .3 else last
        if m > max(.5, Q[i]): P[i] = (x, y); Q[i] = m
D = P - A                                                                 # beza logo–epal, dilicinkan antara frame yang pasti
idx = np.arange(n); ok = ~np.isnan(D[:, 0])
D = np.stack([np.interp(idx, idx[ok], D[ok, k]) for k in (0, 1)], 1)
est = np.isnan(P[:, 0]) & (S > 0); P[est] = (A + D)[est]
ok = ~np.isnan(P[:, 0]); prev = np.maximum.accumulate(np.where(ok, idx, -1)); nxt = np.minimum.accumulate(np.where(ok, idx, 10**6)[::-1])[::-1]
gap = ~ok & (nxt - prev < 1.3 * F) & (prev >= 0)
P2 = np.stack([np.interp(idx, idx[ok], P[ok, k]) for k in (0, 1)], 1); P[gap] = P2[gap]
# kunci manual (masa, x, y) – logo separuh keluar frame / epal tertutup tangan
KEYS = [
    [(0, 1057, 1021), (.2, 1060, 1015), (.4, 1041, 1011), (.6, 1025, 1003), (.8, 1008, 1008), (1, 971, 1010), (1.2, 938, 999)],
    [(3.1, 1070, 985), (3.4, 1085, 992), (3.6, 1105, 990)],
    [(7.9, 1100, 1030), (8.3, 1082, 1029), (8.6, 1078, 1031), (8.9, 1078, 1030), (9.2, 1084, 1026), (9.5, 1100, 1025)],
    [(12, 1105, 1000), (12.2, 1088, 1000), (12.4, 1075, 1002)],
    [(22.8, 900, 1038), (23, 902, 1038), (23.2, 918, 1032), (23.4, 927, 1022), (23.6, 925, 1019), (23.8, 915, 1015), (24, 915, 1003),
     (24.2, 915, 1001), (24.4, 912, 1000), (24.6, 910, 995), (24.8, 915, 990), (25, 910, 990), (25.2, 915, 987), (25.4, 915, 988),
     (25.8, 910, 987), (26, 905, 985), (26.2, 905, 986), (26.4, 905, 984), (26.6, 908, 984), (26.8, 910, 990), (27, 903, 994),
     (27.2, 918, 1006), (27.4, 933, 1014), (27.6, 950, 1024), (27.8, 975, 1027), (28, 983, 1028), (28.2, 985, 1035), (28.4, 978, 1033), (28.65, 973, 1036)],
]
for K in KEYS:
    t, x, y = np.array(K, float).T
    for i in range(int(np.ceil(t[0] * F)), min(n, int(t[-1] * F) + 1)): P[i] = (np.interp(i / F, t, x) - 560, np.interp(i / F, t, y) - Y0)
if "-v" in sys.argv:
  for i in range(0, n, 6): print(f"{i / F:5.2f} epal {S[i]:.2f} logo {Q[i]:.2f} {'interp' if gap[i] else 'ikut epal' if est[i] else ''} {P[i] + (560, Y0)}")
q = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", fps, "-i", "-", "-i", RAW,
    "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "copy", OUT], stdin=subprocess.PIPE)
tiles = []
for i, f in enumerate(frames()):
    f = f.copy(); cx, cy = (int(P[i][0] + 560), int(P[i][1] + Y0)) if P[i][0] == P[i][0] else (9999, 900)
    x0, x1, y0, y1 = max(0, cx - 110), min(W, cx + 110), max(0, cy - 75), min(H, cy + 75)
    if x1 - x0 > 12:
        z = f[y0:y1, x0:x1].astype(np.float32); lab = cv2.cvtColor(f[y0:y1, x0:x1], cv2.COLOR_BGR2LAB).astype(np.float32)
        chroma = np.abs(lab[:, :, 1:] - 128).sum(2); lum = lab[:, :, 0]
        fr = chroma < 16
        if fr.mean() > .08:
            med = np.median(lum[fr]); ok = fr & (np.abs(lum - med) < 45)          # permukaan peti sahaja
            ok = cv2.erode(ok.astype(np.uint8), np.ones((3, 3), np.uint8)); ok = cv2.morphologyEx(ok, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)) * fr
            src = (ok * (np.abs(lum - med) < 14)).astype(np.float32)[..., None]
            fill = cv2.GaussianBlur(z * src, (0, 0), 16) / np.maximum(cv2.GaussianBlur(src, (0, 0), 16), 1e-3)[..., None]
            yy, xx = np.mgrid[y0:y1, x0:x1]
            box = ((np.abs(xx - cx) < 66) & (np.abs(yy - cy) < 34)).astype(np.float32)
            M = (cv2.GaussianBlur(box, (0, 0), 6) * cv2.GaussianBlur(ok.astype(np.float32), (0, 0), 1.2))[..., None]
            f[y0:y1, x0:x1] = np.clip(z * (1 - M) + (fill + np.random.normal(0, 1.5, z.shape[:2] + (1,))) * M, 0, 255).astype(np.uint8)
    if i % 9 == 0:
        t = cv2.resize(f[860:1260, 680:], (140, 140)); cv2.putText(t, f"{i / F:.1f}", (4, 134), 0, .5, (0, 0, 255), 2); tiles.append(t)
    q.stdin.write(f.tobytes())
q.stdin.close(); q.wait()
while len(tiles) % 14: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(CHK, np.vstack([np.hstack(tiles[k:k + 14]) for k in range(0, len(tiles), 14)]))
