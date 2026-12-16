# Jag air TYESO 2500 ml (Drive 1ssVpEm9ph2j8idM9TmLIGXkibn2vYOlL)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.60),    # "nah"
    (10.64, 11.90),  # "okey"
    (23.98, 25.85),  # "okey"
]
SRC_END = 35.20
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 29.81
HEAD_Y = 700
LABEL_Y = 46
PHOTO = dict(at=21.0, crop=(200, 820, 840, 640))
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.55, [("Tengok", 0.00, False)]),
    (2.20, [("siap", 0.58, False), ("boleh", 0.68, False), ("berpusing", 0.94, True)]),
    (3.25, [("Ini", 2.30, False), ("jag", 2.76, False), ("air", 2.90, True)]),
    (4.70, [("daripada", 3.26, False), ("TYESO", 3.76, True)]),
    (7.40, [("Saiz", 4.74, False), ("ni", 5.02, False), ("2500 ml", 6.04, True)]),
    (8.50, [("Ada", 7.48, False), ("pelbagai", 7.62, False), ("saiz", 8.02, True)]),
    (9.85, [("ada", 8.58, False), ("pelbagai", 8.76, False), ("warna", 9.18, True)]),
    (11.15, [("Ini", 9.92, False), ("lebih", 10.38, False), ("selamat", 10.54, True)]),
    (11.93, [("Kalau", 11.22, False), ("terbalik", 11.40, True)]),
    (12.95, [("dia", 11.94, False), ("tak", 12.12, False), ("tumpah", 12.26, True)]),
    (13.90, [("Air", 13.00, False), ("tak", 13.10, False), ("keluar", 13.30, True)]),
    (14.50, [("Sebab", 13.98, False), ("apa?", 14.24, False)]),
    (15.45, [("Kalau", 14.56, False), ("nak", 14.76, False), ("buka", 14.92, True)]),
    (16.95, [("baru", 15.96, False), ("air", 16.12, False), ("keluar", 16.32, True)]),
    (17.80, [("Lebih", 17.02, False), ("selamat", 17.24, True)]),
    (18.90, [("Rumah", 17.88, False), ("yang", 18.22, False), ("ada", 18.38, False)]),
    (19.85, [("anak-anak", 18.56, True), ("kecil", 18.92, False), ("tu", 19.42, False)]),
    (20.60, [("pakai", 19.92, False), ("ini", 20.14, False)]),
    (21.45, [("lebih", 20.66, False), ("sesuai", 20.82, True)]),
    (22.65, [("Ketahanan", 21.48, False), ("air", 22.12, False), ("panas", 22.30, True)]),
    (23.50, [("12", 22.72, True), ("jam", 22.96, False)]),
    (24.08, [("Kalau", 23.54, False), ("nak", 23.76, False), ("isi", 23.92, False)]),
    (24.65, [("air", 24.06, False), ("sejuk", 24.20, True)]),
    (25.55, [("24", 24.70, True), ("jam", 25.02, False)]),
]
HOOK = dict(end=4.65, x=40, y=620, kicker="Jag air · 2500 ml", title="TYESO.", title_at=0.30,
            sub=[(G(("Boleh ", False), ("berpusing", True), (".", False)), 0.68)])
LABELS = [  # (mula, tamat, teks)
    (4.74, 9.85, "jag air ni"),
    (9.92, 17.80, "lebih selamat"),
    (17.88, 21.45, "sesuai untuk"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.74, 7.44, G(("Saiz ", False), ("2500 ml.", True))),
    (7.48, 8.54, G(("Pelbagai ", False), ("saiz", True), (" ✓", False))),
    (8.58, 9.88, G(("Pelbagai ", False), ("warna", True), (" ✓", False))),
    (9.92, 11.18, G(("Lebih ", False), ("selamat.", True))),
    (11.22, 11.92, G(("Kalau ", False), ("terbalik?", True))),
    (11.94, 12.96, G(("Tak ", False), ("tumpah", True), (" ✓", False))),
    (13.00, 13.94, G(("Air tak ", False), ("keluar", True), (" ✓", False))),
    (13.98, 14.52, G(("Sebab ", False), ("apa?", True))),
    (14.56, 16.98, G(("Buka, ", False), ("baru keluar.", True))),
    (17.02, 17.84, G(("Lebih ", False), ("selamat.", True))),
    (18.56, 21.45, G(("Anak ", False), ("kecil", True), (" ✓", False))),
]
PANELS = [
    dict(start=21.48, end=25.62, label="ketahanan", title=("Tahan", "lama."),
         items=[(22.30, "01", G(("Air panas ", False), ("12 jam", True))),
                (24.20, "02", G(("Air sejuk ", False), ("24 jam", True))),
                (24.70, "03", G(("Saiz ", False), ("2500 ml", True)))]),
]
CTA = dict(at=25.64, y=1150, kicker="LEBIH SELAMAT", name=[G(("Jag Air", False)), G(("TYESO", True))],
           desc=G(("2500 ml. ", False), ("Panas 12 jam", True), (" · sejuk 24 jam.", False)), button="Tekan beg kuning", button_at=26.20)
COVERS = [  # at = masa video ASAL
    dict(at=21.0, y=560, label="jag air", kicker="2500 ml · lebih selamat", name=[G(("Jag Air", False)), G(("TYESO", True))],
         points=[G(("Panas ", False), ("12 jam", True), (" · sejuk ", False), ("24 jam", True))]),
    dict(at=14.0, y=560, label="lebih selamat", kicker="Terbalik tak tumpah", name=[G(("Jag Air", False)), G(("TYESO", True))],
         points=[G(("Tak ", False), ("tumpah", True)), G(("Pelbagai ", False), ("saiz & warna", True))]),
]
