# Mop Berputar Joybos (Drive 1WdLVujE8dBdBB1usCThyWKTi1jLspx6V) — dapur, berdiri, produk di lantai (produk sama: style-4/mop_putar.py)
REMOVE = [
    (0.00, 0.47),     # "nah"
    (2.92, 3.37),     # "nah" sebelum "ini adalah"
    (4.47, 5.08),     # jeda bising
    (7.35, 8.24),     # "haa"
    (10.52, 11.35),   # "okey"
    (11.35, 11.63),   # "nah" sebelum "nak guna"
    (14.88, 15.23),   # "nah" sebelum "boleh nak lipat"
    (17.62, 17.96),   # "nah" sebelum "nak mop lantai"
    (20.50, 21.44),   # "okey" + "nah"
    (25.33, 29.36),   # "okey, nah, kita masuk dalam baldi" (ulangan)
    (30.50, 31.00),   # "okey"
    (32.50, 33.46),   # jeda
    (34.18, 35.22),   # jeda
    (36.52, 37.08),   # "okey"
]
SRC_END = 42.32
TAIL = 0.50
PUNCH_Y = 0.05        # kepala rapat tepi atas frame

END = 27.06
CAPTION_Y = 680
CAPTION_Y_RANGES = [(0.0, 3.68, 300), (19.0, 21.1, 1500), (21.1, 22.5, 1640)]   # baldi di tengah frame -> kapsyen atas / bawah baldi
CARD_Y = 1480
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju kelabu-biru

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.24, W_(("Tengok,", 0.03, False), ("tekan", 0.46, True), ("saja", 0.80, True))),
    (2.42, W_(("dia", 1.52, False), ("berpusing", 1.68, True))),
    (3.62, W_(("Ini", 2.46, False), ("adalah", 3.10, False))),
    (4.64, W_(("mop", 3.70, True), ("daripada", 3.98, False))),
    (5.50, W_(("Joybos", 4.74, True),)),
    (6.80, W_(("Nak cuci", 5.60, False), ("lagi", 6.14, False), ("senang", 6.38, True))),
    (7.82, W_(("kita", 6.86, False), ("tekan", 7.04, True), ("saja", 7.48, True))),
    (8.80, W_(("Nak", 7.88, False), ("guna", 8.02, True))),
    (9.52, W_(("kita", 8.84, False), ("lock", 8.98, True), ("dulu", 9.16, False))),
    (10.46, W_(("boleh", 9.84, False), ("guna", 10.04, True))),
    (12.02, W_(("Boleh nak", 10.64, False), ("lipat", 11.06, True), ("macam ni", 11.46, False))),
    (12.72, W_(("nak", 12.06, False), ("lurus", 12.30, True))),
    (13.86, W_(("Nak", 12.76, False), ("mop", 13.00, True), ("lantai", 13.24, True))),
    (14.72, W_(("lagi", 13.94, False), ("senang", 14.22, True))),
    (16.12, W_(("Bila", 14.78, False), ("dah", 14.98, False), ("kotor", 15.16, True))),
    (16.84, W_(("kita", 16.16, False), ("masuk", 16.30, False), ("kat", 16.70, False))),
    (17.86, W_(("dalam", 16.86, False), ("baldi", 17.16, True), ("dia ni", 17.56, False))),
    (18.98, W_(("terus", 17.90, False), ("tekan", 18.14, True), ("saja", 18.58, True))),
    (20.44, W_(("cucian", 19.04, False), ("automatik", 19.84, True))),
    (21.14, W_(("Baldi", 20.50, True), ("pun", 21.02, False))),
    (22.44, W_(("dia ada", 21.18, False), ("tangkai", 21.62, True), ("dia", 22.12, False))),
    (23.36, W_(("Berminat", 22.54, False), ("dengan", 23.04, False))),
    (24.44, W_(("mop", 23.42, True), ("berputar", 23.68, True))),
    (25.68, W_(("daripada", 24.48, False), ("Joybos", 24.96, True), ("ni", 25.48, False))),
    (27.06, W_(("dapatkan", 25.70, False), ("di beg", 26.02, True), ("kuning", 26.30, True))),
]
HOOK = dict(end=2.42, y=1230, kicker="tekan saja, dia", title="berpusing",
            options=[("Tekan saja", "01"), ("Dia berpusing", "02")], select_at=[0.46, 1.66])
SECTIONS = [
    (5.56, 10.60, "kelebihan", "1 / 4", "senang cuci & guna"),
    (10.64, 14.72, "kelebihan", "2 / 4", "boleh lipat & lurus"),
    (14.76, 20.44, "kelebihan", "3 / 4", "cucian automatik"),
    (20.48, 22.50, "kelebihan", "4 / 4", "baldi ada tangkai"),
]
STICKERS = [
    (7.04, 7.82, "tekan saja ✓", 50, 260, 2.0),
    (8.98, 10.55, "lock dulu ✓", 50, 260, 2.0),
    (9.84, 10.55, "boleh guna ✓", 80, 340, -1.5),
    (11.06, 14.68, "boleh lipat ✓", 50, 260, 2.0),
    (12.30, 14.68, "boleh lurus ✓", 80, 340, -1.5),
    (13.94, 14.68, "lagi senang ✓", 50, 420, 1.5),
    (17.16, 18.98, "masuk baldi ✓", 730, 260, 2.0),
    (18.14, 18.98, "tekan saja ✓", 750, 340, -1.5),
    (19.60, 20.44, "automatik ✓", 50, 260, 2.0),
    (21.62, 22.46, "ada tangkai ✓", 50, 260, 2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
SFX_WHOOSH = "drop"
COVERS = [
    dict(at=39.5, text_up=0, name="Mop Berputar", points=["Tekan saja", "Boleh lipat", "Baldi ada tangkai"]),
    dict(at=1.5, text_up=-540, name="Mop Berputar", points=["Tekan saja", "Cucian automatik"]),
]
CTA = dict(title="senang", title_at=22.60, title_y=840, title_color=(255, 255, 255), card_at=24.48, card_y=1520,
           card_label="Mop Berputar", name="Mop Berputar Joybos", tags="tekan saja · boleh lipat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
