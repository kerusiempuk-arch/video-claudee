# Wiper Nakamichi (Drive 1ebo-v2SjMnRIeIHTK2KLSkJO9huGTIIx) — berdiri di luar, baju biru muda; bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.88, 6.14),    # jeda "kepada … kereta"
    (8.02, 8.53),    # jeda selepas "tengok"
    (11.80, 12.38),  # bunyi kotak selepas "16 inci"
    (14.28, 16.10),  # bunyi buka kotak
    (17.12, 18.50),  # bunyi buka plastik
    (20.05, 21.10),  # bunyi plastik
    (22.50, 22.88),  # jeda "kereta … wiper"
    (30.50, 41.66),  # buka plastik + "okey, aku buka…" + "kertas dia" (ayat sampingan)
    (44.12, 48.20),  # "dekatlah sikit … cakap dulu" (arahan kepada jurukamera)
    (50.62, 51.42),  # "okey"
]
SRC_END = 55.83
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 32.23
CAPTION_Y = 800       # berdiri; muka turun naik (dagu sampai ~y 780)
CARD_Y = 1460
ZOOM = 0.04

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.24, [("Wiper", 0.00, True), ("daripada", 0.80, False)]),
    (2.18, [("Nakamichi", 1.24, True)]),
    (3.66, [("Kita", 2.24, False), ("tengok", 2.78, False), ("dalam", 3.26, True)]),
    (4.70, [("sebelum", 3.68, False), ("aku", 4.10, False), ("tukar", 4.32, True)]),
    (6.40, [("kepada", 4.72, False), ("kereta", 5.34, True), ("aku", 5.94, False), ("ni", 6.18, False)]),
    (6.92, [("Tengok", 6.60, False)]),
    (8.24, [("dia", 6.94, False), ("ada", 7.12, False), ("dua", 7.28, True), ("saiz", 7.82, True)]),
    (9.70, [("Ini", 8.28, False), ("16", 8.58, True), ("inci", 9.10, True)]),
    (10.84, [("Yang", 9.84, False), ("satu", 10.08, False), ("lagi", 10.40, False), ("ni", 10.64, False)]),
    (11.90, [("24", 10.86, True), ("inci", 11.40, True)]),
    (12.76, [("Tengok", 11.94, False), ("aku", 12.12, False), ("buka", 12.28, True)]),
    (14.30, [("Kita", 12.78, False), ("tengok", 13.00, False), ("desain", 13.34, True), ("dia", 13.74, False)]),
    (15.70, [("Mana", 14.60, False), ("yang", 14.88, False), ("kereta", 15.14, True)]),
    (16.68, [("wiper", 15.72, True), ("dah", 16.16, False), ("bunyi", 16.36, False)]),
    (18.06, [("keriut-keriut", 16.70, True), ("tu", 17.74, False)]),
    (19.12, [("eloklah", 18.08, False), ("bertukar", 18.64, True)]),
    (20.10, [("kepada", 19.14, False), ("yang", 19.32, False), ("baru", 19.56, True)]),
    (20.84, [("Tengok", 20.28, False), ("dia", 20.54, False), ("punya", 20.70, False)]),
    (22.20, [("getah", 20.86, True), ("silikon", 21.18, True), ("dalam", 21.64, False)]),
    (23.40, [("siap", 22.22, False), ("ada", 22.38, False), ("cover", 22.52, True), ("lagi", 22.90, False)]),
    (24.14, [("Ada", 23.58, False), ("brand", 23.84, False)]),
    (25.84, [("Nakamichi", 24.16, True), ("di", 25.24, False), ("sini", 25.44, False)]),
    (26.56, [("Tengok", 25.90, False), ("brand", 26.32, False)]),
    (28.18, [("Nakamichi", 26.58, True), ("original", 27.46, True)]),
    (29.04, [("Berminat", 28.20, False), ("dengan", 28.68, False)]),
    (30.18, [("wiper", 29.06, True), ("daripada", 29.60, False)]),
    (31.02, [("Nakamichi", 30.20, True), ("ni", 30.80, False)]),
    (32.23, [("dapatkan", 31.04, False), ("di", 31.36, False), ("beg", 31.46, True), ("kuning", 31.62, True)]),
]
HOOK = dict(end=6.44, y=1180, kicker="wiper", title="nakamichi",
            options=[("Tengok dalam", "01"), ("Tukar wiper", "02")], select_at=[2.78, 4.32])
SECTIONS = [
    (6.44, 11.92, "kelebihan", "1 / 3", "ada dua saiz"),
    (20.24, 23.50, "kelebihan", "2 / 3", "getah silikon"),
    (23.50, 28.16, "kelebihan", "3 / 3", "brand Nakamichi"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.58, 11.86, "16 inci ✓", 50, 260, 2.0),
    (10.86, 11.86, "24 inci ✓", 80, 340, -1.5),
    (16.36, 20.16, "keriut ✗", 50, 260, 2.0),
    (18.64, 20.16, "tukar baru ✓", 80, 340, -1.5),
    (21.18, 23.44, "getah silikon ✓", 755, 260, 2.0),
    (22.52, 23.44, "ada cover ✓", 790, 340, -1.5),
    (27.46, 28.12, "original ✓", 50, 260, 2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=53.0, name="Wiper Nakamichi", points=["16 & 24 inci", "Getah silikon", "Ada cover"], text_up=-600),
    dict(at=48.8, name="Wiper Nakamichi", points=["Original", "Getah silikon", "Ada cover"], text_up=520),
]
CTA = dict(title="wiper", title_at=29.06, title_y=930, card_at=29.60, card_y=1460,
           card_label="Wiper Nakamichi", name="Wiper Nakamichi", tags="16 inci · 24 inci · silikon",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
