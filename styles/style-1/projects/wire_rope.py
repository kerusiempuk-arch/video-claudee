# Wire rope stainless steel (Drive 1vC6qY339j8oC-wH0N0cDxZx5zad4Sj7u)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.18, 4.46),    # "okay"
    (12.96, 14.90),  # "okay" + jeda
    (16.52, 16.76),  # "dia," gagap
    (21.10, 21.50),  # "dia," gagap
]
SRC_END = 35.3
TAIL = 1.2
PUNCH_Y = 0.25
END = 28.86
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.00, W_(("Stainless", 0.00, False), ("steel", 0.84, False))),
    (1.90, W_(("wire", 1.00, False), ("rope", 1.30, True))),
    (2.96, W_(("pergi", 1.96, False), ("camping", 2.46, True))),
    (4.00, W_(("sangat", 3.40, False), ("sesuai", 3.42, True))),
    (5.18, W_(("Nak", 4.02, False), ("ikat", 4.32, True))),
    (5.90, W_(("khemah", 5.18, True), ("ke", 5.64, False))),
    (6.80, W_(("canvas", 5.90, True), ("ke", 6.36, False))),
    (7.88, W_(("tali", 6.96, False), ("rentang", 7.36, True))),
    (9.50, W_(("dia", 7.88, False), ("sangat", 8.50, False), ("sesuai", 8.74, True))),
    (10.45, W_(("Dia", 9.58, False), ("sangat", 9.72, False), ("kuat", 10.06, True))),
    (11.94, W_(("Nak", 10.52, False), ("bawa", 10.66, False), ("senang", 11.20, True))),
    (13.18, W_(("Bahagian", 12.34, False), ("luar", 12.86, False))),
    (14.06, W_(("ada", 13.36, False), ("salutan", 13.58, True))),
    (16.00, W_(("plastik", 14.06, True), ("cerah", 15.36, False))),
    (16.98, W_(("Kedua-dua", 16.14, False), ("hujung", 16.58, True))),
    (17.80, W_(("ada", 17.14, False), ("cakuk", 17.34, True))),
    (18.60, W_(("macam", 17.90, False), ("ni", 18.14, False))),
    (19.40, W_(("Karabiner", 18.78, True))),
    (20.95, W_(("tak", 19.80, False), ("payah", 20.00, False), ("simpul", 20.40, True))),
    (22.56, W_(("Kita", 21.00, False), ("cakuk", 21.34, True), ("saja", 22.24, False))),
    (24.20, W_(("mana-mana", 22.82, False), ("tempat", 23.20, True))),
    (25.36, W_(("Senang", 24.48, False), ("nak", 24.64, False), ("guna", 24.86, True))),
    (26.78, W_(("Berminat?", 25.46, False), ("wire rope", 26.18, True))),
    (28.86, W_(("dapatkan", 27.66, False), ("beg", 28.04, True), ("kuning", 28.20, True))),
]
HOOK = dict(end=8.6, y=100, kicker="wire rope untuk", title="camping",
            options=[("Ikat khemah", "01"), ("Canvas", "02"), ("Tali rentang", "03")], select_at=[4.32, 5.90, 7.36])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (9.58, 11.94, "kelebihan", "1 / 3", "sangat kuat, senang bawa"),
    (12.00, 16.00, "kelebihan", "2 / 3", "salutan plastik cerah"),
    (16.14, 25.36, "kelebihan", "3 / 3", "karabiner kedua-dua hujung"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (10.06, 11.9, "sangat kuat ✓", 50, 250, 2.0),
    (11.20, 11.9, "senang bawa ✓", 80, 320, -1.5),
    (13.58, 15.9, "salutan plastik", 50, 250, 2.0),
    (18.78, 24.2, "karabiner", 50, 250, 2.0),
    (20.40, 24.2, "tak payah simpul ✓", 80, 320, -1.5),
    (21.34, 24.2, "cakuk mana-mana", 110, 390, 1.5),
]
CIRCLES = []
BIG_WORDS = [(24.48, 25.40, "senang", True)]
COVERS = [  # at = masa video ASAL
    dict(at=6.0, name="Wire Rope Stainless Steel", points=["sangat kuat", "salutan plastik", "karabiner"]),
    dict(at=17.0, name="Wire Rope Stainless Steel", points=["sangat kuat", "salutan plastik", "karabiner"]),
]
CTA = dict(title="senang", title_at=25.46, title_y=230, card_at=25.6, card_y=1180,
           card_label="Wire Rope", name="Wire Rope Stainless Steel", tags="sangat kuat · karabiner · senang bawa",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
