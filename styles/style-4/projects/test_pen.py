# Test Pen – alat pengujian elektrik (Drive 1xbJuIEZTdCGWtVnNihLm0sv2Sq1GpIdd)
# Jenama "RUNNI" pada mesin putih di latar dikaburkan dahulu, kemudian raw_c.mp4 = RAW untuk build + cover:
#   ffmpeg -i raw.mp4 -fps_mode cfr -r 30 -c:v libx264 -crf 14 -pix_fmt yuv420p -c:a copy raw30.mp4
#   .venv-style1/bin/python -I styles/style-4/projects/test_pen_assets/blur_runni.py raw30.mp4 raw_b.mp4 check.jpg
#   .venv-style1/bin/python -I styles/style-4/projects/test_pen_assets/blur_beg.py raw_b.mp4 raw_c.mp4   (logo beg plastik)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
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
END = 36.49
HEAD_Y = 110
LABEL_Y = 190         # pil DI BAWAH tajuk (kiri)
SHADE = True          # dinding kuning-hijau terang
G = lambda *p: list(p)
PHOTO = dict(at=36.8, crop=(180, 535, 720, 545))   # test pen menyala hijau
CAPTIONS = [
    (1.42, [("Alat", 0.02, False), ("pengujian", 0.46, False), ("elektrik", 0.92, True)]),
    (3.42, [("ataupun", 1.75, False), ("test", 2.58, True), ("pen", 3.06, True)]),
    (4.74, [("Aku", 3.56, False), ("letak", 3.68, False), ("kat sini", 4.02, False), ("saja", 4.40, False)]),
    (5.66, [("bagi", 4.78, False), ("yang", 4.98, False), ("luar", 5.08, True), ("saja", 5.36, False)]),
    (6.66, [("Dah", 5.72, False), ("menyala", 5.98, True)]),
    (7.74, [("Kalau", 6.74, False), ("test pen", 6.96, False), ("biasa", 7.36, True)]),
    (8.95, [("kita", 7.76, False), ("letak", 7.96, False), ("kat", 8.28, False), ("luar", 8.46, True)]),
    (9.68, [("dia", 9.00, False), ("tak", 9.10, False), ("menyala", 9.24, True)]),
    (10.62, [("Dia", 9.72, False), ("tak", 9.86, False), ("dapat", 10.06, False), ("nak", 10.28, False)]),
    (12.15, [("kesan", 10.64, False), ("arus", 11.20, True), ("elektrik", 11.48, True)]),
    (13.24, [("Ini", 12.32, False), ("jadinya", 12.70, False)]),
    (14.28, [("dia", 13.26, False), ("lebih", 13.48, False), ("selamat", 13.68, True)]),
    (15.18, [("Aku", 14.36, False), ("letak", 14.68, False), ("kat", 15.02, False)]),
    (16.95, [("kotak", 15.20, True), ("plug", 15.72, True), ("kat luar", 16.08, False), ("saja", 16.56, False)]),
    (18.62, [("Ini", 17.05, False), ("besi", 17.52, False), ("yang", 17.88, False), ("biasa", 18.06, True)]),
    (19.98, [("besi", 18.70, False), ("rak", 19.00, False), ("tingkat", 19.18, False), ("rumah aku", 19.52, False)]),
    (21.08, [("Tengok", 20.00, False), ("aku", 20.22, False), ("letak", 20.36, False), ("kat sini", 20.58, False)]),
    (22.25, [("dia", 21.14, False), ("tak", 21.36, False), ("menyala", 21.52, True)]),
    (23.36, [("Bermakna", 22.46, False), ("dalam", 22.84, False), ("ini", 23.14, False)]),
    (24.45, [("tak", 23.40, False), ("ada", 23.56, False), ("arus", 23.66, True), ("elektrik", 23.90, True)]),
    (26.00, [("Kat", 24.54, False), ("sini", 24.68, False), ("dia", 25.28, False), ("menyala", 25.36, True)]),
    (27.75, [("Tengok", 26.26, False), ("yang", 26.94, False), ("ini", 27.08, False), ("pun", 27.14, False), ("sama", 27.26, False)]),
    (28.40, [("aku", 28.00, False), ("letak", 28.08, False)]),
    (29.22, [("dia", 28.44, False), ("menyala", 28.70, True)]),
    (30.54, [("Bermakna", 29.22, False), ("dalam", 29.84, False), ("ini", 30.14, False)]),
    (31.50, [("ada", 30.54, False), ("arus", 30.84, True), ("elektrik", 31.08, True)]),
    (32.45, [("Lebih", 31.56, False), ("selamat", 31.94, True)]),
    (34.20, [("Pemegang", 32.50, False), ("lebih", 33.32, False), ("bergerigi", 33.68, True)]),
]
HOOK = dict(end=3.4, x=40, y=40, kicker="Alat pengujian elektrik", title="Test pen.", title_at=0.3,
            sub=[(G(("Letak di ", False), ("luar", True), (",", False)), 1.0), (G((" dah ", False), ("menyala", True), (".", False)), 1.5)])
LABELS = [
    (3.55, 5.70, "test pen ni"),
    (6.76, 12.15, "test pen biasa"),
    (12.35, 14.30, "lebih selamat"),
    (14.36, 16.90, "kotak plug"),
    (17.00, 22.30, "besi biasa"),
    (24.54, 28.40, "kat wayar"),
]
HEADLINES = [
    (3.55, 5.70, G(("Kat ", False), ("luar", True), (" saja.", False))),
    (5.74, 6.70, G(("Dah ", False), ("menyala", True), (" ✓", True))),
    (6.76, 8.96, G(("Test pen ", False), ("biasa?", True))),
    (9.00, 10.60, G(("Tak ", False), ("menyala", True), (" ✗", False))),
    (10.64, 12.20, G(("Tak kesan ", False), ("arus", True), (" ✗", False))),
    (22.46, 24.45, G(("Tiada ", False), ("arus.", True))),
    (25.28, 26.20, G(("Menyala", True), (" ✓", True))),
    (28.44, 29.24, G(("Dah ", False), ("menyala", True), (" ✓", True))),
]
PANELS = [
    dict(start=29.24, end=34.22, label="test pen ni", title=("Lebih", "selamat."),
         items=[(30.54, "01", "Ada arus? Menyala"), (31.70, "02", "Letak di luar saja"), (32.50, "03", "Pemegang bergerigi")]),
]
CTA = dict(at=34.22, y=1150, kicker="BERMINAT?", name=[G(("Test", False)), G(("Pen", True))],
           desc=G(("Letak di luar saja, ", False), ("dah menyala", True), (".", False)),
           button="Tekan beg kuning", button_at=34.36, photo_y=880)
COVERS = [
    dict(at=2.6, label="alat pengujian elektrik", kicker="Lebih selamat", name=[G(("Test", False)), G(("Pen", True))],
         points=["Letak di luar saja", "Pemegang bergerigi"]),
    dict(at=36.5, label="ada arus? menyala", kicker="Dah menyala!", name=[G(("Test", False)), G(("Pen", True))],
         points=["Letak di luar saja", "Pemegang bergerigi"]),
]
