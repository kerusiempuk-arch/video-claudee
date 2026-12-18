# Teko termos 2.5 liter (Drive 1BaYjGDTg8woWe2cwfo1hrerd6iv3Gzic). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.84, 2.08),    # bunyi pendek selepas "tumbler"
    (4.02, 4.26),    # bunyi pendek selepas "teko pula"
    (19.16, 21.72),  # "okay" + ulangan pertama "Ketahanan dia pun sangat lama"
    (7.43, 7.71),    # "haa/nah" sebelum "teko ni"
    (30.13, 30.27),  # "haa" sebelum "bawah ni"
    (39.36, 39.86),  # jeda selepas "sebabnya"
    (33.18, 35.01),  # bunyi tak jelas ("ha… ya… haa") sebelum "kalau letak"
    (35.86, 36.13),  # "haa"
    (37.30, 38.70),  # bunyi tak jelas sebelum "sebabnya"
]
SRC_END = 43.15
TAIL = 0.0
PUNCH_Y = 0.25

END = 32.74
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
SFX_WHOOSH = "drop"

CAPTIONS = [
    (0.88, [('Sebelum', 0.0, False), ('ni', 0.5, False)]),
    (1.62, [('tumbler', 0.9, True)]),
    (2.26, [('Sekarang', 1.64, False)]),
    (3.46, [('teko', 2.28, True), ('pula', 2.66, False)]),
    (3.94, [('Tumbler', 3.48, True)]),
    (4.8, [('pun', 3.96, False), ('besar', 4.56, True)]),
    (5.78, [('teko', 4.82, True), ('pun', 5.28, False)]),
    (6.14, [('besar', 5.8, True)]),
    (6.82, [('Teko', 6.16, False), ('ni', 6.58, False)]),
    (7.26, [('saiz', 6.84, False), ('dia', 7.08, False)]),
    (9.56, [('2.5', 7.28, True), ('liter', 8.8, True)]),
    (10.48, [('Spesialnya', 9.9, False)]),
    (11.3, [('kalau', 10.5, False), ('terbalik', 10.58, True)]),
    (12.0, [('ke', 11.1, False), ('apa', 11.22, False), ('semua', 11.32, False)]),
    (12.86, [('air', 12.02, False), ('dalam', 12.1, False), ('ni', 12.42, False)]),
    (13.70, [('dia', 12.88, False), ('tak', 12.98, True), ('tumpah', 13.14, True)]),
    (14.74, [('Nak', 13.72, False), ('tuang', 14.00, False)]),
    (15.18, [('kena', 14.76, False), ('tekan', 14.90, True)]),
    (15.54, [('kat', 15.20, False), ('sini', 15.38, False)]),
    (16.50, [('baru', 15.56, False), ('dia', 15.76, False), ('keluar', 15.94, False)]),
    (17.36, [('Ketahanan', 16.52, False), ('kita', 17.02, False), ('nak', 17.22, False)]),
    (18.02, [('simpan', 17.38, False), ('air', 17.76, False)]),
    (18.98, [('sangat', 18.04, True), ('lama', 18.44, True)]),
    (19.88, [('Kalau', 19.00, False), ('air', 19.16, False), ('panas', 19.36, True)]),
    (20.56, [('dia', 19.90, False), ('boleh', 20.06, False), ('tahan', 20.26, False)]),
    (21.74, [('sampai', 20.58, False), ('12', 20.90, True), ('jam', 21.18, True)]),
    (22.58, [('Kalau', 21.76, False), ('air', 21.98, False), ('sejuk', 22.14, True)]),
    (23.38, [('satu', 22.60, False), ('hari', 22.80, False)]),
    (24.40, [('24', 23.40, True), ('jam', 23.74, True)]),
    (25.20, [('Bawah', 24.42, False), ('ni', 24.76, False)]),
    (25.82, [('dia', 25.22, False), ('ada', 25.38, False), ('macam', 25.58, False)]),
    (27.10, [('roda', 25.84, True), ('macam', 26.24, False), ('tu', 26.50, False)]),
    (27.96, [('Kalau', 27.12, False), ('letak', 27.32, False), ('tengok', 27.66, False)]),
    (29.34, [('boleh', 27.98, False), ('berpusing', 28.16, True)]),
    (30.26, [('sebabnya', 29.36, False), ('dia', 29.88, False)]),
    (31.36, [('berpusing', 30.28, True), ('di', 30.86, False), ('bawah', 31.10, False)]),
    (32.08, [('Berminat?', 31.38, False)]),
    (32.73, [('klik', 32.10, False), ('beg', 32.26, True), ('kuning', 32.50, True)]),
]
HOOK = dict(end=6.14, y=100, kicker="bekas air paling", title="besar",
            options=[("Tumbler", "01"), ("Teko", "02")], select_at=[0.90, 2.28])
SECTIONS = [
    (6.14, 9.56, "kelebihan", "1 / 4", "saiz besar"),
    (9.56, 16.50, "kelebihan", "2 / 4", "tak tumpah"),
    (16.50, 24.40, "kelebihan", "3 / 4", "tahan lama"),
    (24.40, 31.36, "kelebihan", "4 / 4", "boleh berpusing"),
]
STICKERS = [  # (start, end, text, x, y, angle)
    (8.80, 9.50, "2.5 liter ✓", 50, 260, 2.0),
    (12.98, 16.42, "terbalik tak tumpah ✓", 50, 260, 2.0),
    (14.90, 16.42, "tekan baru keluar ✓", 80, 340, -1.5),
    (20.90, 24.32, "air panas 12 jam ✓", 50, 260, 2.0),
    (23.40, 24.32, "air sejuk 24 jam ✓", 80, 340, -1.5),
    (25.84, 31.32, "ada roda bawah ✓", 50, 260, 2.0),
    (28.16, 31.32, "boleh berpusing ✓", 80, 340, -1.5),
]
CIRCLES = []
COVERS = [
    dict(at=26.0, name="Teko 2.5L", points=["2.5 liter", "tak tumpah", "panas 12 jam"], text_up=-560),
    dict(at=37.5, name="Teko 2.5L", points=["ada roda", "boleh berpusing", "sejuk 24 jam"], text_up=-700),
]
PHOTOS = [  # gambar listing owner (teko_assets/, asal penuh dalam teko_assets/asal/)
    (6.16, 9.50, "teko_assets/1_teko_beige.jpg", 600, 770, 380, 3.0),        # "teko ni saiz dia 2.5 liter"
    (10.58, 13.68, "teko_assets/4_penutup_spring.jpg", 620, 770, 360, -3.0), # "terbalik … tak tumpah"
    (13.72, 16.40, "teko_assets/7_tuang_air.jpg", 540, 770, 480, 2.5),       # "nak tuang … baru dia keluar"
]
BIG_WORDS = []
CTA = dict(title="besar", title_at=31.36, title_y=840, card_at=31.52, card_y=1460,
           card_label="Teko 2.5L", name="Teko 2.5L", tags="tak tumpah · tahan 12 jam · berpusing",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
