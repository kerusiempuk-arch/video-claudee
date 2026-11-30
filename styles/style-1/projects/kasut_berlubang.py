# Kasut berlubang (Drive 1l4ucmbElb9kpprc3GaMCbZaaTZ0qrLnk)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (7.26, 7.95),    # "okey"
    (12.80, 17.68),  # "okey" + "Bahagian tapak dia dekat semua. Kalau begini aku hundur lagi" (cubaan pertama)
    (24.72, 25.58),  # bunyi tak jelas sebelum "yang basah" (ulang / perkataan tergantung)
    (25.97, 26.72),  # bunyi pendek selepas "basah"
    (27.42, 27.70),  # "okay" sebelum "kita tengok belah dalam"
    (29.45, 33.28),  # "Dekat kolar-kolar semua. Baik," (tak jelas / ayat tak habis)
    (38.12, 41.90),  # "ha… Ya? Okey… ha" masa buka insole
]
SRC_END = 48.60       # buang "Sama kan?" di hujung
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 29.91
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
    (16.86, W_(("Jalan", 15.42, False), ("atas", 16.22, False), ("sini", 16.38, False))),
    (17.50, W_(("yang", 16.90, False), ("basah", 17.14, True))),
    (18.24, W_(("dia", 17.38, False), ("takkan", 17.54, False), ("licin", 17.72, True))),
    (19.74, W_(("Kita", 18.26, False), ("tengok", 18.48, False), ("belah dalam", 18.74, True))),
    (21.74, W_(("dalam", 19.94, False), ("dia", 20.26, False), ("ada span", 20.48, True))),
    (22.76, W_(("Kalau", 21.78, False), ("kotor", 22.02, True))),
    (23.40, W_(("boleh", 22.60, False), ("buka", 22.78, True))),
    (24.00, W_(("dan", 23.16, False), ("kita", 23.38, False), ("cuci", 23.60, True))),
    (25.04, W_(("Tengok", 24.02, False), ("getah", 24.28, True), ("dia", 24.68, False))),
    (26.20, W_(("sangat", 25.06, False), ("selesa", 25.34, True))),
    (27.70, W_(("Berminat", 26.22, False), ("dengan", 26.62, False), ("kasut", 26.98, True))),
    (28.74, W_(("yang", 27.70, False), ("berlubang", 27.94, True), ("ni", 28.44, False))),
    (29.91, W_(("dapatkan", 28.76, False), ("beg", 29.36, True), ("kuning", 29.45, True))),
]
HOOK = dict(end=6.80, y=100, kicker="kasut paling", title="selesa",
            options=[("Santai-santai", "01"), ("Pergi kedai", "02")], select_at=[3.74, 4.84])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.90, 11.40, "kelebihan", "1 / 3", "berlubang, tak panas"),
    (11.46, 18.24, "kelebihan", "2 / 3", "tapak tebal, anti-slip"),
    (18.26, 24.00, "kelebihan", "3 / 3", "boleh buka & cuci"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (7.06, 11.3, "berlubang ✓", 50, 260, 2.0),
    (8.62, 11.3, "tak panas ✓", 80, 340, -1.5),
    (10.54, 11.3, "udara lancar ✓", 110, 420, 1.5),
    (13.10, 18.2, "bunga tapak tebal ✓", 50, 260, 2.0),
    (14.76, 18.2, "anti-slip ✓", 80, 340, -1.5),
    (17.14, 18.2, "basah? tak licin ✓", 110, 420, 1.5),
    (20.48, 24.0, "ada span ✓", 50, 260, 2.0),
    (22.78, 24.0, "boleh buka ✓", 80, 340, -1.5),
    (23.60, 24.0, "boleh cuci ✓", 110, 420, 1.5),
]
CIRCLES = []
COVERS = []
BIG_WORDS = [(25.34, 26.20, "selesa", True)]
CTA = dict(title="selesa", title_at=26.22, title_y=230, card_at=26.22, card_y=1180,
           card_label="Kasut", name="Kasut Berlubang", tags="tak panas · anti-slip · boleh cuci",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
