# Kerusi lipat Super Tribe #2 (Drive 1pUQpP2gKVEcWGAeSUyElTmgEd94UdpeL)
REMOVE = [
    (0.0, 1.70),     # senyap di awal
    (6.38, 6.92),    # bunyi pendek "ha" selepas "ABC"
    (13.40, 15.70),  # "baiklah" / bunyi selepas "ketinggian"
    (25.80, 26.38),  # bunyi pendek sebelum "harga"
    (30.15, 31.34),  # "ok," + bunyi lipat kerusi sebelum "macam tu saja"
]
SRC_END = 39.74
TAIL = 0.6
PUNCH_Y = 0.3
END = 30.03
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.22, W_(("Nak", 0.00, False), ("kemas", 0.56, True))),
    (1.90, W_(("nak", 1.22, False), ("buka", 1.40, True))),
    (2.50, W_(("senang", 1.90, True))),
    (3.95, W_(("Semudah", 2.50, False), ("ABC", 3.00, True))),
    (4.70, W_(("Kerusi", 4.00, False), ("ni", 4.18, False))),
    (5.80, W_(("belah", 4.70, False), ("belakang", 4.98, True))),
    (6.40, W_(("kaki", 5.40, True), ("dia", 5.80, False), ("ni", 6.00, False))),
    (7.38, W_(("dia", 6.40, False), ("ada", 6.60, False), ("level", 6.94, True))),
    (8.44, W_(("dia", 7.38, False), ("untuk", 7.80, False), ("kita", 8.14, False))),
    (9.70, W_(("nak", 8.44, False), ("set", 8.68, False), ("ketinggian", 8.78, True))),
    (10.95, W_(("Dia", 9.76, False), ("ada", 9.92, False), ("span", 10.08, True))),
    (11.94, W_(("semua", 10.46, False), ("bagi", 11.10, False), ("belakang", 11.20, True))),
    (13.38, W_(("bagi", 11.94, False), ("kanan", 12.20, True), ("dan", 12.68, False), ("kiri", 12.84, True))),
    (14.52, W_(("dan", 13.20, False), ("bagi", 13.38, False), ("tempat duduk", 13.62, True))),
    (15.40, W_(("Jadinya", 14.52, False), ("duduk", 14.78, False))),
    (16.68, W_(("lebih", 15.16, False), ("selesa", 15.40, True))),
    (17.60, W_(("untuk", 15.92, False), ("memancing", 16.68, True))),
    (18.68, W_(("untuk", 17.60, False), ("camping", 17.80, True))),
    (19.62, W_(("sangat", 18.24, False), ("sesuai", 18.68, True))),
    (20.76, W_(("Harga", 19.62, False), ("sangat", 19.88, False), ("murah", 20.18, True))),
    (21.54, W_(("Nak", 20.76, False), ("bawa", 20.90, True))),
    (22.36, W_(("nak", 21.54, False), ("simpan", 21.72, True))),
    (23.00, W_(("senang", 22.36, True))),
    (23.74, W_(("Macam", 23.00, False), ("tu", 23.26, False), ("saja", 23.46, False))),
    (25.44, W_(("lebih", 23.74, False), ("menjimatkan", 24.12, True), ("ruang", 24.76, True))),
    (26.72, W_(("Berminat", 25.44, False), ("dengan", 25.90, False))),
    (27.58, W_(("kerusi", 26.72, False), ("lipat", 27.08, True))),
    (28.62, W_(("serbaguna", 27.58, True), ("ni", 28.28, False))),
    (30.03, W_(("dapatkan", 28.62, False), ("di beg", 28.90, True), ("kuning", 29.16, True))),
]
HOOK = dict(end=3.95, y=100, kicker="kerusi lipat", title="senang",
            options=[("Nak kemas", "01"), ("Nak buka", "02")], select_at=[0.00, 1.22])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (3.95, 9.70, "kelebihan", "1 / 3", "boleh laras ketinggian"),
    (9.70, 19.62, "kelebihan", "2 / 3", "ada span, duduk selesa"),
    (19.62, 25.44, "kelebihan", "3 / 3", "senang bawa & simpan"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.98, 9.65, "kaki belakang", 50, 260, 2.0),
    (6.94, 9.65, "ada level ✓", 80, 340, -1.5),
    (8.78, 9.65, "set ketinggian ✓", 110, 420, 1.5),
    (10.08, 14.45, "ada span ✓", 50, 260, 2.0),
    (11.20, 14.45, "belakang · kanan · kiri", 80, 340, -1.5),
    (13.62, 14.45, "tempat duduk ✓", 110, 420, 1.5),
    (16.68, 19.55, "memancing ✓", 50, 260, 2.0),
    (17.80, 19.55, "camping ✓", 80, 340, -1.5),
    (20.18, 25.40, "harga murah ✓", 50, 800, 2.0),
    (20.90, 25.40, "senang bawa & simpan", 80, 880, -1.5),
    (24.12, 25.40, "jimat ruang ✓", 110, 960, 1.5),
]
CIRCLES = []
BIG_WORDS = [(15.40, 16.60, "selesa", True)]
COVERS = [  # at = masa video ASAL
    dict(at=20.3, name="Kerusi Lipat Serbaguna", points=["Boleh laras", "Ada span", "Senang simpan"]),
    dict(at=26.8, name="Kerusi Lipat Serbaguna", points=["Harga murah", "Jimat ruang", "Sangat selesa"]),
]
CTA = dict(title="murah", title_at=25.44, title_y=840, card_at=25.70, card_y=1180,
           card_label="Kerusi Lipat", name="Kerusi Lipat Serbaguna", tags="boleh laras · ada span · jimat ruang",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
