# Scaffolding (cat rumah, kaki laras) (Drive 1qgj1-jXiAJUcn5Xrg9fWgq3CHrhVNXCt)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.58),    # "Nah,"
    (9.70, 10.32),   # "okey"
    (22.20, 22.66),  # bunyi pendek sebelum "Kaki"
    (23.14, 23.82),  # gagap "dia," (Kaki dia, dia boleh)
    (25.94, 29.10),  # "Dekat." + ulangan "Kaki dia, dia boleh laras." (simpan ayat lengkap "ikut ketinggian")
    (36.70, 37.30),  # "Nah,"
    (38.42, 38.76),  # "okey/ya" sebelum "dia ringan saja"
]
SRC_END = 41.50
TAIL = 0.0
PUNCH_Y = 0.3

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 32.28
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.14, W_(("Tengok", 0.00, False), ("dah", 0.16, False), ("penuh", 0.34, True))),
    (2.40, W_(("dah", 0.74, False), ("cat", 1.14, True), ("yang", 1.48, False))),
    (3.44, W_(("menitis", 2.40, True), ("kena", 3.10, False))),
    (5.20, W_(("ke atas", 3.44, False), ("scaffolding", 4.04, True), ("ni", 4.66, False))),
    (6.60, W_(("Tadi", 5.30, False), ("aku", 5.88, False), ("mengecat", 6.24, True))),
    (7.56, W_(("rumah", 6.60, True), ("aku", 6.94, False), ("bersama", 7.14, False))),
    (8.62, W_(("dengan", 7.56, False), ("anak-anak", 7.86, True), ("aku", 8.28, False))),
    (9.64, W_(("Sedangkan", 8.66, False), ("ada", 9.00, False), ("benda ni", 9.20, False))),
    (10.98, W_(("sangat", 9.64, False), ("memudahkan", 10.06, True))),
    (12.40, W_(("untuk", 10.98, False), ("nak mengecat", 11.24, False), ("ceiling", 11.80, True))),
    (13.90, W_(("nak", 12.60, False), ("mengecat", 12.70, False), ("di dinding", 13.06, True))),
    (14.76, W_(("bagi", 13.90, False), ("atas", 14.30, True))),
    (15.70, W_(("Sangat", 14.76, False), ("senang", 15.06, True))),
    (16.66, W_(("Dia", 15.76, False), ("ringan", 15.92, True), ("saja", 16.28, False))),
    (17.66, W_(("Tengok", 16.70, False), ("sebelah", 17.20, False), ("ni", 17.58, False))),
    (18.44, W_(("aku", 17.66, False), ("angkat", 17.86, True))),
    (19.40, W_(("satu", 18.14, True), ("tangan", 18.44, True), ("saja", 18.86, False))),
    (20.70, W_(("Kaki dia", 19.50, False), ("boleh", 19.88, False), ("laras", 20.06, True))),
    (21.90, W_(("ikut", 20.70, False), ("ketinggian", 21.06, True))),
    (22.96, W_(("Tengok", 21.94, False), ("dia ada", 22.20, False), ("lubang", 22.52, True))),
    (23.36, W_(("dia ni", 22.96, False))),
    (24.40, W_(("Kita", 23.36, False), ("nak", 23.62, False), ("tinggi", 23.80, True))),
    (25.26, W_(("nak", 24.40, False), ("rendah", 24.58, True))),
    (26.14, W_(("Bahagian", 25.30, False), ("tengah ni", 25.40, False))),
    (27.00, W_(("dia ada", 26.14, False), ("dawai", 26.42, True))),
    (28.70, W_(("Untuk", 27.00, False), ("nak", 27.78, False), ("lebih", 27.96, False), ("stabil", 28.20, True))),
    (29.82, W_(("penyangga", 28.90, True), ("dia", 29.44, False))),
    (31.00, W_(("ringan", 29.82, True), ("saja", 30.32, False))),
    (31.76, W_(("Berminat", 31.06, False))),
    (32.28, W_(("klik", 31.76, False), ("beg", 31.86, True), ("kuning", 32.04, True))),
]
HOOK = dict(end=8.62, y=100, kicker="scaffolding · cat", title="rumah",
            options=[("Cat menitis", "01"), ("Bersama anak", "02")], select_at=[2.40, 7.14])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (8.62, 15.70, "kelebihan", "1 / 3", "mudah mengecat"),
    (15.70, 19.40, "kelebihan", "2 / 3", "ringan"),
    (19.40, 29.82, "kelebihan", "3 / 3", "kaki boleh laras"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (11.80, 15.65, "ceiling ✓", 50, 260, 2.0),
    (13.06, 15.65, "dinding atas ✓", 80, 340, -1.5),
    (15.06, 15.65, "sangat senang ✓", 110, 420, 1.5),
    (17.86, 19.35, "angkat satu tangan ✓", 50, 260, 2.0),
    (20.06, 25.20, "laras ketinggian ✓", 50, 260, 2.0),
    (23.80, 25.20, "nak tinggi", 80, 340, -1.5),
    (24.58, 25.20, "nak rendah ✓", 110, 420, 1.5),
    (28.20, 29.78, "lebih stabil ✓", 50, 260, 2.0),
]
CIRCLES = []
PHOTOS = [  # gambar listing dari owner
    (11.80, 15.60, "scaffolding_cat_assets/cat.jpg", 560, 770, 480, 3.0),      # "mengecat ceiling / dinding"
    (15.92, 17.60, "scaffolding_cat_assets/ringan.jpg", 560, 770, 480, -2.5),  # "dia ringan saja"
    (20.06, 21.90, "scaffolding_cat_assets/laras.jpg", 540, 770, 500, 2.5),    # "boleh laras ikut ketinggian"
    (26.42, 28.70, "scaffolding_cat_assets/dawai.jpg", 660, 770, 340, -3.0),   # "dia ada dawai, lebih stabil"
]
BIG_WORDS = []  # "ringan." tutup muka (muka tinggi tengah) → buang
COVERS = [  # at = masa video ASAL
    dict(at=10.6, name="Scaffolding", points=["Ringan", "Kaki boleh laras", "Lebih stabil"]),
    dict(at=31.0, name="Scaffolding", points=["Mudah mengecat", "Laras ketinggian", "Ada dawai"]),
]
CTA = dict(title="ringan", title_at=29.82, title_y=840, card_at=30.90, card_y=1180,
           card_label="Scaffolding", name="Scaffolding", tags="ringan · laras · stabil",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
