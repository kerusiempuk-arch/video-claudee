# Ninjago Block Series – kapal (Drive 1Ww3T3rORDmy39vH8FPPtr377cV_72fw9) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.68),    # senyap awal
    (6.20, 6.68),    # "oke"
    (16.45, 17.15),  # "tengok"
    (32.75, 33.32),  # "oke"
]
SRC_END = 34.88        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.4        # muka hanya di awal & hujung; tengah video tangan + produk

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 29.04
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju biru-corak: aksen biru tenggelam → kuning

CAPTIONS = [
    (0.82, [("Ninjago", 0.00, True)]),
    (2.34, [("Block", 0.82, False), ("Series", 1.14, False)]),
    (3.32, [("Ini", 2.34, False), ("anak", 2.66, False), ("aku", 2.98, False), ]),
    (4.32, [("buat", 3.18, False), ("kapal", 3.32, True), ("pula", 3.94, False)]),
    (5.40, [("sangat", 4.32, False), ("menarik", 4.80, True)]),
    (6.24, [("Menggunakan", 5.40, False), ("block", 5.96, False)]),
    (7.10, [("Ninjago", 6.24, True)]),
    (8.20, [("Block", 6.88, False), ("Series", 7.10, False), ("ini", 7.54, False)]),
    (8.74, [("macam-macam", 8.20, False)]),
    (9.22, [("anak", 8.50, False), ("aku", 8.74, False), ("buat", 8.98, True)]),
    (9.98, [("Sebelum", 9.22, False), ("ini", 9.58, False), ("dibuat", 9.72, False)]),
    (11.04, [("kapal", 9.98, True), ("lah", 10.68, False)]),
    (12.00, [("buat", 10.96, False), ("roket", 11.04, True), ("lah", 11.56, False)]),
    (12.96, [("buat", 11.90, False), ("rumah", 12.00, True), ("lah", 12.46, False)]),
    (14.82, [("buat", 12.96, False), ("kapal", 13.00, False), ("terbang", 13.20, True)]),
    (15.68, [("Dengan", 14.82, False), ("bagi", 15.12, False)]),
    (16.20, [("mainan", 15.68, False)]),
    (16.80, [("Ninjago", 16.20, True)]),
    (18.30, [("Block", 16.80, False), ("Series", 17.06, False), ("ini", 17.46, False)]),
    (18.78, [("anak-anak", 18.30, False)]),
    (19.04, [("akan", 18.58, False), ("lebih", 18.78, False)]),
    (19.68, [("kreatif", 19.04, True)]),
    (20.78, [("lebih", 19.68, False), ("fokus", 19.82, True)]),
    (21.72, [("Nak", 20.78, False), ("elakkan", 20.94, False)]),
    (22.62, [("anak", 21.72, False), ("terjebak", 22.08, False)]),
    (24.02, [("dengan", 22.62, False), ("telefon", 23.10, True)]),
    (24.92, [("TV", 24.02, True)]),
    (25.62, [("Baik", 24.92, False), ("kita", 25.10, False), ("beli", 25.32, False)]),
    (26.58, [("mainan", 25.62, False), ("macam", 26.12, False), ("ini", 26.38, False)]),
    (27.56, [("bagi", 26.58, False), ("ke", 26.86, False), ("anak-anak", 27.02, False)]),
    (28.52, [("Berminat", 27.56, False), ("dapatkan", 28.08, False)]),
    (29.04, [("di", 28.52, False), ("beg", 28.62, True), ("kuning", 28.72, True)]),
]
HOOK = dict(end=8.2, y=100, kicker="mainan blok paling", title="menarik",
            options=[("Bina kapal", "01"), ("Ninjago Block Series", "02")],
            select_at=[3.32, 6.24])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (8.2, 14.6, "kelebihan", "1 / 3", "macam-macam binaan"),
    (14.6, 20.6, "kelebihan", "2 / 3", "kreatif & fokus"),
    (20.6, 24.85, "kelebihan", "3 / 3", "jauh dari gajet"),
]
STICKERS = [
    (9.98, 14.5, "kapal", 50, 250, 2.0),
    (11.04, 14.5, "roket", 80, 320, -1.5),
    (12.00, 14.5, "rumah", 110, 390, 1.5),
    (13.00, 14.5, "kapal terbang", 140, 460, -2.0),
    (19.04, 20.55, "lebih kreatif ✓", 50, 260, 2.0),
    (19.82, 20.55, "lebih fokus ✓", 80, 340, -1.5),
    (23.10, 24.80, "telefon ✗", 720, 260, 2.0),
    (24.02, 24.80, "TV ✗", 760, 340, -1.5),
]
CIRCLES = []
COVERS = [  # at = masa video ASAL
    dict(at=34.0, name="Ninjago Block Series", points=["lebih kreatif", "lebih fokus", "macam-macam binaan"]),
    dict(at=4.3, name="Ninjago Block Series", points=["kapal", "roket", "rumah"]),
]
PHOTOS = []
BIG_WORDS = [(16.20, 18.25, "Ninjago", True)]
YELLOW = (255, 200, 40, 255)
CTA = dict(title="menarik", title_at=24.92, title_y=840, card_at=27.56, card_y=1320,
           card_label="Ninjago Block Series", name="Ninjago Block Series",
           tags="kreatif · fokus · elak gajet",
           button="Tekan beg kuning ↓", button_color=YELLOW, button_text_color=(22, 22, 26, 255))
