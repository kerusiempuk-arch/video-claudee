# Seluar trek kain payung (Drive 1VfIoZmQh--fbZOzNvjFSSn41GErqH55M)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.10),    # "Aa" / bunyi sebelum "Seluar trek"
    (3.95, 4.88),    # "okay. Aa"
    (7.60, 9.50),    # "Aa, zik." (cubaan pertama)
    (20.72, 21.10),  # "aa" sebelum "dibantu"
    (25.25, 26.00),  # "okay."
]
SRC_END = 32.45
TAIL = 0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.01
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.96, W_(("Seluar", 0.00, False), ("trek", 0.74, True))),
    (1.86, W_(("kain", 0.96, False), ("payung", 1.32, True))),
    (3.20, W_(("sangat", 1.86, False), ("selesa", 2.20, True), ("pakai", 2.60, False))),
    (4.28, W_(("Dia", 3.20, False), ("sangat", 3.32, False), ("kuat", 3.66, True))),
    (5.38, W_(("Zip", 4.28, True), ("dia", 4.38, False))),
    (6.28, W_(("Poket", 5.38, True), ("dia", 5.58, False))),
    (7.10, W_(("kanan", 6.28, True), ("dan", 6.46, False), ("kiri", 6.58, True))),
    (8.12, W_(("dia ada", 7.10, False), ("zip", 7.48, True))),
    (8.76, W_(("Jadinya", 8.12, False), ("letak", 8.38, False))),
    (9.80, W_(("duit", 8.76, False), ("syiling", 9.00, True), ("ke", 9.36, False))),
    (10.80, W_(("telefon", 9.80, True), ("ke apa", 10.16, False), ("semua", 10.46, False))),
    (11.66, W_(("lebih", 10.80, False), ("selamat", 11.14, True))),
    (12.56, W_(("tak", 11.66, False), ("jatuh", 11.84, True))),
    (13.12, W_(("Getah", 12.56, True), ("dia", 12.72, False), ("pun", 12.94, False))),
    (14.06, W_(("sangat", 13.12, False), ("selesa", 13.42, True))),
    (15.08, W_(("Dibantu", 14.06, False), ("dengan", 14.40, False), ("tali", 14.66, True))),
    (16.42, W_(("dia", 15.08, False), ("jadinya", 15.50, False), ("pemakaian", 15.68, False))),
    (17.96, W_(("lebih", 16.42, False), ("kemas", 16.94, True))),
    (19.02, W_(("Harga", 17.96, True), ("dengan", 18.28, False), ("design", 18.60, False))),
    (19.90, W_(("macam ni", 19.02, False), ("sangat", 19.52, False))),
    (20.64, W_(("berbaloi", 19.90, True),)),
    (21.32, W_(("Berminat", 20.64, False), ("dengan", 20.94, False))),
    (22.22, W_(("seluar", 21.32, False), ("trek", 21.68, True), ("ni", 21.86, False))),
    (23.01, W_(("dapatkan", 22.22, False), ("di beg", 22.48, True), ("kuning", 22.68, True))),
]
HOOK = dict(end=4.20, y=100, kicker="seluar trek, kain", title="payung",
            options=[("Kain payung", "01"), ("Selesa pakai", "02"), ("Sangat kuat", "03")], select_at=[0.96, 2.20, 3.66])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (4.20, 12.50, "kelebihan", "1 / 3", "poket zip"),
    (12.50, 15.45, "kelebihan", "2 / 3", "getah selesa"),
    (15.45, 20.55, "kelebihan", "3 / 3", "pemakaian kemas"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.28, 11.08, "ada zip", 50, 260, 2.0),
    (6.28, 11.08, "kanan & kiri", 80, 340, -1.5),
    (11.84, 12.40, "tak jatuh ✓", 50, 260, 2.0),
    (13.42, 15.35, "getah selesa ✓", 50, 260, 2.0),
    (14.66, 15.35, "ada tali ✓", 80, 340, -1.5),
    (16.94, 19.80, "lebih kemas ✓", 50, 260, 2.0),
]
CIRCLES = []
BIG_WORDS = [(11.14, 11.62, "selamat", True), (19.90, 20.55, "berbaloi", True)]
COVERS = [  # at = masa video ASAL
    dict(at=17.6, name="Seluar Trek", points=["Kain payung", "Poket zip", "Getah selesa"]),
    dict(at=30.5, name="Seluar Trek", points=["Poket zip kanan & kiri", "Ada tali ikat", "Sangat kuat"]),
]
CTA = dict(title="berbaloi", title_at=20.64, title_y=230, card_at=20.94, card_y=1180,
           card_label="Seluar Trek", name="Seluar Trek Kain Payung", tags="kain payung · poket zip · getah selesa",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
