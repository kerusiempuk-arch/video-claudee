# Guard Lutut v2 (Drive 1KjUuOpQA_Kcj0s-QwCHp1eCHG4rcTM6p) — berdiri di luar, latar gelap; bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.74, 4.96),    # bunyi pendek selepas "sebabnya"
    (10.78, 11.54),  # "okey" selepas "lebih tebal"
]
SRC_END = 33.84
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 27.90
CAPTION_Y = 740       # berdiri, kerap tunduk lihat produk
CARD_Y = 1420
ZOOM = 0.04

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.00, [("Guard", 0.00, True), ("lutut", 0.36, True)]),
    (2.02, [("Tengok", 1.04, False), ("aku", 1.34, False), ("buat", 1.56, False)]),
    (2.88, [("dia", 2.06, False), ("akan", 2.20, False), ("tegang", 2.38, True)]),
    (3.42, [("dengan", 2.66, False), ("sendiri", 2.90, True)]),
    (4.32, [("Sebabnya", 3.44, False)]),
    (5.08, [("dia", 4.34, False), ("ada", 4.42, False), ("tertulis", 4.52, False)]),
    (6.44, [("kanan", 5.10, True), ("dan", 5.70, False), ("kiri", 5.88, True)]),
    (7.48, [("Bahagian", 6.48, False), ("tempurung", 6.76, True), ("lutut", 7.06, True)]),
    (8.82, [("dia", 7.50, False), ("ada", 7.64, False), ("span", 7.80, True), ("tambahan", 8.08, True)]),
    (9.80, [("lebih", 8.84, False), ("tebal", 9.26, True)]),
    (11.12, [("Untuk", 10.20, False), ("yang", 10.32, False), ("selalu", 10.68, False)]),
    (12.60, [("travel", 11.14, True), ("apa", 11.62, False), ("semua", 11.88, False), ("tu", 12.18, False)]),
    (14.20, [("ni", 12.72, False), ("sangat", 12.96, False), ("membantu", 13.28, True)]),
    (15.96, [("Dia", 14.78, False), ("memberi", 15.02, False), ("sokongan", 15.44, True)]),
    (16.72, [("yang", 15.98, False), ("lebih", 16.18, True), ("kepada", 16.44, False)]),
    (17.70, [("lutut", 16.74, True), ("kita", 17.10, False)]),
    (19.38, [("Yang", 17.94, False), ("jaga", 18.24, False), ("trekking", 18.60, True), ("ke", 19.10, False)]),
    (19.96, [("naik", 19.40, False), ("gunung", 19.64, True)]),
    (20.88, [("panjat", 19.98, False), ("gunung", 20.30, True)]),
    (22.50, [("camping", 20.96, True), ("sangat", 21.44, False), ("sesuai", 21.86, True)]),
    (23.76, [("Kain", 22.58, False), ("dia", 22.68, False), ("pun", 22.88, False), ("tebal", 23.04, True)]),
    (25.54, [("Getah", 23.80, False), ("dia", 24.12, False), ("elastik", 24.42, True), ("kuat", 25.06, True)]),
    (26.26, [("Berminat", 25.58, False), ("dengan", 25.94, False)]),
    (27.16, [("guard", 26.28, True), ("lutut", 26.52, True), ("ni", 26.90, False)]),
    (27.90, [("dapatkan", 27.18, False), ("di", 27.46, False), ("beg", 27.56, True), ("kuning", 27.72, True)]),
]
HOOK = dict(end=6.46, y=100, kicker="guard", title="lutut",
            options=[("Tegang sendiri", "01"), ("Kanan & kiri", "02")], select_at=[2.38, 5.10])
SECTIONS = [
    (6.48, 10.18, "kelebihan", "1 / 4", "span tambahan"),
    (10.18, 17.90, "kelebihan", "2 / 4", "sokongan lutut"),
    (17.90, 22.56, "kelebihan", "3 / 4", "trekking, naik gunung"),
    (22.56, 25.56, "kelebihan", "4 / 4", "kain & getah"),
]
STICKERS = [  # muka di kiri/tengah frame → sticker di kanan
    (8.08, 10.12, "span tambahan ✓", 700, 260, 2.0),
    (9.26, 10.12, "lebih tebal ✓", 730, 340, -1.5),
    (11.14, 14.70, "travel ✓", 740, 260, 2.0),
    (15.44, 17.80, "lebih sokongan ✓", 700, 260, 2.0),
    (18.60, 22.50, "trekking ✓", 740, 260, 2.0),
    (19.64, 22.50, "naik gunung ✓", 720, 340, -1.5),
    (20.96, 22.50, "camping ✓", 750, 420, 1.5),
    (23.04, 25.50, "kain tebal ✓", 730, 260, 2.0),
    (24.42, 25.50, "getah elastik ✓", 710, 340, -1.5),
    (25.06, 25.50, "kuat ✓", 760, 420, 1.5),
]
CIRCLES = []
PHOTOS = [  # guna semula gambar listing dari guard_lutut.py; kanan bawah supaya produk di tangan tak tertutup
    (7.80, 10.12, "guard_lutut_assets/dalam.jpg", 640, 1330, 380, -2.5),
    (19.40, 22.50, "guard_lutut_assets/bukit.jpg", 640, 1330, 380, 2.5),
]
BIG_WORDS = []
COVERS = [
    dict(at=32.5, name="Guard Lutut", points=["Span tambahan", "Kain tebal", "Getah elastik"], text_up=50),
    dict(at=6.2, name="Guard Lutut", points=["Trekking", "Naik gunung", "Camping"], text_up=-440),
]
CTA = dict(title="lutut", title_at=25.58, title_y=200, card_at=25.9, card_y=1460,
           card_label="Guard Lutut", name="Guard Lutut", tags="span tambahan · kain tebal · elastik",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
