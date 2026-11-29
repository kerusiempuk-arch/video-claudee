# Umpan tikus (Drive 1xjZ5mkOoxKNuvH2uCUPDTW94oITFWMy0) — Style 3
# Bina: python3 -I styles/style-3/build.py work/vid1/raw.mp4 styles/style-3/projects/umpan.py work/vid1/hf

REMOVE = [
    (2.15, 2.88),    # "aa, ini dia"
    (4.37, 5.44),    # "aa, bentuk dia, aa" (ayat tak habis)
    (7.25, 9.63),    # "aa, bentuk dia dekat ada" (cubaan pertama)
    (10.30, 10.36),  # "aa"
    (12.15, 12.98),  # "okey, aa"
    (13.81, 14.33),  # "okey"
    (15.72, 18.44),  # "nak, nak" (ulang)
]
SRC_END = 22.25     # owner: tamat terus selepas "klik beg kuning ni"
TAIL = 0.1

# Kepala di atas frame (y ~5–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 12.32
HEADS = [
    dict(start=0.0, end=2.23, kicker="Nak rumah", title="Bebas tikus."),
    dict(start=2.23, end=3.56, kicker="Ini dia", title="Umpan tikus."),
    dict(start=3.56, end=7.32, kicker="Cara guna", title="Tabur je.",
         pills=[(5.68, "Bentuk macam biji beras")]),
    dict(start=7.32, end=9.20, kicker="Senang guna", title="Sangat berkesan.",
         pills=[(7.40, "Senang nak guna")]),
]
IMAGES = []   # tiada gambar produk diberi
CTA = dict(start=9.20, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/vid1/raw.mp4 19.6 work/vid1/cover.png --style 3 --title "Umpan Tikus." \
#   --kicker "Senang guna · Berkesan" --pills "Tabur je,Macam biji beras,Sangat berkesan" --pos bottom --y 1420   # teks di bawah paket, tak tutup muka
