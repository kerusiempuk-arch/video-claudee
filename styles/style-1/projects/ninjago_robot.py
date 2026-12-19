# Ninjago Block Series – robot & rumah (Drive 1KHTcz4S4bJIPHAXMI0lzWCHpd4gCflwH)
REMOVE = [
    (4.74, 6.18),    # "ini … ah" (ulang + gagap)
    (9.36, 10.58),   # "okey"
    (20.88, 21.42),  # "okey"
    (26.78, 28.42),  # "Berminat dengan," cubaan pertama
]
SRC_END = 33.34
TAIL = 0.0
PUNCH_Y = 0.4        # tangan + produk hampir seluruh video, muka hanya di hujung

END = 25.72
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}   # dapur, YAVG 90 – auto 0.33 nampak pudar

CAPTIONS = [
    (0.96, [("Ninjago", 0.00, True)]),
    (1.88, [("Block", 0.96, False), ("Series", 1.34, False)]),
    (3.20, [("Ini", 1.90, False), ("robot", 2.62, True)]),
    (4.20, [("anak", 3.20, False), ("aku", 3.50, False), ("buat", 3.68, False)]),
    (5.02, [("Ini", 4.20, False), ("rumah", 4.30, True)]),
    (6.36, [("Sebagai", 5.02, False), ("tambahan", 5.36, False)]),
    (7.02, [("mode-mode", 6.36, False)]),
    (7.92, [("superhero", 7.02, True)]),
    (8.72, [("Sangat", 7.92, False), ("cantik", 8.12, True)]),
    (9.68, [("sangat", 8.72, False), ("menarik", 8.90, True)]),
    (10.84, [("Macam-macam", 9.68, False), ("boleh", 10.08, False), ("buat", 10.28, True)]),
    (11.56, [("Sebelum", 10.84, False), ("ini", 11.12, False)]),
    (11.90, [("anak", 11.56, False), ("aku", 11.60, False), ("dah", 11.74, False)]),
    (12.80, [("buat", 11.90, False), ("kapal", 12.06, True)]),
    (13.80, [("dah", 12.80, False), ("buat", 12.86, False), ("roket", 13.02, True)]),
    (15.10, [("dah", 13.80, False), ("buat", 13.94, False), ("bangunan", 14.14, True)]),
    (15.82, [("Hari", 15.10, False), ("ini", 15.24, False)]),
    (16.14, [("anak", 15.82, False), ("aku", 15.86, False), ("buat", 16.04, False)]),
    (16.78, [("rumah", 16.14, True)]),
    (17.36, [("Macam", 16.78, False), ("ini", 16.86, False), ("pula", 17.04, False)]),
    (17.86, [("Dengan", 17.36, False), ("bagi", 17.56, False)]),
    (18.86, [("mainan", 17.86, False), ("macam", 18.14, False), ("ini", 18.36, False)]),
    (19.52, [("pemikiran", 18.86, False), ("anak", 19.22, False)]),
    (20.02, [("akan", 19.52, False), ("lebih", 19.76, False)]),
    (20.62, [("kreatif", 20.02, True)]),
    (21.30, [("lebih", 20.62, False), ("fokus", 20.80, True)]),
    (22.14, [("untuk", 21.30, False), ("belajar", 21.60, False)]),
    (22.92, [("Berminat", 22.14, False), ("dengan", 22.54, False)]),
    (23.54, [("mainan", 22.92, False)]),
    (24.18, [("Ninjago", 23.54, True)]),
    (25.18, [("Block", 24.18, False), ("Series", 24.46, False), ("ini", 24.82, False)]),
    (25.72, [("dapatkan", 25.18, False), ("di", 25.34, True), ("beg", 25.42, True), ("kuning", 25.54, True)]),
]
HOOK = dict(end=7.92, y=100, kicker="mainan blok paling", title="menarik",
            options=[("Robot", "01"), ("Rumah", "02"), ("Superhero", "03")],
            select_at=[2.62, 4.30, 7.02])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (7.92, 10.84, "kelebihan", "1 / 3", "cantik & menarik"),
    (10.84, 17.36, "kelebihan", "2 / 3", "macam-macam binaan"),
    (17.36, 22.14, "kelebihan", "3 / 3", "kreatif & fokus"),
]
STICKERS = [
    (8.12, 10.80, "sangat cantik ✓", 50, 260, 2.0),
    (8.90, 10.80, "sangat menarik ✓", 80, 340, -1.5),
    (12.06, 16.08, "kapal", 50, 260, 2.0),
    (13.02, 16.08, "roket", 80, 340, -1.5),
    (14.14, 16.08, "bangunan", 110, 420, 1.5),
    (20.02, 22.10, "lebih kreatif ✓", 50, 260, 2.0),
    (20.80, 22.10, "lebih fokus ✓", 80, 340, -1.5),
]
CIRCLES = []
COVERS = [  # at = masa video ASAL
    dict(at=30.7, name="Ninjago Block Series", points=["lebih kreatif", "lebih fokus", "macam-macam binaan"], text_up=150),
    dict(at=12.0, name="Ninjago Block Series", points=["robot", "rumah", "superhero"], text_up=-540),
]
PHOTOS = []
BIG_WORDS = [(16.14, 17.30, "rumah", True)]
YELLOW = (255, 200, 40, 255)
CTA = dict(title="menarik", title_at=22.14, title_y=230, card_at=22.92, card_y=1320,
           card_label="Ninjago Block Series", name="Ninjago Block Series",
           tags="cantik · kreatif · fokus",
           button="Tekan beg kuning ↓", button_color=YELLOW, button_text_color=(22, 22, 26, 255))
