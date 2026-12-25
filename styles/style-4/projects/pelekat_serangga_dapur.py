# Pelekat Serangga, dapur (Drive 1IKKcPquDm5DBD5xygoKPxpdgA2hkueRy)
# RAW = raw_b.mp4: bungkusan jenama lain di rak belakang (7.6–22.8 s) dikaburkan: projects/pelekat_serangga_dapur_blur.py; cover guna raw_b + eq=gamma=1.25:saturation=1.05
REMOVE = [
    (0.0, 1.95),     # "okay ni"
    (3.22, 5.93),    # "okay", "aa… yang suka bercucuk" (ambilan terputus) – simpan "yang suka bercucuk tanam"
    (17.52, 18.16),  # "haa"/okay sebelum "kiri kanan"
    (20.42, 20.72),  # bunyi plastik
    (22.30, 23.84),  # "okay"
    (31.72, 32.44),  # "okay"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
SRC_END = 38.56
PUNCH_Y = 0.25
END = 29.54
HEAD_Y = 930          # kepala naik turun dekat atas → tajuk di dada
LABEL_Y = 1025         # pil di bawah tajuk (jangan kena rambut)
CAPTION_Y = 1700      # bawah produk
CAPTION_PILL = True   # produk kuning cerah
SHADE = True          # baju cerah di belakang tajuk
CTA_DARK = True
PHOTO = dict(at=33.6, crop=(0, 650, 1080, 820))
G = lambda *p: list(p)
CAPTIONS = [
    (1.22, [("Pelekat", 0.00, False), ("serangga.", 0.52, True)]),
    (2.30, [("Yang", 1.24, False), ("suka", 1.50, False), ("bercucuk", 1.86, True)]),
    (3.04, [("tanam,", 2.32, True)]),
    (4.12, [("tanam", 3.22, False), ("bunga", 3.58, True), ("ke,", 4.02, False)]),
    (5.24, [("tanam", 4.18, False), ("sayur", 4.46, True), ("ke,", 4.98, False)]),
    (6.86, [("ataupun", 5.38, False), ("pokok", 5.64, False), ("buah-buahan.", 5.98, True)]),
    (7.78, [("Lekat", 7.14, True), ("benda", 7.42, False), ("ni", 7.64, False)]),
    (8.64, [("kat", 7.80, False), ("dahan", 7.98, True), ("pokok", 8.28, False)]),
    (10.12, [("ataupun", 8.66, False), ("kat", 8.92, False), ("ranting", 9.12, True), ("pokok.", 9.44, False)]),
    (11.44, [("Serangga", 10.26, True), ("dia", 10.70, False), ("akan", 10.84, False), ("datang,", 11.00, False)]),
    (12.46, [("dia", 11.50, False), ("akan", 11.64, False), ("melekat.", 11.82, True)]),
    (13.66, [("Kiri", 12.56, False), ("kanan,", 13.08, False)]),
    (14.70, [("depan", 13.80, True), ("belakang", 14.02, True)]),
    (16.12, [("dia", 14.95, False), ("ada", 15.24, False), ("gam", 15.60, True), ("dia.", 15.88, False)]),
    (17.14, [("Siap", 16.18, False), ("dia", 16.40, False), ("bagi", 16.58, False)]),
    (18.56, [("tali", 17.22, True), ("dia", 17.66, False), ("lagi", 17.74, False), ("kat", 17.92, False), ("dalam", 18.12, False), ("ni", 18.38, False)]),
    (19.80, [("untuk", 18.58, False), ("kita", 18.80, False), ("nak", 19.00, False), ("gantung.", 19.16, True)]),
    (21.30, [("Dia", 20.20, False), ("ada", 20.36, False), ("lubang", 20.52, True), ("dia,", 21.02, False)]),
    (22.60, [("kita", 21.44, False), ("gantung", 21.68, True), ("saja.", 22.22, False)]),
    (23.64, [("Dia", 23.00, False), ("senang.", 23.14, True)]),
    (24.88, [("Tanpa", 23.72, False), ("bahan", 24.04, False), ("kimia,", 24.24, True)]),
    (26.26, [("tanpa", 25.00, False), ("racun", 25.22, True), ("berbahaya.", 25.58, False)]),
]
HOOK = dict(end=3.10, x=540, y=70, kicker="Suka bercucuk tanam?", title="Pelekat.", title_at=0.0,
            sub=[(G(("Untuk ", False), ("serangga", True)), 0.52),
                 (G((" di ", False), ("pokok", True)), 1.86)])
LABELS = [
    (3.22, 6.90, "sesuai untuk"),
    (7.14, 10.14, "cara guna"),
    (12.56, 16.12, "gam dia"),
    (17.22, 22.60, "siap tali"),
]
HEADLINES = [
    (3.22, 4.12, G(("Pokok ", False), ("bunga", True), (" ✓", False))),
    (4.18, 5.30, G(("Pokok ", False), ("sayur", True), (" ✓", False))),
    (5.38, 6.90, G(("Pokok ", False), ("buah", True), (" ✓", False))),
    (7.80, 8.62, G(("Dahan ", False), ("pokok", True), (" ✓", False))),
    (8.66, 10.14, G(("Ranting ", False), ("pokok", True), (" ✓", False))),
    (10.26, 11.44, G(("Serangga ", False), ("datang", True))),
    (11.50, 12.48, G(("Terus ", False), ("melekat.", True))),
    (12.56, 13.72, G(("Kiri & ", False), ("kanan", True))),
    (13.78, 14.90, G(("Depan & ", False), ("belakang", True))),
    (14.95, 16.14, G(("Semua ada ", False), ("gam.", True))),
    (17.22, 18.54, G(("Siap ", False), ("tali.", True))),
    (18.58, 19.90, G(("Untuk ", False), ("gantung.", True))),
    (20.20, 21.36, G(("Ada ", False), ("lubang.", True))),
    (21.42, 22.62, G(("Gantung ", False), ("saja.", True))),
]
PANELS = [
    dict(start=22.92, end=26.36, label="pelekat serangga", title=("Memang", "senang."),
         items=[(23.72, "01", G(("Tanpa bahan ", False), ("kimia", True))),
                (25.00, "02", G(("Tanpa ", False), ("racun", True))),
                (25.60, "03", G(("Gam ", False), ("dua belah", True)))]),
]
CTA = dict(at=26.42, y=1150, kicker="TANPA RACUN", name=[G(("Pelekat", False)), G(("Serangga", True))],
           desc=G(("Gam depan & belakang. ", False), ("Siap tali", True), (".", False)),
           button="Tekan beg kuning", button_at=27.30, photo_y=640)
COVERS = [
    dict(at=34.05, y=1240, label="untuk pokok", kicker="Tanpa racun", name=[G(("Pelekat", False)), G(("Serangga", True))],
         points=[G(("Gam ", False), ("depan & belakang", True))]),
    dict(at=5.0, y=1240, label="bunga · sayur · buah", kicker="Gantung pada pokok", name=[G(("Pelekat", False)), G(("Serangga", True))],
         points=[G(("Tanpa bahan ", False), ("kimia", True))]),
]
