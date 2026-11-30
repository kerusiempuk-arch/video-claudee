# Kasut berlubang (Drive 1l4ucmbElb9kpprc3GaMCbZaaTZ0qrLnk)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (7.26, 7.95),    # "okey"
    (12.80, 17.68),  # "okey" + "Bahagian tapak dia dekat semua. Kalau begini aku hundur lagi" (cubaan pertama)
    (26.20, 26.72),  # bunyi pendek selepas "simen yang basah"
    (27.42, 27.70),  # "okay" sebelum "kita tengok belah dalam"
    (29.45, 33.28),  # "Dekat kolar-kolar semua. Baik," (tak jelas / ayat tak habis)
    (38.12, 41.90),  # "ha… Ya? Okey… ha" masa buka insole
]
SRC_END = 48.60       # buang "Sama kan?" di hujung
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 31.00
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.88, W_(("Tengok", 0.00, False))),
    (1.96, W_(("sangat", 0.90, False), ("selesa", 1.24, True))),
    (3.44, W_(("Aku", 2.00, False), ("pakai", 2.16, False), ("kasut ni", 2.50, True))),
    (4.56, W_(("untuk", 3.48, False), ("santai-santai", 3.74, True))),
    (6.00, W_(("pergi", 4.56, False), ("kedai", 4.84, True), ("ke apa", 5.32, False))),
    (6.88, W_(("sangat", 6.02, False), ("selesa", 6.28, True))),
    (7.98, W_(("Dia", 6.90, False), ("berlubang", 7.06, True))),
    (9.70, W_(("jadinya", 8.02, False), ("tak", 8.32, False), ("panas", 8.62, True))),
    (11.40, W_(("Pengudaraan", 9.76, False), ("lebih", 10.30, False), ("lancar", 10.54, True))),
    (12.76, W_(("Bahagian", 11.46, False), ("tapak", 11.74, True), ("dia", 12.16, False))),
    (13.86, W_(("tengok", 12.80, False), ("bunga", 13.10, True), ("dia", 13.54, False))),
    (14.72, W_(("sangat", 13.88, False), ("tebal", 14.14, True))),
    (15.40, W_(("anti-slip", 14.76, True))),
    (16.20, W_(("Jalan", 15.42, False), ("kat", 15.94, False))),
    (16.96, W_(("atas", 16.22, False), ("simen", 16.38, True))),
    (18.36, W_(("yang", 16.99, False), ("basah", 17.84, True))),
    (19.33, W_(("dia", 18.40, False), ("takkan", 18.60, False), ("licin", 18.82, True))),
    (20.83, W_(("Kita", 19.35, False), ("tengok", 19.57, False), ("belah dalam", 19.83, True))),
    (22.83, W_(("dalam", 21.03, False), ("dia", 21.35, False), ("ada span", 21.57, True))),
    (23.85, W_(("Kalau", 22.87, False), ("kotor", 23.11, True))),
    (24.49, W_(("boleh", 23.69, False), ("buka", 23.87, True))),
    (25.09, W_(("dan", 24.25, False), ("kita", 24.47, False), ("cuci", 24.69, True))),
    (26.13, W_(("Tengok", 25.11, False), ("getah", 25.37, True), ("dia", 25.77, False))),
    (27.29, W_(("sangat", 26.15, False), ("selesa", 26.43, True))),
    (28.79, W_(("Berminat", 27.31, False), ("dengan", 27.71, False), ("kasut", 28.07, True))),
    (29.83, W_(("yang", 28.79, False), ("berlubang", 29.03, True), ("ni", 29.53, False))),
    (31.00, W_(("dapatkan", 29.85, False), ("beg", 30.45, True), ("kuning", 30.54, True))),
]
HOOK = dict(end=6.80, y=100, kicker="kasut paling", title="selesa",
            options=[("Santai-santai", "01"), ("Pergi kedai", "02")], select_at=[3.74, 4.84])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.90, 11.40, "kelebihan", "1 / 3", "berlubang, tak panas"),
    (11.46, 19.33, "kelebihan", "2 / 3", "tapak tebal, anti-slip"),
    (19.35, 25.09, "kelebihan", "3 / 3", "boleh buka & cuci"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (7.06, 11.3, "berlubang ✓", 50, 260, 2.0),
    (8.62, 11.3, "tak panas ✓", 80, 340, -1.5),
    (10.54, 11.3, "udara lancar ✓", 110, 420, 1.5),
    (13.10, 19.3, "bunga tapak tebal ✓", 50, 260, 2.0),
    (14.76, 19.3, "anti-slip ✓", 80, 340, -1.5),
    (17.84, 19.3, "tak licin ✓", 110, 420, 1.5),
    (21.57, 25.1, "ada span ✓", 50, 260, 2.0),
    (23.87, 25.1, "boleh buka ✓", 80, 340, -1.5),
    (24.69, 25.1, "boleh cuci ✓", 110, 420, 1.5),
]
CIRCLES = []
COVERS = [  # at = masa video ASAL
    dict(at=28.2, name="Kasut Berlubang", points=["Tak panas", "Anti-slip", "Boleh cuci"]),
    dict(at=34.0, name="Kasut Berlubang", points=["Tak panas", "Anti-slip", "Boleh cuci"]),
]
BIG_WORDS = [(26.43, 27.29, "selesa", True)]
CTA = dict(title="selesa", title_at=27.31, title_y=230, card_at=27.31, card_y=1180,
           card_label="Kasut", name="Kasut Berlubang", tags="tak panas · anti-slip · boleh cuci",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
