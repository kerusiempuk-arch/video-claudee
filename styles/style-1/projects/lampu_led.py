# Lampu LED tiub boleh cas (Drive 11YM1VNovmqr-fZuO-8_LJqsjP8glyBDK)
REMOVE = [
    (12.36, 12.90),  # "okay"
    (16.54, 17.36),  # "okay"
    (24.80, 25.86),  # "okay"
]
SRC_END = 32.95
TAIL = 1.2
PUNCH_Y = 0.25
END = 27.73
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.54, W_(("Nak", 0.00, False), ("pergi", 0.26, False), ("kemping?", 0.58, True))),
    (2.90, W_(("Nak", 1.66, False), ("lepak", 1.82, False), ("depan", 2.62, False))),
    (3.42, W_(("rumah", 2.90, True))),
    (4.38, W_(("belakang", 3.42, False), ("rumah", 3.80, True))),
    (5.38, W_(("kat", 4.38, False), ("pondok?", 4.46, True))),
    (6.94, W_(("Bawa", 5.38, False), ("lampu ni", 5.66, True), ("saja", 6.28, False))),
    (8.62, W_(("Atau", 6.94, False), ("keluar", 7.70, False), ("malam", 8.00, True))),
    (9.40, W_(("pergi", 8.62, False), ("pasar", 8.76, True))),
    (10.32, W_(("kedai", 9.58, True), ("runcit", 9.80, True))),
    (11.28, W_(("pergi", 10.32, False), ("surau", 10.52, True))),
    (11.94, W_(("Lebih", 11.28, False), ("selamat", 11.48, True))),
    (13.34, W_(("Dia", 11.94, False), ("sangat", 12.34, False), ("terang", 12.64, True))),
    (14.98, W_(("Ada", 13.34, False), ("tiga mod", 13.52, True), ("cahaya", 14.06, False))),
    (15.86, W_(("Ini", 14.98, False), ("hanger", 15.22, True))),
    (16.94, W_(("Boleh", 15.86, False), ("pegang", 16.26, True), ("tangan", 16.52, False))),
    (18.18, W_(("ataupun", 16.94, False), ("gantung", 17.46, True))),
    (19.06, W_(("Bahagian", 18.18, False), ("belakang", 18.38, False))),
    (19.74, W_(("dia", 19.06, False), ("bermagnet", 19.20, True))),
    (21.40, W_(("boleh", 19.98, False), ("lekat", 20.18, False), ("dinding", 20.64, True))),
    (22.72, W_(("Lampu ni", 21.40, False), ("sangat", 22.00, False), ("sesuai", 22.32, False))),
    (24.30, W_(("untuk", 23.08, False), ("kecemasan", 23.40, True))),
    (25.96, W_(("Contohnya", 24.30, False), ("tiada", 24.82, False), ("elektrik", 25.32, True))),
    (26.80, W_(("Berminat", 25.96, False), ("dapatkan", 26.40, False))),
    (27.73, W_(("di beg", 26.80, True), ("kuning", 27.08, True))),
]
HOOK = dict(end=6.66, y=100, kicker="lampu LED", title="serbaguna",
            options=[("Kemping", "01"), ("Rumah", "02"), ("Pondok", "03")], select_at=[0.58, 2.90, 4.46])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (11.28, 14.98, "kelebihan", "1 / 3", "sangat terang"),
    (14.98, 18.18, "kelebihan", "2 / 3", "ada hanger"),
    (18.18, 21.30, "kelebihan", "3 / 3", "bermagnet"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.76, 11.15, "pasar", 50, 260, 2.0),
    (9.58, 11.15, "kedai runcit", 80, 340, -1.5),
    (10.52, 11.15, "surau ✓", 110, 420, 1.5),
    (11.48, 14.90, "selamat ✓", 50, 250, 2.0),
    (13.52, 14.90, "3 mod ✓", 80, 320, -1.5),
    (16.26, 18.10, "pegang", 50, 250, 2.0),
    (17.46, 18.10, "gantung ✓", 80, 320, -1.5),
    (20.18, 21.30, "lekat dinding ✓", 50, 250, 2.0),
]
CIRCLES = []
BIG_WORDS = [(23.40, 25.90, "kecemasan", True)]
COVERS = [  # at = masa video ASAL
    dict(at=31.5, name="Lampu LED Serbaguna", points=["3 mod cahaya", "Ada hanger", "Bermagnet"]),
    dict(at=14.5, name="Lampu LED Serbaguna", points=["Sangat terang", "Lekat dinding", "Kecemasan"]),
]
CTA = dict(title="serbaguna", title_at=25.96, title_y=230, card_at=26.20, card_y=1180,
           card_label="Lampu LED", name="Lampu LED Serbaguna", tags="3 mod cahaya · hanger · magnet",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
