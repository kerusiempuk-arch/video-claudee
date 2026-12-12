# Dawai ampaian (tali dawai bersalut plastik + cangkuk) (Drive 1mY8e5tOJr2ifmiGEUZUzZzpCk4TudnoZ). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
REMOVE = [
    (0.0, 0.74),  # "aaa/nah" sebelum "ni dawai"
    (28.56, 28.84),  # "ha" sebelum "karabiner"
    (34.50, 34.82),  # "nah/ha" sebelum "sangat sesuai"
]
SRC_END = 37.80   # potong terus selepas "beg kuning"
TAIL = 0.0
PUNCH_Y = 0.25
# RAW = raw_blur.mp4 – plat kereta hitam di latar dikaburkan dengan tools/blur_plate_track.py:
#   --range 18.3:22.4 --seed 18.6:5,1100,35,12 --seed 19.0:20,1104,30,11 --seed 19.4:8,1102,32,10 --seed 19.8:45,1067,30,10
#   --seed 20.2:92,1037,30,10 --seed 20.6:112,1032,33,10 --seed 21.0:108,1065,28,10 --seed 21.4:95,1099,33,10 --seed 21.8:40,1117,30,10
END = 31.30
CAPTION_Y = 740       # 680 kena dagu masa dia tunduk (22–24 s)
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.66, W_(("Ni", 0.00, False), ("dawai", 0.20, True))),
    (1.32, W_(("untuk", 0.66, False), ("buat", 1.12, False))),
    (1.96, W_(("ampaian", 1.32, True))),
    (2.96, W_(("ataupun", 1.96, False), ("nak", 2.62, False))),
    (3.86, W_(("buat", 2.96, False), ("ikat", 3.42, True))),
    (4.88, W_(("tali,", 3.86, False), ("kanvas", 4.40, True))),
    (5.84, W_(("ke", 4.88, False), ("apa", 4.94, False), ("semua", 5.08, False))),
    (6.12, W_(("boleh", 5.84, False))),
    (7.20, W_(("heavy duty", 6.12, True))),
    (8.30, W_(("Dia", 7.20, False), ("tak", 7.30, False), ("berkarat", 7.44, True))),
    (9.20, W_(("Tengok", 8.30, False))),
    (10.26, W_(("ni", 9.20, False), ("bahagian", 9.34, False), ("luar", 9.68, False))),
    (10.62, W_(("dia", 10.26, False), ("salut", 10.38, False))),
    (11.66, W_(("dengan", 10.62, False), ("plastik", 10.90, True))),
    (12.22, W_(("Jadinya", 11.66, False), ("dia", 12.12, False))),
    (13.22, W_(("lagi", 12.22, False), ("tahan", 12.44, True), ("lama", 12.68, True))),
    (14.02, W_(("Bahagian", 13.22, False), ("hujung", 13.38, False))),
    (14.80, W_(("kedua-dua", 14.02, False), ("hujung", 14.30, False))),
    (15.64, W_(("dia", 14.80, False), ("ada", 15.04, False), ("cangkuk", 15.20, True))),
    (16.32, W_(("Macam", 15.64, False), ("ni", 15.84, False))),
    (17.06, W_(("kita", 16.32, False), ("cangkuk", 16.58, True))),
    (17.80, W_(("macam", 17.06, False), ("tu", 17.20, False), ("je", 17.30, False))),
    (18.54, W_(("Dia", 17.80, False), ("terbuka", 18.12, True))),
    (19.02, W_(("macam", 18.54, False), ("ni", 18.82, False))),
    (19.98, W_(("kita", 19.02, False), ("cangkuk", 19.20, True), ("saja", 19.54, False))),
    (20.72, W_(("Tak", 19.98, False), ("payah", 20.06, False), ("nak", 20.24, False), ("ikat", 20.44, True))),
    (21.68, W_(("tak", 20.72, False), ("payah", 20.86, False), ("nak", 21.06, False))),
    (22.32, W_(("simpul", 21.68, True))),
    (22.88, W_(("Begitu", 22.32, False), ("juga", 22.58, False))),
    (23.74, W_(("bahagian", 22.88, False), ("sini", 23.24, False))),
    (24.56, W_(("karabiner", 23.74, True))),
    (25.40, W_(("Dia", 24.56, False), ("ada", 24.70, False), ("pelbagai", 24.96, False))),
    (25.80, W_(("saiz", 25.40, True))),
    (26.70, W_(("kepanjangan", 25.80, False), ("dia", 26.50, False))),
    (27.52, W_(("Yang", 26.70, False), ("aku", 27.20, False), ("ni", 27.28, False))),
    (28.50, W_(("30", 27.52, True), ("meter", 27.82, True))),
    (29.02, W_(("Sangat", 28.50, False), ("sesuai", 28.64, False))),
    (30.26, W_(("nak", 29.02, False), ("buat", 29.16, False), ("ampaian", 29.26, True))),
    (30.78, W_(("Berminat", 30.26, False))),
    (31.30, W_(("klik", 30.78, False), ("beg", 30.90, True), ("kuning", 31.02, True))),
]
HOOK = dict(end=6.12, y=100, kicker="dawai untuk", title="ampaian",
            options=[("Ampaian", "01"), ("Ikat tali kanvas", "02")], select_at=[1.32, 3.42])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.12, 13.22, "kelebihan", "1 / 3", "heavy duty"),
    (13.22, 24.56, "kelebihan", "2 / 3", "cangkuk di hujung"),
    (24.56, 30.26, "kelebihan", "3 / 3", "30 meter"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.36, 9.10, "heavy duty ✓", 50, 250, 2.0),
    (7.44, 9.10, "tak berkarat ✓", 80, 320, -1.5),
    (10.38, 13.12, "salut plastik ✓", 50, 250, 2.0),
    (12.44, 13.12, "tahan lama ✓", 80, 320, -1.5),
    (15.20, 19.90, "cangkuk 2 hujung ✓", 50, 250, 2.0),
    (20.44, 24.46, "tak payah ikat ✓", 50, 260, 2.0),
    (21.68, 24.46, "tak payah simpul ✓", 80, 340, -1.5),
    (23.74, 24.46, "karabiner ✓", 110, 420, 1.5),
    (25.40, 30.16, "pelbagai saiz ✓", 50, 250, 2.0),
    (27.52, 30.16, "30 meter ✓", 80, 320, -1.5),
]
CIRCLES = []
BIG_WORDS = []  # "cangkuk." tutup mata (muka di tengah) – dibuang
COVERS = [  # at = masa video ASAL
    dict(at=37.0, name="Dawai Ampaian", points=["Heavy duty", "Tak berkarat", "Salut plastik"]),
    dict(at=13.0, name="Dawai Ampaian", points=["Cangkuk 2 hujung", "Tak payah ikat", "30 meter"]),
]
PHOTOS = []
CTA = dict(title="ampaian", title_at=30.26, title_y=880, card_at=30.40, card_y=1180,
           card_label="Dawai", name="Dawai Ampaian", tags="heavy duty · cangkuk · 30 meter",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
