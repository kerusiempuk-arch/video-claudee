import cv2, numpy as np, subprocess, json, sys
raw, trk, out, chk = sys.argv[1:5]
W, H, FPS = 1080, 1920, 120.0
det = json.load(open(trk)); n = len(det)
# manual: (t0,t1,x0,y0,x1,y1) shirt-masked rects
MAN = [(5.6, 6.8, 0, 0, 1080, 900), (12.0, 13.1, 620, 0, 1080, 1400), (17.8, 18.55, 600, 0, 1080, 1000)]
# interpolate gaps <= 0.7 s, smooth
P = np.full((n, 3), np.nan)
for i, d in enumerate(det):
    if d: P[i] = d[1:]
ok = ~np.isnan(P[:, 0]); idx = np.arange(n)
for c in range(3):
    v = np.interp(idx, idx[ok], P[ok, c]); P[:, c] = v
# mark far-from-detection frames invalid
lastok = np.where(ok)[0]
dist = np.min(np.abs(idx[:, None] - lastok[None, :]), axis=1) if len(lastok) < 5000 else None
valid = dist <= int(0.7*FPS)
k = 9
for c in range(3):
    P[:, c] = np.convolve(np.pad(P[:, c], k//2, mode='edge'), np.ones(k)/k, mode='valid')
def blurred(f):
    s = cv2.resize(f, (W//36, H//64), interpolation=cv2.INTER_AREA)
    s = cv2.GaussianBlur(s, (0, 0), 1.2)
    return cv2.GaussianBlur(cv2.resize(s, (W, H), interpolation=cv2.INTER_LINEAR), (0, 0), 14)
dec = subprocess.Popen(["ffmpeg","-v","error","-i",raw,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
                        "-i",raw,"-map","0:v","-map","1:a","-c:v","libx264","-crf","16","-preset","fast","-pix_fmt","yuv420p","-c:a","copy","-shortest",out],stdin=subprocess.PIPE)
sheet = []
i = 0
while True:
    b = dec.stdout.read(W*H*3)
    if len(b) < W*H*3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); t = i/FPS
    m = np.zeros((H, W), np.float32)
    if i < n and valid[i]:
        cx, cy, r = P[i]
        cv2.ellipse(m, (int(cx), int(cy + 0.1*r)), (int(r*1.38), int(r*1.42)), 0, 0, 360, 1.0, -1)
    for t0, t1, x0, y0, x1, y1 in MAN:
        if t0 <= t < t1:
            hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
            sh = ((hsv[..., 1] < 60) | (hsv[..., 2] < 110)).astype(np.uint8)
            sh = cv2.morphologyEx(sh, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
            box = np.zeros_like(sh); box[y0:y1, x0:x1] = 1
            m = np.maximum(m, (sh & box).astype(np.float32))
    if m.any():
        hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
        skin = (((hsv[..., 0] < 25) | (hsv[..., 0] > 165)) & (hsv[..., 1] > 55) & (hsv[..., 2] > 50)).astype(np.uint8)
        skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
        skin = cv2.dilate(skin, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19)))
        m = cv2.GaussianBlur(m, (0, 0), 18)
        m = m * (1 - cv2.GaussianBlur(skin.astype(np.float32), (0, 0), 3))
        m = m[..., None]
        f = (f*(1-m) + blurred(f)*m).astype(np.uint8)
    enc.stdin.write(f.tobytes())
    if i % 60 == 0 and t >= 5.6: sheet.append(cv2.resize(f, (270, 480)))
    i += 1
enc.stdin.close(); enc.wait()
rows = [np.hstack(sheet[j:j+7] + [np.zeros((480,270,3),np.uint8)]*(7-len(sheet[j:j+7]))) for j in range(0, len(sheet), 7)]
cv2.imwrite(chk, np.vstack(rows)); print("frames", i)
