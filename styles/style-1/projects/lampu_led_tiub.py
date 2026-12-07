# Lampu LED tiub panjang tanpa wayar, magnet (Drive 1oFz8rz-m-3ckTY15MPJaBJVxS0YI7IRJ)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.85),   # "Ha,"
    (4.55, 5.30),   # "okay"
    (6.30, 7.15),   # "okay"
    (7.15, 7.62),   # "belakang" pertama (gagap)
    (9.08, 9.54),   # "okay"
    (11.70, 12.95), # "okay" + "ha"
    (14.42, 14.76), # "ha"
    (19.25, 20.10), # "ha"
    (23.88, 24.16), # "ha"
]
SRC_END = 37.0
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 25.78
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.68, W_(("Tengok", 0.00, False), ("tak", 0.44, False))),
    (1.46, W_(("payah", 0.68, False), ("nak", 1.00, False), ("pakai", 1.22, False))),
    (2.30, W_(("wayar", 1.46, True))),
    (3.34, W_(("Buka", 2.40, False), ("dia", 2.66, False), ("hidup", 2.88, True))),
    (4.26, W_(("Ada", 3.36, False), ("tiga", 3.56, False), ("mod", 3.98, True))),
    (4.90, W_(("Belakang", 4.30, False), ("ni", 4.68, False))),
    (5.66, W_(("dia", 4.90, False), ("ada", 5.04, False), ("magnet", 5.24, True))),
    (6.38, W_(("Kita", 5.70, False), ("lekat", 5.84, True), ("kat", 6.18, False))),
    (6.86, W_(("dinding", 6.38, True))),
    (7.86, W_(("dia", 6.86, False), ("terus", 7.02, False), ("melekat", 7.20, True))),
    (8.64, W_(("Ini", 7.90, False), ("dia", 7.98, False), ("plastik", 8.16, True))),
    (9.36, W_(("Lebih", 8.64, False), ("selamat", 8.82, True))),
    (10.46, W_(("Berbanding", 9.36, False), ("kaca", 9.84, True))),
    (11.14, W_(("kalau", 10.46, False), ("jatuh", 10.60, False))),
    (11.82, W_(("pecah", 11.14, True))),
    (13.04, W_(("Ada", 11.82, False), ("pelbagai", 12.02, False), ("saiz", 12.40, True))),
    (13.60, W_(("Ini", 13.04, False), ("hanger", 13.22, True))),
    (14.98, W_(("senang", 13.60, False), ("nak", 14.14, False), ("gantung", 14.38, True))),
    (15.58, W_(("ataupun", 14.98, False), ("nak", 15.38, False))),
    (16.42, W_(("bawa", 15.58, False), ("ke", 15.72, False), ("tangan", 15.94, True))),
    (17.72, W_(("Letak", 16.42, False), ("kat", 16.68, False), ("dalam", 16.80, False), ("tandas", 16.96, True))),
    (19.36, W_(("letak", 17.72, False), ("kat", 17.94, False), ("dalam", 18.58, False), ("bilik", 18.88, True))),
    (20.20, W_(("Lagi", 19.36, False), ("senang", 19.54, True))),
    (21.40, W_(("lagi", 20.20, False), ("memudahkan", 20.32, True))),
    (22.26, W_(("Berminat", 21.40, False), ("dengan", 21.84, False))),
    (23.36, W_(("lampu", 22.26, False), ("LED", 22.90, True))),
    (24.44, W_(("panjang", 23.36, False), ("macam", 23.80, False), ("ni", 24.06, False))),
    (25.78, W_(("Dapatkan", 24.44, False), ("di", 24.76, False), ("beg", 24.86, True), ("kuning", 25.04, True))),
]
HOOK = dict(end=3.34, y=100, kicker="lampu LED tanpa", title="wayar",
            options=[("Tak payah wayar", "01"), ("Buka, terus hidup", "02")], select_at=[1.46, 2.40])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (3.36, 7.86, "kelebihan", "1 / 3", "ada magnet"),
    (7.90, 12.95, "kelebihan", "2 / 3", "plastik, lebih selamat"),
    (13.04, 19.30, "kelebihan", "3 / 3", "ada hanger"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (5.24, 7.80, "magnet belakang", 50, 260, 2.0),
    (6.38, 7.80, "lekat dinding ✓", 80, 340, -1.5),
    (8.16, 12.90, "plastik", 50, 260, 2.0),
    (8.82, 12.90, "lebih selamat ✓", 80, 340, -1.5),
    (12.02, 12.90, "pelbagai saiz ✓", 110, 420, 1.5),
    (14.38, 16.36, "senang gantung", 660, 260, 2.0),
    (15.58, 16.36, "bawa ke tangan ✓", 640, 340, -1.5),
    (16.96, 19.30, "tandas", 700, 260, 2.0),
    (18.88, 19.30, "bilik ✓", 730, 340, -1.5),
]
CIRCLES = []
BIG_WORDS = []  # "senang." tutup muka (muka tinggi) – dibuang
COVERS = [  # at = masa video ASAL
    dict(at=35.5, name="Lampu LED Panjang", points=["tanpa wayar", "ada magnet", "ada hanger"]),
    dict(at=3.6, name="Lampu LED Panjang", points=["buka, terus hidup", "plastik, selamat", "pelbagai saiz"]),
]
CTA = dict(title="mudah", title_at=21.45, title_y=230, card_at=21.60, card_y=1180,
           card_label="Lampu LED", name="Lampu LED Panjang", tags="tanpa wayar · magnet · hanger",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
