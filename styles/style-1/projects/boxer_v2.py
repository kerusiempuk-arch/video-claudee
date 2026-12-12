# Boxer lelaki v2 (Drive 1fFn8N4feMsAnZb-gYrQQyMFPIHn0RLGZ) — orang duduk, produk di riba
REMOVE = [
    (1.30, 1.88),    # "okey"
    (2.95, 6.48),    # "okey" + "ada pelbagai… ada pelbagai" (ulangan tak habis)
    (9.95, 13.46),   # "ha tengok, dekatlah kalau lagi tengok, ha"
]
SRC_END = 24.48
TAIL = 0.0
PUNCH_Y = 0.25

END = 13.98
CAPTION_Y = 900       # duduk, produk di riba/dada
CARD_Y = 1420
ZOOM = 0.04

CAPTIONS = [
    (1.18, [("Seluar", 0.00, False), ("boxer", 0.72, True)]),
    (2.26, [("untuk", 1.18, False), ("lelaki", 1.64, False)]),
    (3.70, [("Ada", 2.28, False), ("pelbagai", 2.56, False), ("saiz", 3.02, True)]),
    (4.64, [("Getah", 3.78, True), ("dia", 4.04, False), ("sangat", 4.30, False)]),
    (5.10, [("lembut", 4.66, True)]),
    (6.06, [("Tengok", 5.12, False), ("getah", 5.24, False), ("dia", 5.68, False)]),
    (7.10, [("Sangat", 6.08, False), ("selesa", 6.36, True)]),
    (8.06, [("Kain", 7.14, True), ("dia", 7.42, False), ("pun", 7.72, False)]),
    (8.78, [("lembut", 8.08, True)]),
    (10.06, [("Pakai", 8.80, False), ("sejuk", 9.14, True), ("saja", 9.52, False)]),
    (10.80, [("Tak", 10.08, False), ("berpeluh", 10.22, True)]),
    (12.54, [("Berminat", 10.82, False), ("dengan", 11.30, False), ("boxer", 11.80, False)]),
    (13.20, [("lelaki", 12.56, False), ("ni", 13.04, False)]),
    (13.98, [("klik", 13.22, False), ("beg", 13.56, True), ("kuning", 13.68, True)]),
]
HOOK = dict(end=3.72, y=100, kicker="seluar dalam lelaki paling", title="selesa",
            options=[("Boxer lelaki", "01"), ("Pelbagai saiz", "02")], select_at=[0.72, 2.56])
SECTIONS = [
    (3.72, 7.0, "kelebihan", "1 / 2", "getah lembut"),
    (7.0, 10.82, "kelebihan", "2 / 2", "kain sejuk"),
]
STICKERS = [
    (4.66, 6.98, "getah lembut ✓", 50, 250, 2.0),
    (6.36, 6.98, "sangat selesa ✓", 80, 320, -1.5),
    (8.08, 10.80, "kain lembut ✓", 50, 260, 2.0),
    (9.14, 10.80, "sejuk ✓", 80, 340, -1.5),
    (10.22, 10.80, "tak berpeluh ✓", 110, 420, 1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=23.8, name="Boxer Lelaki", points=["Getah lembut", "Kain sejuk", "Pelbagai saiz"]),
    dict(at=19.0, name="Boxer Lelaki", points=["Getah lembut", "Tak berpeluh", "Pelbagai saiz"]),
]
YELLOW = (255, 200, 40, 255)
CTA = dict(title="selesa", title_at=10.82, title_y=230, card_at=11.1, card_y=1460,
           card_label="Boxer Lelaki", name="Boxer Lelaki",
           tags="getah lembut · kain sejuk · pelbagai saiz",
           button="Tekan beg kuning ↓", button_color=YELLOW, button_text_color=(22, 22, 26, 255))
