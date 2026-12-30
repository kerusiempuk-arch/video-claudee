"""Kaburkan kotak oren berjenama di kiri bawah latar (jejak ikut warna, kamera bergerak). Audio disalin.
Guna: .venv-style1/bin/python -I <fail ini> raw_b.mp4 raw_k.mp4"""
import sys, subprocess, cv2, numpy as np
RAW, OUT = sys.argv[1:3]; W, H, FPS = 1080, 1920, 30
RANGES = [(21.4, 25.6), (30.4, 99)]; X, Y = 420, 1000     # hanya x < 420 (klip merah kaki kerusi di kanan), y > 1000
r = subprocess.Popen(["ffmpeg","-v","error","-i",RAW,"-f","rawvideo","-pix_fmt","bgr24","-"], stdout=subprocess.PIPE)
w = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",RAW,
    "-map","0:v","-map","1:a","-c:a","copy","-c:v","libx264","-preset","veryfast","-crf","14","-g","15","-pix_fmt","yuv420p",OUT], stdin=subprocess.PIPE)
i = 0
while len(b := r.stdout.read(W*H*3)) == W*H*3:
    t = i / FPS; i += 1
    if any(a <= t <= c for a, c in RANGES):
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); roi = f[Y:, :X]
        hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
        m = (((hsv[...,0] < 13) | (hsv[...,0] > 172)) & (hsv[...,1] > 165) & (hsv[...,2] > 70)).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9)))
        m = cv2.morphologyEx(cv2.copyMakeBorder(m, 90, 90, 90, 90, cv2.BORDER_REPLICATE), cv2.MORPH_CLOSE, np.ones((75, 75)))[90:-90, 90:-90]
        m = cv2.GaussianBlur(cv2.dilate(m, np.ones((13, 13))).astype(np.float32), (0, 0), 5)[..., None]
        f[Y:, :X] = (roi * (1 - m) + cv2.GaussianBlur(roi, (0, 0), 38) * m).astype(np.uint8); b = f.tobytes()
    w.stdin.write(b)
w.stdin.close(); w.wait()
