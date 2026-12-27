# Jaring Tingkap (Drive 1dD-nyDXaHb6QSDGXryPS6AJVu3rM8NjV)
REMOVE = [
    (0.00, 0.38),     # senyap
    (2.33, 3.83),     # tersasul "rumah … eh" -> "ukur | tingkap rumah aku ni"
    (9.62, 10.30),    # "okay / nah"
    (15.87, 18.38),   # "okey" + senyap
]
SRC_END = 23.15
TAIL = 0.45
PUNCH_Y = 0.25
END = 17.46
CAPTION_Y = 1120      # masa hook muka rendah (dagu ~1080), kemudian berdiri rapat (dagu ~880)
CARD_Y = 1420
CAPTION_ACCENT = (255, 212, 59, 255)   # baju kelabu-biru
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.24, W_(("Jaring", 0.02, True), ("tingkap", 0.56, True))),
    (1.98, W_(("Aku", 1.28, False), ("nak", 1.42, False), ("ukur", 1.60, True))),
    (3.30, W_(("tingkap", 1.98, True), ("rumah", 2.38, False), ("aku ni", 2.66, False))),
    (4.10, W_(("Nanti", 3.34, False), ("aku nak", 3.50, False), ("pasang", 3.78, True))),
    (5.08, W_(("jaring", 4.10, True), ("ni", 4.58, False))),
    (6.06, W_(("supaya", 5.10, False), ("nyamuk", 5.56, True))),
    (6.70, W_(("serangga", 6.06, True),)),
    (7.40, W_(("dia", 6.70, False), ("tak masuk", 6.86, True))),
    (8.46, W_(("Dia", 7.45, False), ("sangat", 7.76, False), ("kuat", 8.14, True))),
    (9.18, W_(("jaring", 8.46, False), ("ni", 8.82, False))),
    (10.45, W_(("tapi dia", 9.20, False), ("lembut", 9.54, True), ("saja", 9.92, False))),
    (11.45, W_(("Nak", 10.47, False), ("pasang", 10.62, True))),
    (12.24, W_(("boleh", 11.50, False), ("buat", 11.62, False), ("DIY", 11.84, True))),
    (13.16, W_(("sendiri", 12.24, True),)),
    (14.26, W_(("Harga", 13.20, False), ("sangat", 13.44, False), ("murah", 13.72, True))),
    (15.16, W_(("Berminat", 14.30, False), ("dengan", 14.74, False))),
    (16.22, W_(("jaring", 15.16, True), ("tingkap", 15.46, True), ("ni", 15.90, False))),
    (17.46, W_(("dapatkan", 16.25, False), ("di beg", 16.54, True), ("kuning", 16.70, True))),
]
HOOK = dict(end=5.02, y=100, kicker="jaring", title="tingkap",
            options=[("Ukur tingkap", "01"), ("Pasang jaring", "02")], select_at=[1.60, 3.78])
SECTIONS = [
    (5.08, 7.40, "kelebihan", "1 / 3", "nyamuk & serangga tak masuk"),
    (7.42, 10.42, "kelebihan", "2 / 3", "kuat tapi lembut"),
    (10.44, 13.16, "kelebihan", "3 / 3", "pasang sendiri"),
]
STICKERS = [
    (5.56, 7.36, "nyamuk ✗", 50, 260, 2.0),
    (6.06, 7.36, "serangga ✗", 80, 340, -1.5),
    (8.14, 10.38, "sangat kuat ✓", 50, 260, 2.0),
    (9.54, 10.38, "lembut ✓", 80, 340, -1.5),
    (10.66, 13.12, "boleh pasang ✓", 50, 260, 2.0),
    (11.84, 13.12, "DIY sendiri ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=8.0, text_up=-240, name="Jaring Tingkap", points=["nyamuk tak masuk", "sangat kuat", "pasang sendiri"]),
    dict(at=13.5, text_up=-240, name="Jaring Tingkap", points=["kuat tapi lembut", "boleh DIY", "harga murah"]),
]
CTA = dict(title="murah", title_at=13.44, title_y=200, card_at=14.30, card_y=1460,
           card_label="Jaring Tingkap", name="Jaring Tingkap", tags="kuat · lembut · DIY",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
