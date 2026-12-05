# Kaburkan tulisan pada banner / poster berwarna di latar, orang & produk (paip, botol gelap) kekal tajam.
# python3 -I styles/style-2/scripts/blur-banner.py <raw.mp4> <raw_blur.mp4> [--debug 1,9,18 --debug-out dbg.jpg]
#   --hue 125,172   julat hue OpenCV (0-179) warna banner (default ungu/magenta; merah ~0,10 / biru ~95,125 / hijau ~40,85)
#   --cap 0.68      had bawah kawasan kabur (pecahan tinggi frame) – di atas meja/singki
#   --pad 60        lanjut ke bawah dari baris warna banner terendah (px pada 540x960) – jalur teks bawah warna lain
#   --extend 130    lanjut ke kanan (px 540x960) – teks di tepi papan/kertas putih yang menutup banner
#   --dark-strip    juga kabur jalur coklat gelap + huruf putih di bahagian bawah banner walau di celah lengan
# Perlu: pip install opencv-python-headless scipy onnxruntime; MODNet (topeng orang):
#   curl -sSL -o /root/.cache/modnet/modnet.onnx https://huggingface.co/Xenova/modnet/resolve/main/onnx/model.onnx
# Contoh: projects/paip_singki.py (banner ungu "KARNIVAL…" di belakang singki).
import argparse, json, subprocess, cv2, numpy as np, onnxruntime as ort
from scipy.ndimage import median_filter, maximum_filter, uniform_filter1d
ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('dst', nargs='?')
ap.add_argument('--hue', default='125,172'); ap.add_argument('--cap', type=float, default=0.68)
ap.add_argument('--pad', type=int, default=60); ap.add_argument('--extend', type=int, default=130)
ap.add_argument('--dark-strip', action='store_true')
ap.add_argument('--debug'); ap.add_argument('--debug-out', default='blur_banner_dbg.jpg')
ap.add_argument('--model', default='/root/.cache/modnet/modnet.onnx')
A = ap.parse_args(); HLO, HHI = map(int, A.hue.split(','))
pr = json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate:stream_side_data=rotation','-of','json',A.src],capture_output=True,text=True).stdout)['streams'][0]
W, H = pr['width'], pr['height']
if any(abs(sd.get('rotation', 0)) == 90 for sd in pr.get('side_data_list', [])): W, H = H, W
FPS = pr['r_frame_rate']
sess = ort.InferenceSession(A.model)
def matte(img):
    x = cv2.resize(img, (288, 512))[..., ::-1].astype(np.float32) / 127.5 - 1
    return sess.run(None, {'input': x.transpose(2, 0, 1)[None]})[0][0, 0]
K = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
prev_low = None
def process(img):
    global prev_low
    sm = cv2.resize(img, (540, 960))
    hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV); h, s, v = [hsv[..., i].astype(int) for i in range(3)]
    P = (((h >= HLO) & (h <= HHI)) & (s >= 40) & (v >= 60)).astype(np.uint8)
    P = cv2.morphologyEx(P, cv2.MORPH_OPEN, K(5))
    ys = np.arange(960)[:, None]
    low = np.where(P > 0, ys, -1).max(0).astype(float)           # baris warna banner terendah tiap lajur
    low[P.sum(0) < 8] = -1
    low = median_filter(low, 9, mode='nearest')
    low = maximum_filter(low, 81, mode='nearest')
    pad = np.concatenate([np.full(A.extend, low[0]), low])
    low = np.array([pad[x:x + A.extend + 1].max() for x in range(540)])
    low = uniform_filter1d(low, 31, mode='nearest')
    low = np.minimum(low, A.cap * 960)
    if prev_low is not None: low = 0.6 * low + 0.4 * prev_low
    prev_low = low
    R = (ys <= low[None, :] + A.pad).astype(np.uint8)
    m = cv2.resize(matte(img), (540, 960)); person = (m > 0.35).astype(np.uint8)
    dens = cv2.blur(P.astype(np.float32), (25, 25))
    person[dens > 0.45] = 0                                       # celah antara lengan yang penuh banner
    if A.dark_strip:
        strip = (((v < 115) & (s > 100)) | ((s < 30) & (v > 165))).astype(np.uint8)
        strip = cv2.morphologyEx(strip, cv2.MORPH_CLOSE, K(7)); strip[:int(0.48 * 960)] = 0
        person[strip > 0] = 0
    person = cv2.morphologyEx(person, cv2.MORPH_OPEN, K(5))
    person = cv2.dilate(person, K(7))
    dark = ((v < 75) & (s < 70)).astype(np.uint8)                 # produk hitam (paip dll.)
    dark = cv2.morphologyEx(dark, cv2.MORPH_CLOSE, K(3))
    n, lab, st, cen = cv2.connectedComponentsWithStats(dark)
    prod = np.zeros_like(dark)
    for i in range(1, n):
        w_, h_, ar_ = st[i, cv2.CC_STAT_WIDTH], st[i, cv2.CC_STAT_HEIGHT], st[i, cv2.CC_STAT_AREA]
        if ar_ > 600 and cen[i][1] > 0.30 * 960 and max(h_, w_) > 30 and ar_ > 0.2 * w_ * h_:
            prod[lab == i] = 1
    prod[dens > 0.45] = 0                                         # huruf atas latar banner = teks
    prod = cv2.dilate(prod, K(9))
    Mk = R & (1 - person) & (1 - prod)
    a = cv2.GaussianBlur(cv2.resize(Mk.astype(np.float32), (W, H)), (0, 0), 5)[..., None]
    bl = cv2.resize(cv2.GaussianBlur(cv2.resize(img, (W // 4, H // 4)), (0, 0), 5), (W, H))
    return (img * (1 - a) + bl * a).astype(np.uint8)
def frame_at(t):
    b = subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',A.src,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
    return cv2.imdecode(np.frombuffer(b, np.uint8), 1)
if A.debug:
    outs = []
    for t in map(float, A.debug.split(',')):
        prev_low = None; outs.append(cv2.resize(process(frame_at(t)), (360, 640)))
    cv2.imwrite(A.debug_out, np.hstack(outs)); print('->', A.debug_out); raise SystemExit
rd = subprocess.Popen(['ffmpeg','-v','error','-i',A.src,'-f','rawvideo','-pix_fmt','bgr24','-'], stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',FPS,'-i','-','-i',A.src,
    '-map','0:v','-map','1:a?','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','copy','-shortest',A.dst], stdin=subprocess.PIPE)
fs = W * H * 3; k = 0
while True:
    b = rd.stdout.read(fs)
    if len(b) < fs: break
    wr.stdin.write(process(np.frombuffer(b, np.uint8).reshape(H, W, 3)).tobytes()); k += 1
    if k % 600 == 0: print(k, flush=True)
wr.stdin.close(); wr.wait(); print('->', A.dst, k, 'frames')
