# Test Pen – alat pengujian elektrik (Drive 1xbJuIEZTdCGWtVnNihLm0sv2Sq1GpIdd)
# Jenama "RUNNI" pada mesin putih di latar dikaburkan dahulu, kemudian raw_c.mp4 = RAW untuk build + cover:
#   ffmpeg -i raw.mp4 -fps_mode cfr -r 30 -c:v libx264 -crf 14 -pix_fmt yuv420p -c:a copy raw30.mp4
#   .venv-style1/bin/python -I styles/style-4/projects/test_pen_assets/blur_runni.py raw30.mp4 raw_b.mp4 check.jpg
#   .venv-style1/bin/python -I styles/style-4/projects/test_pen_assets/blur_beg.py raw_b.mp4 raw_c.mp4   (logo beg plastik)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.36, 2.06),    # "atau tes-, ataupun" → buang yang pertama (owner)
    (3.42, 3.90),    # "okay, tengok"
    (6.62, 7.86),    # "okay, tengok"
    (8.80, 9.76),    # "kalau tes-" gagap
    (28.76, 31.24),  # "di sini" pertama (diulang) – simpan yang terus ke "dia menyala"
    (35.55, 35.98),  # "okey"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.80
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 35.79
HEAD_Y = 110
LABEL_Y = 190         # pil DI BAWAH tajuk (kiri)
SHADE = True          # dinding kuning-hijau terang
G = lambda *p: list(p)
PHOTO = dict(at=36.8, crop=(180, 535, 720, 545))   # test pen menyala hijau
CAPTIONS = [
    (1.36, [("Alat", 0.02, False), ("pengujian", 0.46, False), ("elektrik", 0.92, True)]),
    (2.72, [("ataupun", 1.38, False), ("test", 1.95, True), ("pen", 2.36, True)]),
    (4.04, [("Aku", 2.86, False), ("letak", 2.98, False), ("kat sini", 3.32, False), ("saja", 3.70, False)]),
    (4.96, [("bagi", 4.08, False), ("yang", 4.28, False), ("luar", 4.38, True), ("saja", 4.66, False)]),
    (5.96, [("Dah", 5.02, False), ("menyala", 5.28, True)]),
    (7.04, [("Kalau", 6.04, False), ("test pen", 6.26, False), ("biasa", 6.66, True)]),
    (8.25, [("kita", 7.06, False), ("letak", 7.26, False), ("kat", 7.58, False), ("luar", 7.76, True)]),
    (8.98, [("dia", 8.30, False), ("tak", 8.40, False), ("menyala", 8.54, True)]),
    (9.92, [("Dia", 9.02, False), ("tak", 9.16, False), ("dapat", 9.36, False), ("nak", 9.58, False)]),
    (11.45, [("kesan", 9.94, False), ("arus", 10.50, True), ("elektrik", 10.78, True)]),
    (12.54, [("Ini", 11.62, False), ("jadinya", 12.00, False)]),
    (13.58, [("dia", 12.56, False), ("lebih", 12.78, False), ("selamat", 12.98, True)]),
    (14.48, [("Aku", 13.66, False), ("letak", 13.98, False), ("kat", 14.32, False)]),
    (16.25, [("kotak", 14.50, True), ("plug", 15.02, True), ("kat luar", 15.38, False), ("saja", 15.86, False)]),
    (17.92, [("Ini", 16.35, False), ("besi", 16.82, False), ("yang", 17.18, False), ("biasa", 17.36, True)]),
    (19.28, [("besi", 18.00, False), ("rak", 18.30, False), ("tingkat", 18.48, False), ("rumah aku", 18.82, False)]),
    (20.38, [("Tengok", 19.30, False), ("aku", 19.52, False), ("letak", 19.66, False), ("kat sini", 19.88, False)]),
    (21.55, [("dia", 20.44, False), ("tak", 20.66, False), ("menyala", 20.82, True)]),
    (22.66, [("Bermakna", 21.76, False), ("dalam", 22.14, False), ("ini", 22.44, False)]),
    (23.75, [("tak", 22.70, False), ("ada", 22.86, False), ("arus", 22.96, True), ("elektrik", 23.20, True)]),
    (25.30, [("Kat", 23.84, False), ("sini", 23.98, False), ("dia", 24.58, False), ("menyala", 24.66, True)]),
    (27.05, [("Tengok", 25.56, False), ("yang", 26.24, False), ("ini", 26.38, False), ("pun", 26.44, False), ("sama", 26.56, False)]),
    (27.70, [("aku", 27.30, False), ("letak", 27.38, False)]),
    (28.52, [("dia", 27.74, False), ("menyala", 28.00, True)]),
    (29.84, [("Bermakna", 28.52, False), ("dalam", 29.14, False), ("ini", 29.44, False)]),
    (30.80, [("ada", 29.84, False), ("arus", 30.14, True), ("elektrik", 30.38, True)]),
    (31.75, [("Lebih", 30.86, False), ("selamat", 31.24, True)]),
    (33.50, [("Pemegang", 31.80, False), ("lebih", 32.62, False), ("bergerigi", 32.98, True)]),
]
HOOK = dict(end=2.72, x=40, y=40, kicker="Alat pengujian elektrik", title="Test pen.", title_at=0.3,
            sub=[(G(("Letak di ", False), ("luar", True), (",", False)), 1.0), (G((" dah ", False), ("menyala", True), (".", False)), 1.5)])
LABELS = [
    (2.85, 5.00, "test pen ni"),
    (6.06, 11.45, "test pen biasa"),
    (11.65, 13.60, "lebih selamat"),
    (13.66, 16.20, "kotak plug"),
    (16.30, 21.60, "besi biasa"),
    (23.84, 27.70, "kat wayar"),
]
HEADLINES = [
    (2.85, 5.00, G(("Kat ", False), ("luar", True), (" saja.", False))),
    (5.04, 6.00, G(("Dah ", False), ("menyala", True), (" ✓", True))),
    (6.06, 8.26, G(("Test pen ", False), ("biasa?", True))),
    (8.30, 9.90, G(("Tak ", False), ("menyala", True), (" ✗", False))),
    (9.94, 11.50, G(("Tak kesan ", False), ("arus", True), (" ✗", False))),
    (21.76, 23.75, G(("Tiada ", False), ("arus.", True))),
    (24.58, 25.50, G(("Menyala", True), (" ✓", True))),
    (27.74, 28.54, G(("Dah ", False), ("menyala", True), (" ✓", True))),
]
PANELS = [
    dict(start=28.54, end=33.52, label="test pen ni", title=("Lebih", "selamat."),
         items=[(29.84, "01", "Ada arus? Menyala"), (31.00, "02", "Letak di luar saja"), (31.80, "03", "Pemegang bergerigi")]),
]
CTA = dict(at=33.52, y=1150, kicker="BERMINAT?", name=[G(("Test", False)), G(("Pen", True))],
           desc=G(("Letak di luar saja, ", False), ("dah menyala", True), (".", False)),
           button="Tekan beg kuning", button_at=33.66, photo_y=880)
COVERS = [
    dict(at=2.6, label="alat pengujian elektrik", kicker="Lebih selamat", name=[G(("Test", False)), G(("Pen", True))],
         points=["Letak di luar saja", "Pemegang bergerigi"]),
    dict(at=36.5, label="ada arus? menyala", kicker="Dah menyala!", name=[G(("Test", False)), G(("Pen", True))],
         points=["Letak di luar saja", "Pemegang bergerigi"]),
]
