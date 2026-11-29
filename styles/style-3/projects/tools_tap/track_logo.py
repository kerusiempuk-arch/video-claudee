# Kesan logo baju (SIFT + RANSAC similarity) dan kaburkan bulatan; output track json + video.
import cv2, numpy as np, subprocess, json, sys
raw, out, trk = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = 1080, 1920
refs = []  # (time, cx, cy, r) dalam full-res
REFS = [(20.0, 686, 962, 300), (26.0, 1780//2 - 0, 0, 0)]
def grab(t):
    b = subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",raw,"-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(H,W,3)
sift = cv2.SIFT_create(nfeatures=3000)
clahe = cv2.createCLAHE(2.0,(8,8))
S = 0.5
def prep(img): return clahe.apply(cv2.cvtColor(cv2.resize(img,None,fx=S,fy=S,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY))
R = []
for t, cx, cy, r in json.loads(sys.argv[4]):
    g = prep(grab(t)); m = np.zeros_like(g); cv2.circle(m,(int(cx*S),int(cy*S)),int(r*S*0.95),255,-1)
    k, d = sift.detectAndCompute(g, m); R.append((k, d, np.array([cx*S, cy*S]), r*S)); print("ref", t, len(k))
bf = cv2.BFMatcher()
def frames():
    p = subprocess.Popen(["ffmpeg","-v","error","-i",raw,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W*H*3)
        if len(b) < W*H*3: return
        yield np.frombuffer(b,np.uint8).reshape(H,W,3)
det = []
for i, f in enumerate(frames()):
    g = prep(f); k, d = sift.detectAndCompute(g, None); best = None
    if d is not None and len(k) > 10:
        for rk, rd, c, r in R:
            ms = bf.knnMatch(rd, d, k=2)
            good = [a for a, b in (x for x in ms if len(x) == 2) if a.distance < 0.75*b.distance]
            if len(good) < 8: continue
            src = np.float32([rk[m.queryIdx].pt for m in good]); dst = np.float32([k[m.trainIdx].pt for m in good])
            M, inl = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=6)
            if M is None: continue
            n = int(inl.sum()); sc = np.hypot(M[0,0], M[1,0])
            if n >= 10 and 0.3 < sc < 4 and (best is None or n > best[0]):
                p = M @ np.array([c[0], c[1], 1.0]); best = (n, p[0]/S, p[1]/S, r*sc/S)
    det.append(best)
    if i % 100 == 0: print(i, best)
json.dump(det, open(trk, "w"))
