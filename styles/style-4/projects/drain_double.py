# Drain sinki double bowl (Drive 17vLNkQ02nU5xi32ElTVRWqOEcY0m0MTI) — Style 4
# (produk sama pernah diedit: styles/style-3/projects/drain_double.py, video lain)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.05, 9.58),    # "okey, baiklah" + ambilan pertama "Bahagian bowl dia ni anti odour, anti bau" (diulang lengkap 9.64)
    (16.90, 17.82),  # "Baiklah"
    (27.62, 28.25),  # "okey"
    (32.10, 33.72),  # "okey, haa"
    (35.86, 36.36),  # "haa" ("jadinya" mula 36.36 – semak RMS)
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 28.57
HEAD_Y = 80           # duduk bersila, kepala dekat atas + punch-in → tiada pil label
LABEL_Y = 46
PHOTO = dict(at=1.0, crop=(0, 640, 1080, 810))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.00, [("Drain", 0.00, False), ("sinki", 0.68, True)]),
    (1.90, [("double", 1.08, False), ("bowl", 1.42, True)]),
    (3.05, [("Satu,", 2.04, False), ("dua", 2.62, True)]),
    (4.45, [("Bahagian", 3.46, False), ("bowl", 3.74, True), ("dia", 3.96, False)]),
    (5.10, [("anti", 4.48, False), ("odour", 4.74, True)]),
    (6.05, [("anti", 5.14, False), ("serangga", 5.38, True)]),
    (7.00, [("Bau", 6.14, True), ("daripada", 6.26, False), ("luar", 6.56, False)]),
    (8.26, [("serangga", 7.04, True), ("daripada", 7.56, False), ("luar", 7.90, False)]),
    (8.90, [("tak", 8.28, False), ("masuk", 8.40, True), ("ke", 8.70, False)]),
    (9.95, [("ruangan", 8.92, False), ("dapur", 9.16, True), ("kita", 9.56, False)]),
    (10.98, [("Bawah", 9.98, False), ("ni", 10.36, False), ("ada", 10.52, False)]),
    (12.10, [("bowl", 11.00, True), ("satu", 11.40, False), ("lagi", 11.62, False)]),
    (12.85, [("warna", 12.16, False), ("jernih", 12.40, True)]),
    # "Ada fitur kat sini" (12.88–13.92) – perkataan tak jelas, tiada kapsyen
    (14.60, [("Senang", 14.12, True)]),
    (15.60, [("Ada", 14.62, False), ("kelodak", 14.80, True), ("ke", 15.28, False)]),
    (16.42, [("tersumbat", 15.64, True), ("ke", 16.14, False)]),
    (17.32, [("Kita", 16.46, False), ("buka", 16.62, True), ("sahaja", 17.02, False)]),
    (18.28, [("dan", 17.34, False), ("kita", 17.50, False), ("cuci", 17.74, True)]),
    (18.80, [("Boleh", 18.32, False), ("laras", 18.48, True)]),
    (19.40, [("nak", 18.82, False), ("panjang", 19.04, True)]),
    (20.18, [("nak", 19.42, False), ("pendek", 19.56, True)]),
    (21.50, [("Ini", 20.22, False), ("fleksibel", 20.88, True)]),
    (22.28, [("Yang", 21.58, False), ("lama", 21.66, True)]),
    (23.20, [("aku", 22.30, False), ("custom", 22.46, True), ("sendiri", 22.82, False)]),
    (23.78, [("sahaja", 23.22, False)]),
    (24.28, [("Jadinya", 23.82, False), ("aku", 24.06, False), ("nak", 24.20, False)]),
    (25.04, [("tukar", 24.30, True), ("yang", 24.66, False), ("lama", 24.80, False)]),
    (25.52, [("ni", 25.06, False), ("kepada", 25.28, False)]),
    (25.90, [("yang", 25.54, False), ("baru", 25.80, True)]),
]
HOOK = dict(end=3.30, x=40, y=30, kicker="Drain sinki", title="Double bowl.", title_at=0.30,
            sub=[(G(("Satu, ", False)), 2.04), (G(("dua.", True)), 2.62)])
LABELS = []
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.48, 5.12, G(("Anti ", False), ("bau", True), (" ✓", False))),
    (5.14, 6.10, G(("Anti ", False), ("serangga", True), (" ✓", False))),
    (6.14, 7.00, G(("Bau ", True), ("luar", False), (" ✗", False))),
    (7.04, 8.26, G(("Serangga", True), (" ✗", False))),
    (8.28, 9.95, G(("Tak ", False), ("masuk.", True))),
    (14.62, 15.60, G(("Ada ", False), ("kelodak?", True))),
    (15.64, 16.42, G(("Tersumbat?", True),)),
    (16.46, 18.28, G(("Buka & ", False), ("cuci.", True))),
    (18.32, 18.80, G(("Boleh ", False), ("laras.", True))),
    (18.82, 19.40, G(("Panjang", True), (" ✓", False))),
    (19.42, 20.18, G(("Pendek", True), (" ✓", False))),
    (20.22, 21.52, G(("Fleksibel.", True),)),
    (21.58, 23.78, G(("Yang ", False), ("lama", True), (" ✗", False))),
    (23.82, 25.90, G(("Tukar ", False), ("baru.", True))),
]
PANELS = [
    dict(start=9.98, end=14.60, label="bahagian bawah", title=("Warna", "jernih."),
         items=[(10.52, "01", "Bowl kedua"), (12.16, "02", G(("Warna ", False), ("jernih", True))), (14.12, "03", "Senang")]),
]
CTA = dict(at=25.90, y=1150, kicker="ANTI BAU · ANTI SERANGGA", name=[G(("Drain Sinki", False)), G(("Double Bowl", True))],
           desc=G(("Bowl jernih. ", False), ("Boleh laras", True), (".", False)),
           button="Tekan beg kuning", button_at=26.30)
COVERS = [  # at = masa video ASAL
    dict(at=1.0, label="double bowl", kicker="Anti bau · anti serangga", name=[G(("Drain Sinki", False)), G(("Double Bowl", True))],
         points=[G(("Bowl ", False), ("jernih", True)), G(("Boleh ", False), ("laras", True))]),
    dict(at=21.8, label="senang cuci", kicker="Buka & cuci", name=[G(("Drain Sinki", False)), G(("Double Bowl", True))],
         points=[G(("Bowl ", False), ("warna jernih", True)), G(("Panjang · ", False), ("pendek", True))]),
]
