# Teko termos 2.5 liter (Drive 1BaYjGDTg8woWe2cwfo1hrerd6iv3Gzic). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.84, 2.08),    # bunyi pendek selepas "tumbler"
    (4.02, 4.26),    # bunyi pendek selepas "teko pula"
    (19.16, 21.72),  # "okay" + ulangan pertama "Ketahanan dia pun sangat lama"
    (7.43, 7.71),    # "haa/nah" sebelum "teko ni"
    (15.43, 15.55),  # "haa" sebelum "nak tuang"
    (30.13, 30.27),  # "haa" sebelum "bawah ni"
    (39.36, 39.86),  # jeda selepas "sebabnya"
    (33.18, 35.01),  # bunyi tak jelas ("ha… ya… haa") sebelum "kalau letak"
    (35.86, 36.13),  # "haa"
    (37.30, 38.70),  # bunyi tak jelas sebelum "sebabnya"
]
SRC_END = 43.15
TAIL = 0.0
PUNCH_Y = 0.25

END = 32.61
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
    (13.42, [('dia', 12.88, False), ('tak', 12.98, True), ('tumpah', 13.14, True)]),
    (14.62, [('Nak', 13.44, False), ('tuang', 13.88, False)]),
    (15.06, [('kena', 14.64, False), ('tekan', 14.78, True)]),
    (15.42, [('kat', 15.08, False), ('sini', 15.26, False)]),
    (16.38, [('baru', 15.44, False), ('dia', 15.64, False), ('keluar', 15.82, False)]),
    (17.24, [('Ketahanan', 16.4, False), ('kita', 16.9, False), ('nak', 17.1, False)]),
    (17.9, [('simpan', 17.26, False), ('air', 17.64, False)]),
    (18.86, [('sangat', 17.92, True), ('lama', 18.32, True)]),
    (19.76, [('Kalau', 18.88, False), ('air', 19.04, False), ('panas', 19.24, True)]),
    (20.44, [('dia', 19.78, False), ('boleh', 19.94, False), ('tahan', 20.14, False)]),
    (21.62, [('sampai', 20.46, False), ('12', 20.78, True), ('jam', 21.06, True)]),
    (22.46, [('Kalau', 21.64, False), ('air', 21.86, False), ('sejuk', 22.02, True)]),
    (23.26, [('satu', 22.48, False), ('hari', 22.68, False)]),
    (24.28, [('24', 23.28, True), ('jam', 23.62, True)]),
    (25.08, [('Bawah', 24.3, False), ('ni', 24.64, False)]),
    (25.7, [('dia', 25.1, False), ('ada', 25.26, False), ('macam', 25.46, False)]),
    (26.98, [('roda', 25.72, True), ('macam', 26.12, False), ('tu', 26.38, False)]),
    (27.84, [('Kalau', 27.0, False), ('letak', 27.2, False), ('tengok', 27.54, False)]),
    (29.22, [('boleh', 27.86, False), ('berpusing', 28.04, True)]),
    (30.14, [('sebabnya', 29.24, False), ('dia', 29.76, False)]),
    (31.24, [('berpusing', 30.16, True), ('di', 30.74, False), ('bawah', 30.98, False)]),
    (31.96, [('Berminat?', 31.26, False)]),
    (32.61, [('klik', 31.98, False), ('beg', 32.14, True), ('kuning', 32.38, True)]),
]
HOOK = dict(end=6.14, y=100, kicker="bekas air paling", title="besar",
            options=[("Tumbler", "01"), ("Teko", "02")], select_at=[0.90, 2.28])
SECTIONS = [
    (6.14, 9.56, "kelebihan", "1 / 4", "saiz besar"),
    (9.56, 16.38, "kelebihan", "2 / 4", "tak tumpah"),
    (16.38, 24.28, "kelebihan", "3 / 4", "tahan lama"),
    (24.28, 31.24, "kelebihan", "4 / 4", "boleh berpusing"),
]
STICKERS = [  # (start, end, text, x, y, angle)
    (8.80, 9.50, "2.5 liter ✓", 50, 260, 2.0),
    (12.98, 16.30, "terbalik tak tumpah ✓", 50, 260, 2.0),
    (14.78, 16.30, "tekan baru keluar ✓", 80, 340, -1.5),
    (20.78, 24.20, "air panas 12 jam ✓", 50, 260, 2.0),
    (23.28, 24.20, "air sejuk 24 jam ✓", 80, 340, -1.5),
    (25.72, 31.20, "ada roda bawah ✓", 50, 260, 2.0),
    (28.04, 31.20, "boleh berpusing ✓", 80, 340, -1.5),
]
CIRCLES = []
COVERS = []
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="besar", title_at=31.24, title_y=840, card_at=31.40, card_y=1460,
           card_label="Teko 2.5L", name="Teko 2.5L", tags="tak tumpah · tahan 12 jam · berpusing",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
