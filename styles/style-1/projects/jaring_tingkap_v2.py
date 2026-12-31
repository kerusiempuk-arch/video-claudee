# Jaring Tingkap v2 (Drive 1UMW-I4wt7LMR70G9NiXUdqxSJHVJQuAF)
REMOVE = [
    (2.42, 2.72),     # "okay"
    (5.15, 5.54),     # "nah"
    (6.92, 7.60),     # bunyi klik + senyap
    (9.94, 10.25),    # "okay"
    (12.74, 13.86),   # "mana ruah" (owner minta buang)
    (17.46, 17.98),   # tersasul "salir…" -> "ada | saluran angin"
    (19.66, 20.04),   # "nah"
    (23.40, 23.92),   # "okay"
]
SRC_END = 29.60
TAIL = 0.45
PUNCH_Y = 0.05
END = 23.08
CAPTION_Y = 680
CARD_Y = 1420
CAPTION_ACCENT = (255, 212, 59, 255)   # baju kelabu-biru
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.26, W_(("Jaring", 0.32, True), ("tingkap", 0.68, True))),
    (2.42, W_(("ataupun", 1.26, False), ("jaring", 1.68, True), ("nyamuk", 1.92, True))),
    (3.32, W_(("nak", 2.44, False), ("buat", 2.68, False), ("DIY", 2.90, True))),
    (4.00, W_(("sendiri", 3.32, True),)),
    (4.80, W_(("nak", 4.20, False), ("pasang", 4.32, True))),
    (5.74, W_(("sangat", 4.80, False), ("senang", 5.18, True))),
    (6.90, W_(("Dia", 5.76, False), ("sangat", 6.10, False), ("kuat", 6.42, True))),
    (8.24, W_(("tapi dia", 7.04, False), ("lembut", 7.40, True), ("saja", 7.82, False))),
    (9.40, W_(("Dia", 8.30, False), ("tahan", 8.60, True), ("lama", 8.86, True))),
    (10.86, W_(("jadinya", 9.50, False), ("susah nak", 9.74, True), ("mereput", 10.34, True))),
    (11.66, W_(("mana", 10.90, False), ("rumah", 11.20, False))),
    (12.84, W_(("bagi", 11.88, False), ("tingkap", 12.14, True), ("tu", 12.62, False))),
    (13.70, W_(("ada", 12.84, False), ("ruang", 13.24, True))),
    (14.58, W_(("ada", 13.74, False), ("saluran", 14.00, True))),
    (15.56, W_(("angin", 14.58, True), ("masuk", 14.90, True), ("tu", 15.28, False))),
    (16.30, W_(("pasang", 15.60, False), ("ni", 16.10, False))),
    (17.46, W_(("serangga", 16.32, True), ("nyamuk", 17.04, True))),
    (18.52, W_(("dia", 17.48, False), ("tak akan masuk", 17.64, True), ("rumah", 18.10, False))),
    (19.76, W_(("Harga pun", 18.56, False), ("sangat", 19.04, False), ("murah", 19.32, True))),
    (20.60, W_(("Berminat", 19.80, False), ("dengan", 20.26, False))),
    (21.70, W_(("jaring", 20.62, True), ("tingkap", 20.90, True), ("ni", 21.36, False))),
    (23.08, W_(("dapatkan", 21.76, False), ("di beg", 22.10, True), ("kuning", 22.26, True))),
]
HOOK = dict(end=5.72, y=1000, kicker="jaring", title="tingkap",
            options=[("Buat DIY sendiri", "01"), ("Senang pasang", "02")], select_at=[2.90, 4.32])
SECTIONS = [
    (5.76, 10.84, "kelebihan", "1 / 3", "kuat, lembut & tahan lama"),
    (10.88, 15.56, "kelebihan", "2 / 3", "angin masih boleh masuk"),
    (15.60, 18.52, "kelebihan", "3 / 3", "nyamuk & serangga tak masuk"),
]
STICKERS = [
    (6.42, 7.36, "sangat kuat ✓", 700, 260, 2.0),
    (7.40, 8.24, "lembut ✓", 50, 260, 2.0),
    (8.86, 10.82, "tahan lama ✓", 50, 260, 2.0),
    (10.20, 10.82, "susah mereput ✓", 80, 340, -1.5),
    (14.58, 15.52, "angin masuk ✓", 50, 260, 2.0),
    (16.32, 18.48, "serangga ✗", 50, 260, 2.0),
    (17.04, 18.48, "nyamuk ✗", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=24.5, text_up=-240, name="Jaring Tingkap", points=["nyamuk tak masuk", "tahan lama", "senang pasang"]),
    dict(at=13.8, text_up=-240, name="Jaring Tingkap", points=["kuat tapi lembut", "boleh DIY", "harga murah"]),
]
CTA = dict(title="murah", title_at=19.04, title_y=900, card_at=19.80, card_y=1460,
           card_label="Jaring Tingkap", name="Jaring Tingkap", tags="kuat · tahan lama · DIY",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
