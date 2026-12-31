# Pelekat Tikus v2 (Drive 1LMbMLTu0pxWx5GlSI3GkjIFLDTycj6eH) — duduk di tepi sawah; bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.14),    # "aaa ni" sebelum "pelekat tikus"
    (2.16, 4.08),    # "nak tangkap memang susah" – ulangan, simpan "tikus memang susah ditangkap"
    (6.62, 7.69),    # "okey" selepas "ditangkap" + "aa" sebelum "kita"
    (15.50, 15.78),  # "aa" sebelum "mana-mana"
    (18.30, 19.30),  # "getah" pertama (ulangan)
    (22.15, 24.64),  # senyap + "aaa ni" + "aa" sebelum "memang sangat kuat"
    (25.70, 26.30),  # "okey" selepas "kuat"
    (28.26, 28.95),  # "okey" sebelum "berminat"
]
SRC_END = 32.88
TAIL = 0.45
PUNCH_Y = 0.05

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 22.03
CAPTION_Y = 780
CAPTION_Y_RANGES = [(0.0, 2.19, 900), (2.19, 3.30, 1240), (3.30, 5.1, 900), (5.1, 9.40, 1130)]   # hook: bawah tajuk, atas produk; kamera naik, muka turun (dagu ~y 950) -> kapsyen di bawah dagu, atas produk
CARD_Y = 1450
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju oren
BRIGHTEN = {"exposure": 0.1, "shadows": 0.3, "blacks": 0.05}   # langit terang, muka agak gelap

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.04, [("Pelekat", 0.04, True), ("tikus", 0.48, True)]),
    (2.18, [("Tikus", 1.12, False), ("memang", 1.64, False)]),
    (3.26, [("susah", 2.20, True), ("ditangkap", 2.64, True)]),
    (4.02, [("Kita", 3.36, False), ("letak", 3.50, False), ("di", 3.88, False)]),
    (5.02, [("laluan", 4.04, True), ("dia", 4.48, False)]),
    (6.12, [("Jika", 5.16, False), ("dia", 5.42, False), ("datang", 5.66, False)]),
    (6.98, [("dia", 6.18, False), ("melekat", 6.24, True), ("benda ni", 6.64, False)]),
    (8.28, [("Letak", 7.02, False), ("bawah", 7.36, False), ("katil", 7.72, True), ("boleh", 7.98, False)]),
    (9.40, [("tepi", 8.40, False), ("rumah", 8.68, True), ("boleh", 9.00, False)]),
    (10.56, [("bawah", 9.46, False), ("dapur", 9.74, True), ("boleh", 10.20, False)]),
    (11.36, [("Mana-mana", 10.64, True), ("tempat", 11.04, False)]),
    (12.24, [("yang", 11.38, False), ("kita", 11.50, False), ("jangka", 11.72, False)]),
    (13.14, [("laluan", 12.28, True), ("tikus", 12.60, True)]),
    (13.92, [("Getah", 13.22, True), ("dia", 13.58, False)]),
    (14.68, [("sangat", 13.94, True), ("kuat", 14.34, True)]),
    (15.60, [("Tengok", 14.72, False), ("aku", 14.90, False), ("buka", 15.14, False)]),
    (16.74, [("Memang", 15.66, False), ("sangat", 15.98, True), ("kuat", 16.30, True)]),
    (17.54, [("Tikus", 16.80, False), ("akan", 17.24, False)]),
    (18.44, [("melekat", 17.56, True), ("di sini", 18.00, False)]),
    (19.48, [("Berminat", 18.56, False), ("dengan", 19.02, False)]),
    (20.62, [("pelekat", 19.52, True), ("tikus", 19.94, True), ("ni", 20.36, False)]),
    (22.03, [("dapatkan", 20.66, False), ("di beg", 21.08, True), ("kuning", 21.28, True)]),
]
HOOK = dict(end=3.28, y=630, title_color=(255, 255, 255), kicker="pelekat", title="tikus",
            options=[("Pelekat tikus", "01"), ("Susah ditangkap", "02")], select_at=[0.48, 2.20])
SECTIONS = [
    (7.02, 13.14, "kelebihan", "1 / 2", "letak di mana-mana laluan"),
    (13.20, 18.46, "kelebihan", "2 / 2", "getah sangat kuat"),
]
STICKERS = [
    (4.04, 5.10, "laluan tikus ✓", 50, 260, 2.0),
    (5.66, 6.98, "tikus datang", 660, 260, 2.0),
    (6.24, 6.98, "melekat ✓", 720, 340, -1.5),
    # muka kiri/tengah semasa 1/2 -> sticker kanan
    (7.72, 13.10, "bawah katil ✓", 690, 260, 2.0),
    (8.68, 13.10, "tepi rumah ✓", 720, 340, -1.5),
    (9.74, 13.10, "bawah dapur ✓", 690, 420, 1.5),
    (14.00, 15.55, "getah kuat ✓", 50, 260, 2.0),
    (17.56, 18.42, "melekat ✓", 720, 260, 2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=1.6, name="Pelekat Tikus", points=["getah kuat", "bawah katil", "bawah dapur"], text_up=-620),
    dict(at=26.7, name="Pelekat Tikus", points=["getah sangat kuat", "letak di laluan"], text_up=60),
]
CTA = dict(title="kuat", title_at=19.52, title_y=200, card_at=19.94, card_y=1460,
           card_label="Pelekat Tikus", name="Pelekat Tikus", tags="getah kuat · laluan tikus",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
