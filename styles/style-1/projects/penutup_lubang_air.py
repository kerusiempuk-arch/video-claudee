# Penutup Lubang Air (Drive 1KjqCN3uWtA0nvQsnPYaG5pv1n2eSgE7l)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (9.40, 10.22),   # "okay"
    (17.82, 18.13),  # "nah"
]
SRC_END = 25.75
TAIL = 0.0
PUNCH_Y = 0.25
END = 21.98
CAPTION_Y = 900       # mencangkung, produk di riba -> paras dada
CARD_Y = 1420
ZOOM = 0.04
SFX_WHOOSH = "drop"   # produk air

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.34, W_(("Penutup", 0.00, False), ("lubang air", 0.72, True))),
    (2.44, W_(("ada", 1.34, False), ("filter", 1.72, True))),
    (3.44, W_(("Bawah", 2.48, False), ("ni", 2.84, False), ("dia ada", 3.12, False))),
    (4.10, W_(("valve", 3.44, True))),
    (4.90, W_(("dia", 3.66, False), ("one way", 4.18, True))),
    (6.20, W_(("Binatang", 4.94, False), ("berbisa", 5.28, True))),
    (7.62, W_(("air", 6.28, False), ("melimpah", 6.38, True), ("daripada luar", 6.84, False))),
    (8.56, W_(("dia", 7.68, False), ("tak akan", 7.80, False), ("masuk", 8.06, True))),
    (9.50, W_(("Nak", 8.66, False), ("pasang", 8.72, True))),
    (10.40, W_(("senang", 9.56, True), ("saja", 9.74, False))),
    (11.12, W_(("Ini", 10.48, False), ("lubang", 10.74, False), ("ni", 11.02, False))),
    (12.40, W_(("aku", 11.12, False), ("belum", 11.34, False), ("pasang", 11.54, True), ("lagi", 11.98, False))),
    (13.30, W_(("Ini", 12.46, False), ("lubang air", 12.54, True))),
    (15.00, W_(("aku", 13.64, False), ("nak pasang", 13.84, False), ("benda ni", 14.36, True))),
    (15.58, W_(("macam", 15.06, False), ("tu", 15.24, False))),
    (16.98, W_(("Jadinya", 15.62, False), ("nampak", 15.88, False), ("lebih kemas", 16.26, True))),
    (17.90, W_(("Rumah", 17.08, False), ("kita", 17.36, False))),
    (19.00, W_(("lebih", 17.96, False), ("selamat", 18.06, True))),
    (20.00, W_(("Berminat", 19.08, False), ("dengan", 19.44, False))),
    (21.08, W_(("penutup", 19.80, False), ("lubang air", 20.24, True), ("ni", 20.72, False))),
    (21.98, W_(("dapatkan", 21.12, False), ("di beg", 21.40, True), ("kuning", 21.62, True))),
]
HOOK = dict(end=4.90, y=100, kicker="penutup lubang air", title="filter",
            options=[("Ada filter", "01"), ("Valve one way", "02")], select_at=[1.72, 3.44])
SECTIONS = [
    (4.94, 8.56, "kelebihan", "1 / 3", "binatang & air tak masuk"),
    (8.56, 15.56, "kelebihan", "2 / 3", "senang pasang"),
    (15.56, 19.00, "kelebihan", "3 / 3", "kemas & selamat"),
]
STICKERS = [
    (4.94, 8.50, "binatang berbisa ✗", 50, 260, 2.0),
    (6.38, 8.50, "air melimpah ✗", 80, 340, -1.5),
    (8.06, 8.50, "tak masuk ✓", 110, 420, 1.5),
    (10.40, 15.40, "senang pasang ✓", 80, 320, -1.5),
    (16.26, 18.95, "nampak kemas ✓", 50, 250, 2.0),
    (18.06, 18.95, "lebih selamat ✓", 80, 320, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = [(9.56, 10.38, "senang", True)]
COVERS = [
    dict(at=24.8, name="Penutup Lubang Air", points=["ada filter", "one way", "senang pasang"]),
    dict(at=4.0, name="Penutup Lubang Air", points=["valve one way", "binatang tak masuk", "air tak masuk"]),
]
CTA = dict(title="selamat", title_at=19.08, title_y=230, card_at=19.44, card_y=1460,
           card_label="Penutup Lubang Air", name="Penutup Lubang Air", tags="ada filter · one way · senang pasang",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
