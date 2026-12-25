"""Kaburkan logo pada beg plastik di latar (video test_pen sahaja) – kotak ikut masa.
Guna: .venv-style1/bin/python -I <fail ini> raw_b.mp4 raw_c.mp4"""
import sys, subprocess, cv2, numpy as np
RAW, OUT = sys.argv[1:3]; W, H = 1080, 1920
K = [(32.33, 660, 1350, 835, 1590), (32.5, 680, 1370, 835, 1590), (32.83, 725, 1450, 885, 1700), (33.17, 720, 1455, 880, 1720), (33.5, 680, 1510, 820, 1745),
     (33.83, 610, 1470, 720, 1720), (34.17, 490, 1400, 640, 1700), (34.5, 510, 1385, 675, 1620), (34.83, 555, 1385, 705, 1630),
     (35.17, 650, 1365, 790, 1640), (35.5, 695, 1465, 880, 1750), (35.83, 745, 1575, 935, 1930), (36.17, 775, 1555, 970, 1940),
     (36.5, 835, 1600, 1045, 1940), (36.83, 850, 1620, 1045, 1940), (37.2, 690, 1640, 860, 1940)]
T = [k[0] for k in K]
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", RAW, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
q = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", RAW,
    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "copy", OUT], stdin=subprocess.PIPE)
i = 0
while len(b := p.stdout.read(W*H*3)) == W*H*3:
    t = i/30; i += 1
    if T[0] <= t <= T[-1]:
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
        x0, y0, x1, y1 = [int(np.interp(t, T, [k[j] for k in K])) for j in range(1, 5)]
        x0 -= 25; y0 -= 25; x1 += 25; y1 += 25
        M = np.zeros((H, W), np.float32); cv2.rectangle(M, (x0, y0), (x1, y1), 1, -1); M = cv2.GaussianBlur(M, (0, 0), 10)[..., None]
        a, c = max(0, y0-80), H
        r = f[a:c]; f[a:c] = (cv2.GaussianBlur(r, (0, 0), 24)*M[a:c] + r*(1-M[a:c])).astype(np.uint8)
        b = f.tobytes()
    q.stdin.write(b)
q.stdin.close(); q.wait()
