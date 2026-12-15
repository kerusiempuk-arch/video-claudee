# Drain sinki + filter, lama vs baru (Drive 1pAWufPthhJAfVOyEgPBtHRyQT9yDFFMJ) — Style 4
# Produk sama pernah diedit Style 3: styles/style-3/projects/drain_sinki.py, drain_double.py
REMOVE = [
    (0.00, 0.33),    # senyap awal
    (3.84, 4.30),    # "haa"
    (6.55, 7.30),    # "haa" dalam jeda
    (9.16, 9.84),    # "okay"
    (14.45, 16.38),  # "Di sini pun ada filter" ambilan pertama (simpan ambilan kedua)
    (17.62, 19.84),  # jeda + "Ini dia punya bul-" (tergantung)
    (27.38, 27.89),  # "okay" ("ha-" harga mula 27.94)
]
SRC_END = 31.75
TAIL = 1.5
PUNCH_Y = 0.25

END = 21.46
HEAD_Y = 165          # ada ruang atas kepala (shot lebar); semak shot dekat
LABEL_Y = 46
PHOTO = dict(at=21.0, crop=(0, 920, 1000, 750))   # drain + tabung jernih dipegang
G = lambda *p: list(p)
CAPTIONS = [  # "ya lama" & "pakai batang paip(?)" tak jelas → tiada kapsyen
    (1.86, [("Aku", 1.28, False), ("custom", 1.44, True)]),
    (2.60, [("sendiri", 1.86, False), ("saja", 2.22, False)]),
    (4.10, [("Buat", 3.52, False), ("sendiri", 3.62, True)]),
    (5.50, [("Ini", 4.36, False), ("yang", 4.68, False), ("baru", 4.98, True)]),
    (7.20, [("Ini", 5.80, False), ("lebih", 6.20, False), ("berkualiti", 6.40, True)]),
    (8.70, [("Siap", 7.48, False), ("ada", 7.62, False), ("filter", 7.82, True)]),
    (9.60, [("Di", 8.76, False), ("dalam", 8.86, False), ("ni", 9.16, False)]),
    (10.34, [("warna", 9.72, False), ("jernih", 9.86, True)]),
    (11.15, [("Dia", 10.36, False), ("one", 10.58, True), ("way", 10.82, True)]),
    (12.30, [("Sini", 11.24, False), ("pun", 11.42, False), ("ada", 11.56, False), ("filter", 11.74, True)]),
    (13.80, [("Dia", 12.36, False), ("ni", 12.54, False), ("anti", 12.88, False), ("odour", 13.16, True)]),
    (15.40, [("anti", 13.92, False), ("serangga", 14.58, True)]),
    (16.90, [("Binatang", 15.52, False), ("berbisa", 15.92, True), ("ke", 16.40, False)]),
    (17.95, [("dia", 17.02, False), ("tak", 17.14, False), ("dapat", 17.30, False), ("masuk", 17.48, True)]),
    (19.25, [("Harga", 18.00, False), ("sangat", 18.40, False), ("murah", 18.74, True)]),
]
HOOK = dict(end=3.95, x=40, y=110, kicker="Drain sinki", title="Lama.", title_at=0.3,
            sub=[(G(("Aku ", False), ("custom", True), (" sendiri.", False)), 1.44)])
LABELS = [  # (mula, tamat, teks)
    (4.36, 7.30, "drain baru"),
    (12.36, 17.95, "dia ni"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.36, 5.75, G(("Yang ", False), ("baru.", True))),
    (5.80, 7.35, G(("Lebih ", False), ("berkualiti.", True))),
    (12.36, 13.88, G(("Anti ", False), ("odour", True), (" ✓", False))),
    (13.92, 15.45, G(("Anti ", False), ("serangga", True), (" ✓", False))),
    (15.52, 16.98, G(("Binatang ", False), ("berbisa", True), (" ✗", False))),
    (17.02, 17.98, G(("Tak dapat ", False), ("masuk.", True))),
    (18.00, 19.28, G(("Sangat ", False), ("murah.", True))),
]
PANELS = [
    dict(start=7.40, end=12.32, label="dalam drain ni", title=("Siap ada", "filter."),
         items=[(7.82, "01", "Ada filter"), (9.72, "02", G(("Tabung ", False), ("jernih", True))), (10.58, "03", G(("One ", False), ("way", True)))]),
]
CTA = dict(at=19.30, y=1150, kicker="SIAP FILTER", name=[G(("Drain", False)), G(("Sinki", True))],
           desc=G(("Anti odour. ", False), ("Anti serangga", True), (".", False)), button="Tekan beg kuning", button_at=19.48)
COVERS = [  # at = masa ASAL
    dict(at=30.5, label="drain baru", kicker="Siap ada filter", name=[G(("Drain", False)), G(("Sinki", True))],
         points=[G(("Anti ", False), ("odour", True)), G(("Anti ", False), ("serangga", True))]),
    dict(at=12.5, label="dalam drain ni", kicker="Tabung jernih · one way", name=[G(("Drain", False)), G(("Sinki", True))],
         points=[G(("Siap ada ", False), ("filter", True))]),
]
