# Guard Lutut v3 (Drive 1Tp0zl-fDcHp-dYCc-VVVMFRVKSKDJdVN) — berdiri di dapur; bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.25, 2.36),    # "okay … ha" sebelum "tengok"
    (2.68, 3.06),    # "haa" sebelum "dia akan lurus"
    (4.42, 5.40),    # "okay … ha" sebelum "biasa"
    (8.30, 9.62),    # "okay / agak ni"
]
SRC_END = 30.04
TAIL = 0.0
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 22.30
CAPTION_Y = 740       # berdiri, kerap tunduk lihat produk
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # produk ungu → kuning
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.05}   # muka gelap, dinding kuning

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.76, [("Guard", 0.00, True), ("lutut", 0.38, True)]),
    (1.08, [("Tengok", 0.78, False)]),
    (1.78, [("dia", 1.10, False), ("akan", 1.32, False), ("lurus", 1.49, True)]),
    (2.42, [("dengan", 1.80, False), ("sendiri", 2.00, True)]),
    (3.68, [("Biasa", 2.46, False), ("kita", 3.04, False), ("lipat", 3.30, False)]),
    (4.40, [("dia", 3.72, False), ("akan", 3.88, False), ("lembik", 4.05, True)]),
    (5.46, [("Dalam", 4.66, False), ("dia", 5.06, False)]),
    (6.58, [("dia", 5.50, False), ("ada", 5.55, False), ("tertulis", 5.72, False)]),
    (7.48, [("kanan", 6.64, True), ("dan", 6.90, False), ("kiri", 7.10, True)]),
    (8.20, [("macam", 7.52, False), ("tu", 7.80, False)]),
    (9.20, [("Bahagian", 8.34, False), ("depan", 8.56, True)]),
    (10.20, [("bahagian", 9.24, False), ("tempurung", 9.44, True), ("lutut", 9.80, True)]),
    (11.50, [("dia", 10.24, False), ("ada", 10.36, False), ("span", 10.54, True), ("tambahan", 10.84, True)]),
    (12.44, [("Dia", 11.60, False), ("lebih", 11.72, False), ("tebal", 11.98, True)]),
    (14.10, [("Pakai", 12.48, False), ("lebih", 12.98, False), ("meyakinkan", 13.24, True)]),
    (15.40, [("Yang", 14.16, False), ("selalu", 14.40, False), ("trekking", 14.76, True)]),
    (16.24, [("naik", 15.54, False), ("motor", 15.66, True)]),
    (16.92, [("naik", 16.30, False), ("bukit", 16.48, True)]),
    (17.66, [("turun", 16.96, False), ("bukit", 17.16, True)]),
    (18.26, [("Naik", 17.72, False), ("tangga", 17.90, True)]),
    (19.06, [("turun", 18.30, False), ("tangga", 18.46, True), ("tu", 18.84, False)]),
    (20.08, [("sangat", 19.12, False), ("membantu", 19.38, True)]),
    (20.78, [("Berminat", 20.14, False), ("dengan", 20.54, False)]),
    (21.72, [("guard", 20.80, True), ("lutut", 21.14, True), ("ni", 21.52, False)]),
    (22.30, [("klik", 21.76, False), ("beg", 21.92, True), ("kuning", 22.06, True)]),
]
HOOK = dict(end=8.20, y=100, kicker="guard", title="lutut",
            options=[("Lurus sendiri", "01"), ("Kanan & kiri", "02")], select_at=[1.49, 6.64])
SECTIONS = [
    (8.34, 14.12, "kelebihan", "1 / 3", "span tambahan"),
    (14.16, 17.68, "kelebihan", "2 / 3", "trekking, motor, bukit"),
    (17.72, 20.10, "kelebihan", "3 / 3", "naik turun tangga"),
]
STICKERS = [
    (10.54, 14.05, "span tambahan ✓", 50, 260, 2.0),
    (11.98, 14.05, "lebih tebal ✓", 80, 340, -1.5),
    (14.76, 17.62, "trekking ✓", 50, 260, 2.0),
    (15.66, 17.62, "motor ✓", 80, 340, -1.5),
    (16.48, 17.62, "bukit ✓", 50, 420, 1.5),
    (17.90, 20.05, "tangga ✓", 50, 260, 2.0),
]
CIRCLES = []
PHOTOS = [  # guna semula gambar listing dari guard_lutut.py
    (16.30, 19.05, "guard_lutut_assets/bukit.jpg", 640, 840, 380, 2.5),
]
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=23.5, name="Guard Lutut", points=["span tambahan", "lebih tebal", "lurus sendiri"], text_up=260),
    dict(at=16.0, name="Guard Lutut", points=["trekking", "naik bukit", "naik tangga"], text_up=570),
]
CTA = dict(title="membantu", title_at=20.14, title_y=880, card_at=20.30, card_y=1460,
           card_label="Guard Lutut", name="Guard Lutut", tags="span tambahan · lebih tebal",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
