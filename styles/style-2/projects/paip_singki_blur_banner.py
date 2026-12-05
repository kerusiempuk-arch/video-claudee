# Khas video paip singki: python3 -I paip_singki_blur_banner.py raw.mp4 raw_blur.mp4 (perlu opencv-python-headless, scipy, onnxruntime, MODNet di /root/.cache/modnet/modnet.onnx dari huggingface.co/Xenova/modnet)
# Kaburkan banner (tulisan) di latar: kawasan ungu diisi per lajur dari atas, tolak orang (MODNet) & paip (komponen gelap besar)
import sys, subprocess, cv2, numpy as np, onnxruntime as ort
from scipy.ndimage import median_filter, maximum_filter, uniform_filter1d
src, dst = sys.argv[1], sys.argv[2]
dbg_times = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
W, H, FPS = 1080, 1920, 60
sess = ort.InferenceSession('/root/.cache/modnet/modnet.onnx')
def matte(img):
    x = cv2.resize(img, (288, 512))[..., ::-1].astype(np.float32) / 127.5 - 1
    return sess.run(None, {'input': x.transpose(2, 0, 1)[None]})[0][0, 0]   # 512x288
K = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
prev_low = None
def process(img):
    global prev_low
    sm = cv2.resize(img, (540, 960))
    hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV); h, s, v = [hsv[..., i].astype(int) for i in range(3)]
    P = (((h >= 125) & (h <= 172)) & (s >= 40) & (v >= 60)).astype(np.uint8)
    P = cv2.morphologyEx(P, cv2.MORPH_OPEN, K(5))
    cnt = P.cumsum(0)
    ys = np.arange(960)[:, None]
    low = np.where(P > 0, ys, -1).max(0).astype(float)          # baris ungu terendah tiap lajur
    low[cnt[-1] < 8] = -1
    low = median_filter(low, 9, mode='nearest')                 # buang bintik
    low = maximum_filter(low, 81, mode='nearest')              # papan putih (kosong) ikut dikaburkan
    pad = np.concatenate([np.full(130, low[0]), low])
    low = np.array([pad[x:x+131].max() for x in range(540)])    # lanjut ke kanan 130 px (teks di tepi papan putih)
    low = uniform_filter1d(low, 31, mode='nearest')
    low = np.minimum(low, 0.68 * 960)
    if prev_low is not None: low = 0.6 * low + 0.4 * prev_low
    prev_low = low
    R = (ys <= low[None, :] + 60).astype(np.uint8)
    # orang
    m = cv2.resize(matte(img), (540, 960)); person = (m > 0.35).astype(np.uint8)
    dens = cv2.blur(P.astype(np.float32), (25, 25))
    person[dens > 0.45] = 0                                      # celah antara lengan yang penuh banner
    strip = (((v < 115) & (s > 100)) | ((s < 30) & (v > 165))).astype(np.uint8)   # jalur coklat gelap + huruf putih
    strip = cv2.morphologyEx(strip, cv2.MORPH_CLOSE, K(7)); strip[:int(0.48 * 960)] = 0
    person[strip > 0] = 0
    person = cv2.morphologyEx(person, cv2.MORPH_OPEN, K(5))
    person = cv2.dilate(person, K(7))
    # paip: komponen gelap besar di bahagian bawah
    dark = ((v < 75) & (s < 70)).astype(np.uint8)
    dark = cv2.morphologyEx(dark, cv2.MORPH_CLOSE, K(3))
    n, lab, st, cen = cv2.connectedComponentsWithStats(dark)
    tap = np.zeros_like(dark)
    for i in range(1, n):
        w_, h_, ar_ = st[i, cv2.CC_STAT_WIDTH], st[i, cv2.CC_STAT_HEIGHT], st[i, cv2.CC_STAT_AREA]
        if ar_ > 600 and cen[i][1] > 0.30 * 960 and max(h_, w_) > 30 and ar_ > 0.2 * w_ * h_:
            tap[lab == i] = 1
    tap[dens > 0.45] = 0                                         # huruf atas latar ungu = teks, bukan paip
    tap = cv2.dilate(tap, K(9))
    M = R & (1 - person) & (1 - tap)
    a = cv2.GaussianBlur(cv2.resize(M.astype(np.float32), (W, H)), (0, 0), 5)[..., None]
    bl = cv2.GaussianBlur(cv2.resize(img, (270, 480)), (0, 0), 5); bl = cv2.resize(bl, (W, H))
    return (img * (1 - a) + bl * a).astype(np.uint8), M
if dbg_times:
    outs = []
    for t in dbg_times:
        img = cv2.imdecode(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',src,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout,np.uint8),1)
        prev_low = None
        o, M = process(img); outs.append(cv2.resize(o, (360, 640)))
    cv2.imwrite(dst, np.hstack(outs)); sys.exit()
rd = subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'], stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',src,
    '-map','0:v','-map','1:a','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','copy','-shortest',dst], stdin=subprocess.PIPE)
fs = W * H * 3; k = 0
while True:
    b = rd.stdout.read(fs)
    if len(b) < fs: break
    o, _ = process(np.frombuffer(b, np.uint8).reshape(H, W, 3)); wr.stdin.write(o.tobytes()); k += 1
    if k % 300 == 0: print(k, flush=True)
wr.stdin.close(); wr.wait(); print('done', k)
