# Ninjago Block Series – rumah (Drive 17qdldj9TLLC0J0X8n10XpaQBQUms2sFp)
REMOVE = [
    (0.00, 0.55),    # "Ha"
    (7.52, 7.74),    # "Ha"
    (8.74, 9.10),    # "Ha"
    (15.20, 15.68),  # "Ha"
    (18.62, 19.48),  # "okey. Ha"
    (22.30, 22.84),  # "ha"
    (28.96, 34.60),  # "Bangunlah. Dekat. Okey tengok."
    (38.36, 41.08),  # CTA tak habis (cubaan pertama)
]
SRC_END = 46.2
TAIL = 1.2
PUNCH_Y = 0.25
END = 31.75
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

CAPTIONS = [
    (0.58, [("Hari", 0.00, False), ("ini", 0.30, False)]),
    (1.10, [("anak", 0.58, False), ("aku", 0.84, False)]),
    (2.04, [("buat", 1.10, False), ("ini", 1.28, False), ("pula", 1.60, False)]),
    (2.58, [("rumah", 2.04, True)]),
    (4.22, [("ke", 2.58, False), ("apa", 2.90, False), ("entah", 3.12, False)]),
    (4.74, [("menggunakan", 4.22, False)]),
    (5.46, [("Ninjago", 4.74, True)]),
    (6.82, [("Block", 5.46, False), ("Series", 5.82, False), ("ni", 6.24, False)]),
    (7.26, [("Macam-macam", 6.82, False)]),
    (7.80, [("boleh", 7.26, False), ("buat", 7.48, True)]),
    (8.22, [("Sebelum", 7.80, False), ("ni", 7.96, False)]),
    (8.92, [("anak", 8.22, False), ("aku", 8.54, False), ("dah", 8.78, False)]),
    (9.96, [("buat", 8.92, False), ("roket", 9.16, True)]),
    (11.04, [("buat", 9.96, False), ("kapal", 10.06, False), ("terbang", 10.36, True)]),
    (11.94, [("buat", 11.04, False), ("kapal", 11.22, True)]),
    (12.60, [("buat", 11.94, False), ("robot", 12.16, True)]),
    (13.56, [("ini", 12.60, False), ("rumah", 12.92, True)]),
    (14.46, [("Rumah", 13.56, False), ("dua", 13.82, False), ("tingkat", 14.02, False)]),
    (15.36, [("ke", 14.46, False), ("tiga", 14.58, True), ("tingkat", 14.84, False)]),
    (16.38, [("Dengan", 15.36, False), ("menggunakan", 15.58, False)]),
    (17.20, [("Ninjago", 16.38, True)]),
    (18.06, [("Block", 17.20, False), ("Series", 17.48, False), ("ni", 17.86, False)]),
    (18.84, [("dapat", 18.06, False), ("menambah", 18.24, False)]),
    (19.40, [("kemahiran", 18.84, True)]),
    (20.14, [("anak-anak", 19.40, False), ("dalam", 19.86, False)]),
    (21.18, [("berfikir", 20.14, True)]),
    (21.76, [("Anak-anak", 21.18, False), ("akan", 21.58, False)]),
    (22.18, [("jadi", 21.76, False), ("lebih", 21.92, False)]),
    (22.70, [("kreatif", 22.18, True)]),
    (23.48, [("lebih", 22.70, False), ("fokus", 22.92, True)]),
    (24.24, [("Benda", 23.48, False), ("ni", 23.74, False), ("dapat", 23.92, False)]),
    (25.04, [("memupuk", 24.24, False), ("minat", 24.78, True)]),
    (25.78, [("anak-anak", 25.04, False), ("untuk", 25.54, False)]),
    (26.88, [("lebih", 25.78, False), ("berfikir", 26.06, True), ("lagi", 26.62, False)]),
    (27.84, [("Berminat", 26.88, False), ("dengan", 27.50, False)]),
    (28.86, [("mainan", 27.84, False), ("Ninjago", 28.32, True)]),
    (29.94, [("Block", 28.86, False), ("Series", 29.16, False), ("ini", 29.54, False)]),
    (30.44, [("Dapatkan", 29.94, False), ("di", 30.32, False)]),
    (31.75, [("beg", 30.44, True), ("kuning", 30.62, True)]),
]
HOOK = dict(end=7.8, y=100, kicker="mainan blok paling", title="kreatif",
            options=[("Bina rumah", "01"), ("Ninjago Block Series", "02"), ("Macam-macam binaan", "03")],
            select_at=[2.04, 4.74, 6.82])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (7.8, 15.36, "kelebihan", "1 / 3", "macam-macam binaan"),
    (15.36, 23.48, "kelebihan", "2 / 3", "kemahiran berfikir"),
    (23.48, 26.88, "kelebihan", "3 / 3", "memupuk minat"),
]
STICKERS = [
    (9.16, 12.55, "roket", 50, 250, 2.0),
    (10.36, 12.55, "kapal terbang", 80, 320, -1.5),
    (11.22, 12.55, "kapal", 110, 390, 1.5),
    (12.16, 12.55, "robot", 140, 460, -2.0),
    (18.84, 23.40, "kemahiran berfikir", 50, 260, 2.0),
    (22.18, 23.40, "lebih kreatif ✓", 80, 340, -1.5),
    (22.92, 23.40, "lebih fokus ✓", 110, 420, 1.5),
    (24.78, 26.80, "minat berfikir ✓", 50, 250, -2.0),
]
CIRCLES = []
COVERS = [
    dict(at=8.0, name="Ninjago Block Series", points=["lebih kreatif", "lebih fokus", "kemahiran berfikir"]),
    dict(at=33.5, name="Ninjago Block Series", points=["rumah 2–3 tingkat", "macam-macam binaan"]),
]
BIG_WORDS = [(12.60, 15.30, "rumah", True)]
YELLOW = (255, 200, 40, 255)
CTA = dict(title="kreatif", title_at=26.88, title_y=230, card_at=27.84, card_y=1320,
           card_label="Ninjago Block Series", name="Ninjago Block Series",
           tags="kreatif · fokus · berfikir",
           button="Tekan beg kuning ↓", button_color=YELLOW, button_text_color=(22, 22, 26, 255))
