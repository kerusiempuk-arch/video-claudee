# Test pen elektrik (Drive 1O_lEvhmdS7NOfVUN1J1XGTcnEhg8xR3L). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.98, 6.65),    # "okey, aa, kalau te- kalau te-"
    (11.05, 12.80),  # "okey, ini tanpa sentuh–" (ulang; kekal ambilan kedua)
    (14.00, 14.25),  # "okay"
    (18.25, 18.45),  # "okay"
    (24.23, 24.73),  # "okay"
    (27.78, 28.05),  # "aa" sebelum "contoh"
    (38.70, 40.45),  # "haa.. kak.. kak.."
    (47.00, 47.60),  # "okay"
    (58.20, 59.05),  # "anti–" (gagap; kekal "anti slip" kedua)
]
SRC_END = 63.2
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 44.18
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.42, W_(("Menggunakan", 0.00, False), ("alat", 1.02, False))),
    (2.24, W_(("test pen", 1.42, True), ("ni", 1.96, False))),
    (3.04, W_(("untuk", 2.24, False), ("nak", 2.48, False), ("menguji", 2.70, False))),
    (3.64, W_(("elektrik", 3.04, True))),
    (4.94, W_(("Kalau", 3.64, False), ("test pen", 3.94, False), ("biasa", 4.42, True))),
    (5.38, W_(("kita", 4.94, False), ("kena", 5.16, False))),
    (6.16, W_(("sentuh", 5.38, False), ("dawai", 5.72, True))),
    (7.92, W_(("baru", 6.16, False), ("dia", 6.42, False), ("menyala", 7.26, True))),
    (9.02, W_(("Tanpa", 7.92, False), ("sentuh", 8.24, False), ("dawai", 8.54, True))),
    (10.02, W_(("Tengok,", 9.02, False), ("aku", 9.40, False), ("letak", 9.54, False))),
    (11.10, W_(("ini", 10.02, False), ("wire", 10.36, True), ("ni", 10.72, False))),
    (12.12, W_(("Bahagian", 11.10, False), ("luar", 11.32, True), ("saja", 11.72, False))),
    (12.86, W_(("aku", 12.12, False), ("letak", 12.22, False), ("sini", 12.44, False))),
    (14.56, W_(("tengok dia", 12.86, False), ("terus", 13.52, False), ("menyala", 13.70, True))),
    (15.62, W_(("Dia dapat", 14.56, False), ("kesan", 14.94, True))),
    (16.36, W_(("arus", 15.62, True), ("elektrik", 15.76, True))),
    (17.38, W_(("dalam", 16.36, False), ("wire", 16.64, False), ("ni", 17.04, False))),
    (18.50, W_(("Kalau", 17.38, False), ("nak", 17.54, False), ("kesan", 17.74, False))),
    (19.10, W_(("wire", 18.50, False), ("putus", 18.62, True))),
    (20.30, W_(("pun boleh", 19.10, False), ("juga", 19.76, False))),
    (21.02, W_(("Contoh,", 20.30, False), ("kalau", 20.82, False))),
    (22.00, W_(("kat", 21.02, False), ("sini", 21.20, False))),
    (23.28, W_(("dia", 22.00, False), ("menyala", 22.14, True), ("api dia", 22.60, False))),
    (24.08, W_(("Tiba-tiba", 23.28, False))),
    (25.30, W_(("sentuh", 24.08, False), ("bahagian", 24.40, False), ("sini", 24.72, False))),
    (26.62, W_(("api dia", 25.30, False), ("tak", 25.74, True), ("menyala", 25.82, True))),
    (27.20, W_(("Bermakna", 26.62, False))),
    (27.94, W_(("ada", 27.20, False), ("putus", 27.38, True))),  # TEKAAN: Whisper dengar "sam tirong" – owner sahkan
    (28.80, W_(("kat", 27.94, False), ("wire", 28.10, False), ("ni", 28.48, False))),
    (29.88, W_(("Kat", 28.80, False), ("sini", 29.24, False), ("pun", 29.54, False))),
    (30.74, W_(("tengok", 29.88, False), ("aku", 30.06, False), ("sentuh", 30.28, False))),
    (31.78, W_(("kat", 30.74, False), ("bahagian", 30.96, False), ("switch", 31.22, True))),
    (33.18, W_(("tengok dia", 31.78, False), ("menyala", 32.40, True), ("juga", 32.80, False))),
    (34.48, W_(("Kat sini", 33.18, False), ("dia", 33.90, False), ("menyala", 34.04, True))),
    (35.48, W_(("kalau", 34.48, False), ("menggunakan", 34.78, False))),
    (36.50, W_(("test pen", 35.48, False), ("biasa", 35.92, True))),
    (37.46, W_(("dia", 36.50, False), ("tak", 36.60, True), ("menyala", 36.76, False))),
    (38.18, W_(("Lagi", 37.46, False), ("satu", 37.70, False))),
    (39.12, W_(("dia", 38.18, False), ("lebih", 38.34, False), ("selamat", 38.56, True))),
    (40.14, W_(("Pemegang", 39.12, False), ("dia pun", 39.70, False))),
    (41.34, W_(("tengok", 40.14, False), ("macam", 40.80, False), ("ni", 41.10, False))),
    (42.14, W_(("anti slip", 41.34, True))),
    (42.90, W_(("Berminat?", 42.14, False), ("dapatkan", 42.52, False))),
    (44.18, W_(("di", 42.90, False), ("beg", 43.00, True), ("kuning", 43.14, True))),
]
HOOK = dict(end=8.92, y=100, kicker="test pen untuk uji", title="elektrik",
            options=[("Test pen biasa", "01"), ("Tanpa sentuh dawai", "02")], select_at=[3.94, 7.92])
SECTIONS = [  # (mula, tamat, label, "n / 4", subtajuk)
    (8.92, 17.38, "kelebihan", "1 / 4", "tanpa sentuh dawai"),
    (17.38, 28.80, "kelebihan", "2 / 4", "kesan wire putus"),
    (28.80, 37.46, "kelebihan", "3 / 4", "sentuh switch pun menyala"),
    (37.46, 42.14, "kelebihan", "4 / 4", "lebih selamat"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (11.10, 17.25, "bahagian luar saja", 50, 250, 2.0),
    (13.70, 17.25, "terus menyala ✓", 80, 320, -1.5),
    (15.62, 17.25, "kesan arus elektrik", 110, 390, 1.5),
    (22.14, 28.70, "sini: menyala ✓", 50, 250, 2.0),
    (25.74, 28.70, "sini: tak menyala ✗", 80, 320, -1.5),
    (27.20, 28.70, "= wire putus", 110, 390, 1.5),
    (31.22, 37.35, "sentuh switch ✓", 50, 250, 2.0),
    (32.40, 37.35, "menyala juga", 80, 320, -1.5),
    (35.48, 37.35, "test pen biasa ✗", 110, 390, 1.5),
    (39.90, 42.05, "pemegang", 50, 250, 2.0),
    (41.34, 42.05, "anti slip ✓", 80, 320, -1.5),
]
CIRCLES = []
BIG_WORDS = [  # "putus." @18.62 dibuang – tutup muka
    (38.56, 39.85, "selamat", True)]
COVERS = [  # at = masa video ASAL
    dict(at=61.5, name="Test Pen Elektrik", points=["tanpa sentuh dawai", "kesan wire putus", "anti slip"]),
    dict(at=57.0, name="Test Pen Elektrik", points=["terus menyala", "sentuh switch pun boleh", "lebih selamat"]),
]
CTA = dict(title="selamat", title_at=42.14, title_y=840, card_at=42.30, card_y=1180,
           card_label="Test Pen", name="Test Pen Elektrik", tags="tanpa sentuh · kesan putus · anti slip",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
