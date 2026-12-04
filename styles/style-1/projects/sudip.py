# Set sudip 5 pieces stainless steel (Drive 1tkzM7q_Xr1sxzVlO-U0gD5AJcKX-bKQG)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 4.50),    # cubaan pertama "mana nak dapat dengan lima ... ini?" (ulang)
    (27.45, 35.40),
    (11.68, 12.10),  # "okay"
    (18.90, 19.14),  # bunyi pendek sebelum "tak licin"
    (20.24, 21.14),  # "okay" + bunyi
    (21.38, 21.74),  # bunyi pendek sebelum "sudip untuk nasi"  # CTA diulang 3x ("berminat dengan sudip") + "aduh" — simpan cubaan terakhir
]
SRC_END = 38.4
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 20.33
CAPTION_Y = 900       # muka rendah dalam frame (berdiri jauh) — 680 kena mulut
CARD_Y = 1420
ZOOM = 0.04
SFX_WHOOSH = "drop"   # produk dapur
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.94, W_(("Mana", 0.00, False), ("nak", 0.36, False), ("dapat", 0.50, False))),
    (1.82, W_(("dengan", 0.94, False), ("5 pieces", 1.22, True))),
    (2.84, W_(("ni", 1.82, False), ("dalam", 2.22, False), ("satu", 2.54, False))),
    (3.68, W_(("harga", 2.84, True))),
    (4.56, W_(("Harga", 3.68, False), ("pun", 3.98, False), ("memang", 4.20, False))),
    (5.52, W_(("tak", 4.56, False), ("masuk", 4.68, False), ("akal", 4.90, True))),
    (6.46, W_(("Sangat", 5.52, False), ("murah", 5.78, True))),
    (7.22, W_(("Sudip", 6.46, False), ("ni", 6.90, False))),
    (8.48, W_(("sangat", 7.22, False), ("berkualiti", 7.52, True))),
    (9.54, W_(("tak", 8.48, False), ("berkarat", 8.60, True))),
    (10.30, W_(("stainless", 9.54, True), ("steel", 9.74, True))),
    (11.16, W_(("Pemegang", 10.30, False), ("dia", 10.66, False), ("pun", 10.88, False))),
    (12.26, W_(("sangat", 11.16, False), ("selesa", 11.54, True))),
    (13.16, W_(("tak", 12.26, False), ("licin", 12.38, True))),
    (14.02, W_(("Sudip", 13.16, False), ("untuk", 13.28, False), ("nasi", 13.52, True))),
    (15.10, W_(("sudip", 14.02, False), ("untuk", 14.36, False), ("kuah", 14.74, True))),
    (16.02, W_(("untuk", 15.10, False), ("goreng", 15.32, True))),
    (16.88, W_(("untuk", 16.02, False), ("sayur", 16.18, True))),
    (17.44, W_(("Semua", 16.88, False), ("ada", 17.02, True))),
    (18.48, W_(("Berminat", 17.44, False), ("dengan", 17.84, False), ("set", 18.28, False))),
    (19.24, W_(("sudip", 18.48, True), ("ni", 18.94, False))),
    (20.33, W_(("dapatkan", 19.24, False), ("di beg", 19.54, True), ("kuning", 19.74, True))),
]
HOOK = dict(end=5.52, y=100, kicker="set sudip paling", title="murah",
            options=[("5 pieces", "01"), ("Satu harga", "02")], select_at=[1.22, 2.84])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.46, 10.30, "kelebihan", "1 / 3", "sangat berkualiti"),
    (10.30, 13.16, "kelebihan", "2 / 3", "pemegang selesa"),
    (13.16, 17.44, "kelebihan", "3 / 3", "semua ada"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.48, 10.20, "tak berkarat ✓", 50, 260, 2.0),
    (9.54, 10.20, "stainless steel ✓", 80, 340, -1.5),
    (12.26, 13.06, "tak licin ✓", 50, 250, 2.0),
    (13.52, 17.34, "untuk nasi ✓", 50, 260, 2.0),
    (14.74, 17.34, "untuk kuah ✓", 80, 340, -1.5),
    (15.32, 17.34, "goreng & sayur ✓", 110, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = [(5.78, 6.40, "murah", True)]
COVERS = [  # at = masa video ASAL
    dict(at=36.6, name="Set Sudip 5 Pieces", points=["Stainless steel", "Tak licin", "Sangat murah"]),
    dict(at=5.0, name="Set Sudip 5 Pieces", points=["Tak berkarat", "Pemegang selesa", "Semua ada"]),
]
CTA = dict(title="murah", title_at=17.44, title_y=230, card_at=17.70, card_y=1460,
           card_label="Set Sudip", name="Set Sudip 5 Pieces", tags="stainless steel · tak licin · 5 pieces",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
