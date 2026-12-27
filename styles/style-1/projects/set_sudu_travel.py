# Set sudu travel (sudu + garfu + chopstick dalam bekas) (Drive 14PxBiKiBZTB7pyHE6RL9M9rTz5BIz64p). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# Lepas build.py: python3 -I styles/style-1/projects/set_sudu_travel_assets/tajuk_putih.py <hf> (tajuk hook + CTA putih atas baju hitam, video ini sahaja)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.20, 6.19),    # "okay, beli… satu, buat" gagap — terus ke "satu bekas macam ini"
    (11.05, 11.53),  # "okay" sebelum "dalam kita tengok"
    (12.70, 13.03),  # bunyi pendek "nah"
    (19.32, 19.74),  # "okay" sebelum "sangat memudahkan"
    (28.58, 29.18),  # "okay" sebelum "warna pink"
]
SRC_END = 37.88
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 30.70
CAPTION_Y = 900       # paras perut: bahagian baju hitam kosong (760 = corak kuning, kata kunci tak jelas)
CARD_Y = 1420
ZOOM = 0.04
CAPTIONS = [
    (1.50, [("Set", 0.00, False), ("sudu", 0.42, True), ("travel", 0.84, True)]),
    (2.42, [("ataupun", 1.62, False), ("untuk", 2.14, False)]),
    (3.60, [("bekal", 2.42, True), ("anak", 2.74, False), ("sekolah", 2.92, True)]),
    (4.90, [("Satu bekas", 3.64, True), ("macam", 4.18, False), ("ini", 4.50, False)]),
    (6.38, [("Dia", 4.92, False), ("macam", 5.02, False), ("kes", 5.90, True)]),
    (7.10, [("alat", 6.40, True), ("tulis", 6.66, True)]),
    (7.96, [("ataupun", 7.10, False), ("pensel", 7.44, True)]),
    (9.10, [("Dalam", 7.98, False), ("kita", 8.18, False), ("tengok", 8.38, True)]),
    (10.60, [("Dia", 9.26, False), ("bagi", 9.46, False), ("sudu", 9.70, True)]),
    (11.94, [("bagi", 10.64, False), ("garfu", 11.46, True)]),
    (12.82, [("dan", 11.94, False), ("satu", 12.52, False)]),
    (13.84, [("pasang", 12.82, False), ("chopstick", 13.28, True)]),
    (15.18, [("Sangat", 13.86, False), ("memudahkan", 14.16, True)]),
    (16.86, [("bagi", 15.20, False), ("anak-anak", 15.66, False), ("untuk sekolah", 16.06, True)]),
    (17.88, [("Kalau", 16.88, False), ("hilang", 17.08, True), ("pun", 17.58, False)]),
    (19.24, [("tak terasa", 17.92, True), ("sangat", 18.88, False)]),
    (20.90, [("sebabnya", 19.24, False), ("harga", 19.84, False), ("sangat murah", 20.18, True)]),
    (22.18, [("Ada", 20.92, False), ("pelbagai", 21.12, False), ("warna", 21.50, True)]),
    (22.96, [("warna", 22.20, False), ("pink", 22.40, True)]),
    (23.76, [("warna", 22.98, False), ("biru", 23.22, True)]),
    (24.80, [("warna", 23.78, False), ("hijau", 24.00, True)]),
    (25.66, [("warna", 24.86, False), ("putih", 25.12, True)]),
    (26.54, [("ataupun", 25.68, False), ("beige", 26.14, True)]),
    (28.00, [("Berminat", 26.56, False), ("dengan", 27.24, False)]),
    (29.78, [("set sudu", 28.00, True), ("untuk", 28.80, False), ("bekal ini", 29.06, False)]),
    (30.70, [("dapatkan", 29.80, False), ("di beg", 30.20, True), ("kuning", 30.42, True)]),
]
HOOK = dict(end=4.85, y=660,  # paras dada: muka naik ke atas frame lepas 2 s (y=100 tutup mata)
            kicker="set sudu untuk", title="bekal",
            options=[("Travel", "01"), ("Anak sekolah", "02")], select_at=[0.84, 2.74])
SECTIONS = [
    (4.85, 9.15, "kelebihan", "1 / 4", "satu bekas, macam kes pensel"),
    (9.15, 16.86, "kelebihan", "2 / 4", "senang untuk anak sekolah"),
    (16.86, 20.90, "kelebihan", "3 / 4", "harga sangat murah"),
    (20.90, 26.54, "kelebihan", "4 / 4", "pelbagai warna"),
]
STICKERS = [
    (9.70, 16.80, "sudu ✓", 50, 260, -2.0),
    (11.46, 16.80, "garfu ✓", 80, 340, 1.5),
    (13.28, 16.80, "chopstick ✓", 50, 420, -1.5),
    (20.18, 20.85, "murah ✓", 720, 260, 2.0),
    (22.40, 26.50, "pink ✓", 50, 260, -2.0),
    (23.22, 26.50, "biru ✓", 80, 340, 1.5),
    (24.00, 26.50, "hijau ✓", 50, 420, -1.5),
    (25.12, 26.50, "putih ✓", 80, 500, 2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=36.2, name="Set Sudu Travel", points=["Sudu, garfu, chopstick", "Satu bekas", "Pelbagai warna"], text_up=-620),
    dict(at=2.6, name="Set Sudu Travel", points=["Bekal anak sekolah", "Satu bekas", "Harga murah"], text_up=150),
]
CTA = dict(title="murah", title_at=26.56, title_y=740, card_at=27.2, card_y=1460,
           card_label="Set Sudu Travel", name="Set Sudu Travel", tags="sudu · garfu · chopstick",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
