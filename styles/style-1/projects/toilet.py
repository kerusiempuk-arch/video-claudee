# Portable Toilet (Drive 1CktjpgHly67D3rWz1TULaM_y5vhOyVT9)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.20, 2.00),    # "okey"
    (7.30, 8.22),    # "okey"
    (14.40, 16.38),  # jeda + "okey"
    (26.24, 26.86),  # "okey"
]
SRC_END = 39.3
TAIL = 1.2
PUNCH_Y = 0.25
END = 32.06
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (0.92, W_(("Portable", 0.00, False), ("toilet", 0.38, True))),
    (2.08, W_(("untuk", 0.92, False), ("orang", 1.12, False), ("keuzuran", 1.26, True))),
    (2.70, W_(("orang", 2.12, False), ("tua", 2.26, True))),
    (3.70, W_(("orang", 2.78, False), ("sakit", 2.96, False), ("lutut", 3.26, True))),
    (4.56, W_(("ibu", 3.76, False), ("mengandung", 3.88, True))),
    (5.50, W_(("ataupun", 4.60, False), ("ibu", 4.94, False), ("baru", 5.24, False))),
    (6.24, W_(("lepas", 5.50, False), ("bersalin", 5.68, True))),
    (7.06, W_(("Mana", 6.26, False), ("rumah", 6.54, False), ("yang", 6.86, False))),
    (8.40, W_(("tak ada", 7.06, False), ("tandas duduk", 7.42, True))),
    (9.14, W_(("elok", 8.64, False), ("sangat", 8.82, True))),
    (10.30, W_(("ada", 9.14, False), ("tandas", 9.52, True), ("ni", 10.02, False))),
    (11.70, W_(("Boleh", 10.42, False), ("bawa", 10.66, False), ("ke mana-mana", 10.98, True))),
    (12.70, W_(("Di", 11.74, False), ("dalam", 11.92, False))),
    (13.70, W_(("ada", 12.78, False), ("baldi", 12.96, True))),
    (14.78, W_(("Kita", 13.76, False), ("nak guna", 14.00, False), ("boleh", 14.44, True))),
    (15.76, W_(("tak nak guna", 14.82, False), ("boleh", 15.40, True))),
    (16.88, W_(("Kalau", 15.78, False), ("nak guna", 16.02, False))),
    (18.06, W_(("pastikan", 16.92, False), ("sarung", 17.30, False), ("plastik", 17.66, True))),
    (19.02, W_(("dulu", 18.06, False), ("supaya", 18.32, False))),
    (20.60, W_(("senang", 19.04, False), ("cuci", 19.50, True), ("kotoran", 19.78, False))),
    (22.20, W_(("Ada", 20.76, False), ("tempat", 21.04, False), ("letak tangan", 21.44, True))),
    (23.04, W_(("tempat", 22.24, False), ("sandar", 22.48, True))),
    (24.50, W_(("tempat", 23.08, False), ("letak", 23.46, False), ("tisu", 23.66, True))),
    (25.42, W_(("Bawah", 24.92, False), ("dia", 25.14, False))),
    (26.58, W_(("anti-slip", 25.44, True))),
    (27.44, W_(("Harga", 26.60, False), ("memang", 27.20, False))),
    (28.30, W_(("sangat", 27.46, False), ("berbaloi", 27.76, True))),
    (29.44, W_(("Berminat?", 28.32, False))),
    (30.78, W_(("portable", 29.46, False), ("toilet", 30.38, True))),
    (32.06, W_(("dapatkan", 30.80, False), ("di beg", 31.22, True), ("kuning", 31.40, True))),
]
HOOK = dict(end=6.2, y=100, kicker="tandas mudah alih untuk", title="keuzuran",
            options=[("Orang tua", "01"), ("Sakit lutut", "02"), ("Ibu mengandung", "03")], select_at=[2.12, 2.96, 3.76])
SECTIONS = [
    (10.42, 15.76, "kelebihan", "1 / 3", "boleh bawa ke mana-mana"),
    (15.76, 20.60, "kelebihan", "2 / 3", "senang cuci"),
    (20.60, 26.58, "kelebihan", "3 / 3", "selesa & anti-slip"),
]
STICKERS = [
    (10.66, 15.6, "bawa ke mana-mana", 50, 250, 2.0),
    (12.96, 15.6, "ada baldi ✓", 80, 320, -1.5),
    (17.30, 20.4, "sarung plastik dulu", 50, 250, 2.0),
    (19.04, 20.4, "senang cuci ✓", 80, 320, -1.5),
    (21.44, 24.6, "tempat letak tangan ✓", 50, 260, 2.0),
    (22.48, 24.6, "tempat sandar ✓", 80, 340, -1.5),
    (23.66, 24.6, "tempat letak tisu ✓", 110, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = [(7.74, 8.50, "duduk", True), (25.44, 26.50, "anti-slip", True)]
COVERS = [
    dict(at=35.0, name="Portable Toilet", points=["mudah alih", "ada baldi", "anti-slip"]),
    dict(at=19.0, name="Portable Toilet", points=["ada baldi", "senang cuci"]),
]
CTA = dict(title="berbaloi", title_at=27.76, title_y=230, card_at=28.32, card_y=1180,
           card_label="Portable Toilet", name="Portable Toilet", tags="mudah alih · senang cuci · anti-slip",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
