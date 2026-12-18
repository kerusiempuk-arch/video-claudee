# Penggali lubang (cangkuk) (Drive 1fkKeHQpHJIbsZ6WhG2C2_WkgPMfYoSuJ). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    # (mula, tamat),  # "aaa" / "okay" / ulangan pertama / ayat tak habis
]
SRC_END = 26.00        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.4         # muka di awal/hujung, tangan + produk di tengah

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 21.00
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju ungu: biru-ungu tenggelam → kuning

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.20, W_(("Penggali", 0.00, False), ("lubang", 0.54, True))),
    (2.14, W_(("ataupun", 1.20, False), ("orang", 1.90, False))),
    (3.00, W_(("kampung", 2.14, False), ("panggil", 2.64, False))),
    (3.88, W_(("cok", 3.00, True), ("betul", 3.26, True))),
    (5.44, W_(("Ini", 4.36, False), ("siap", 4.62, False), ("ada", 5.00, False))),
    (5.86, W_(("stand", 5.44, True))),
    (6.50, W_(("tempat", 5.86, False), ("kita", 6.16, False), ("nak", 6.34, False))),
    (7.52, W_(("pijak", 6.50, True), ("kaki", 6.76, False), ("lagi", 7.20, False))),
    (8.72, W_(("Dia", 7.92, False), ("melengkung", 8.04, True))),
    (9.78, W_(("Besi", 9.00, False), ("dia", 9.22, False), ("tebal", 9.34, True))),
    (10.98, W_(("hujung", 9.96, False), ("dia", 10.16, False), ("tajam", 10.36, True))),
    (11.58, W_(("Jadinya", 11.12, False))),
    (12.34, W_(("kita", 11.92, False), ("contoh", 12.02, False))),
    (12.76, W_(("macam", 12.34, False), ("ni", 12.58, False))),
    (13.44, W_(("kita", 12.96, False), ("cucuk", 13.10, True))),
    (14.06, W_(("kat", 13.44, False), ("tanah", 13.62, True))),
    (14.82, W_(("pijak", 14.28, True), ("saja", 14.62, False))),
    (15.28, W_(("macam", 14.82, False), ("ni", 15.08, False))),
    (15.64, W_(("dia", 15.42, False), ("lagi", 15.46, False))),
    (16.30, W_(("senang", 15.64, True), ("masuk", 15.88, True))),
    (17.20, W_(("Harga", 16.62, False), ("sangat", 16.88, False))),
    (17.80, W_(("berbaloi", 17.20, True))),
    (18.74, W_(("Berminat", 17.94, False), ("dengan", 18.34, False))),
    (19.46, W_(("cangkuk", 18.74, True), ("penggali", 19.14, False))),
    (20.08, W_(("lubang", 19.46, True), ("ni", 19.86, False))),
    (20.56, W_(("dapatkan", 20.26, False))),
    (20.78, W_(("di", 20.56, True), ("beg", 20.66, True))),
    (21.00, W_(("kuning", 20.78, True))),
]
HOOK = dict(end=3.88, y=100, kicker="cangkuk penggali", title="lubang",
            options=[("Penggali lubang", "01"), ("Cok betul", "02")], select_at=[0.00, 3.00])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (4.36, 8.72, "kelebihan", "1 / 3", "ada stand pijak"),
    (8.80, 11.58, "kelebihan", "2 / 3", "besi tebal, tajam"),
    (11.92, 17.80, "kelebihan", "3 / 3", "senang masuk"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (5.44, 8.65, "ada stand ✓", 50, 260, 2.0),
    (6.50, 8.65, "pijak kaki ✓", 80, 340, -1.5),
    (8.04, 8.65, "melengkung ✓", 110, 420, 1.5),
    (9.34, 11.50, "besi tebal ✓", 50, 260, 2.0),
    (10.36, 11.50, "hujung tajam ✓", 80, 340, -1.5),
    (13.62, 16.50, "cucuk tanah", 50, 260, 2.0),
    (14.28, 16.50, "pijak saja ✓", 80, 340, -1.5),
    (15.64, 16.50, "senang masuk ✓", 110, 420, 1.5),
    (16.88, 17.84, "harga berbaloi ✓", 50, 260, 2.0),
]
CIRCLES = []
PHOTOS = [  # gambar produk owner (dari video Sekop) – (mula, tamat, fail, x, y, lebar, sudut), masa SELEPAS dipotong
    (1.20, 3.88, "cangkul_assets/ladang.jpg", 610, 770, 400, 3.0),    # "penggali lubang … orang kampung"
    (6.50, 8.72, "cangkul_assets/pijak.jpg", 680, 770, 340, 3.0),     # "tempat kita nak pijak kaki"
    (9.34, 11.00, "cangkul_assets/tebal.jpg", 530, 770, 500, -2.5),   # "besi dia tebal, hujung tajam"
    (15.64, 17.10, "cangkul_assets/kuat.jpg", 520, 770, 520, -2.5),   # "senang masuk"
]
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=25.5, name="Penggali Lubang", points=["Ada stand pijak", "Hujung tajam", "Senang masuk"], text_up=150),
    dict(at=8.5, name="Penggali Lubang", points=["Besi tebal", "Melengkung", "Harga berbaloi"]),
]
CTA = dict(title="berbaloi", title_at=17.94, title_y=840, card_at=18.10, card_y=1460,
           card_label="Penggali Lubang", name="Cangkuk Penggali Lubang", tags="stand pijak · tajam · berbaloi",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
