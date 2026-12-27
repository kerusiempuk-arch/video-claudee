# Pelekat Tikus (Drive 1F0xUrt1TTjGGeWYUcccIuj0zzkDtGFqA) — mencangkung di dapur; bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (12.18, 12.54),  # "nah" sebelum "tengok sekali"
    (19.30, 19.64),  # "nah" sebelum "tengok tu"
    (24.00, 24.94),  # "okey" selepas "sini"
    (32.68, 33.32),  # "okey" sebelum "berminat"
    (34.80, 35.66),  # senyap tengah "pelekat … tikus"
]
SRC_END = 37.95
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 29.97
CAPTION_Y = 760       # mencangkung, dagu turun hingga y ~717
CARD_Y = 1450
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju kelabu-biru → kuning

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.24, [("Pelekat", 0.04, True), ("tikus", 0.54, True)]),
    (2.68, [("Letak", 1.50, False), ("bawah", 1.78, False), ("dapur", 2.14, True)]),
    (3.84, [("ke", 2.70, False), ("tepi", 2.98, False), ("rumah", 3.32, True)]),
    (5.28, [("ke", 3.86, False), ("belakang", 4.28, False), ("almari", 4.66, True)]),
    (6.48, [("ke", 5.30, False), ("bawah", 5.62, False), ("katil", 6.06, True)]),
    (7.94, [("ataupun", 6.72, False), ("mana-mana", 7.18, True), ("tempat", 7.60, False)]),
    (8.86, [("yang", 7.96, False), ("kita", 8.10, False), ("jangka", 8.32, False)]),
    (10.00, [("laluan", 8.92, True), ("tikus", 9.36, True)]),
    (11.46, [("Pelekat", 10.06, False), ("dia", 10.64, False), ("sangat", 10.80, True), ("kuat", 11.16, True)]),
    (12.56, [("Tengok", 11.48, False), ("sekali", 11.72, False), ("aku", 12.02, False), ("beli", 12.30, False)]),
    (13.92, [("10 pieces", 12.58, True), ("satu", 13.34, False), ("pek", 13.66, True)]),
    (15.18, [("Kita", 14.10, False), ("tengok", 14.40, False), ("kat dalam", 14.74, False)]),
    (15.92, [("Getah", 15.24, True), ("dia", 15.68, False)]),
    (16.62, [("sangat", 15.96, True), ("kuat", 16.32, True)]),
    (17.04, [("Tengok", 16.66, False), ("tu", 16.94, False)]),
    (18.24, [("Tikus", 17.12, False), ("dia", 17.60, False), ("lalu", 17.84, False)]),
    (19.34, [("confirm", 18.30, False), ("akan", 18.70, False), ("melekat", 18.96, True)]),
    (19.78, [("kat", 19.36, False), ("sini", 19.54, False)]),
    (20.88, [("Tengok", 19.86, False), ("ni", 20.40, False)]),
    (21.54, [("aku", 20.92, False), ("nak", 21.10, False), ("letak", 21.28, False)]),
    (22.88, [("bawah", 21.54, False), ("dapur", 21.84, True), ("rumah", 22.32, False), ("aku", 22.58, False)]),
    (24.26, [("Ataupun", 22.94, False), ("lepas", 23.62, False), ("ni", 23.98, False)]),
    (25.34, [("yang", 24.32, False), ("banyak", 24.50, False), ("lagi", 24.86, False), ("ni", 25.08, False)]),
    (25.92, [("aku", 25.36, False), ("nak", 25.46, False), ("letak", 25.58, False)]),
    (26.60, [("kat", 25.94, False), ("luar", 26.10, True), ("rumah", 26.28, True)]),
    (27.36, [("Berminat", 26.66, False), ("dengan", 27.10, False)]),
    (28.50, [("pelekat", 27.40, True), ("tikus", 27.92, True), ("ni", 28.32, False)]),
    (29.97, [("dapatkan", 28.56, False), ("di beg", 29.04, True), ("kuning", 29.30, True)]),
]
HOOK = dict(end=7.94, y=1185, title_color=(255, 255, 255), kicker="pelekat", title="tikus",
            options=[("Bawah dapur", "01"), ("Belakang almari", "02"), ("Bawah katil", "03")], select_at=[1.78, 4.28, 5.62])
SECTIONS = [
    (10.06, 13.94, "kelebihan", "1 / 3", "10 pieces satu pek"),
    (14.08, 19.78, "kelebihan", "2 / 3", "getah di dalam"),
    (19.84, 26.62, "kelebihan", "3 / 3", "dalam & luar rumah"),
]
STICKERS = [
    (8.92, 9.98, "laluan tikus ✓", 50, 260, 2.0),
    (10.80, 13.88, "sangat kuat ✓", 50, 260, 2.0),
    (12.58, 13.88, "10 pieces ✓", 80, 340, -1.5),
    (15.96, 19.72, "getah kuat ✓", 50, 260, 2.0),
    (18.30, 19.72, "melekat ✓", 80, 340, -1.5),
    (21.84, 26.60, "bawah dapur ✓", 50, 260, 2.0),
    (26.10, 26.60, "luar rumah ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=13.6, name="Pelekat Tikus", points=["sangat kuat", "10 pieces", "getah di dalam"], text_up=-560),
    dict(at=36.6, name="Pelekat Tikus", points=["getah kuat", "bawah dapur", "luar rumah"], text_up=-560),
]
CTA = dict(title="tikus", title_at=26.70, title_y=1270, title_color=(255, 255, 255), card_at=27.40, card_y=1460,
           card_label="Pelekat Tikus", name="Pelekat Tikus", tags="sangat kuat · 10 pieces",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
