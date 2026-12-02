# Pengecas telefon 120W + kabel Type-C (Drive 1bj6Rym_ZrhHNnypU2YkHptiAT7RpVesN)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.95),    # "aa"
    (13.90, 20.00),  # gumam "ini, ini, super, ini, ini" + "ya"
    (21.40, 22.22),  # bunyi pendek antara ayat
    (28.92, 29.98),  # "ok"
]
TAIL = 1.0
PUNCH_Y = 0.05      # kepala tinggi dlm frame → punch dari atas supaya tajuk tak tutup muka

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 29.14
HEAD_Y = 150
LABEL_Y = 46
PHOTO = dict(at=38.0, crop=(240, 900, 540, 330))   # pengecas + kabel di tangan
G = lambda *p: list(p)
F, T = False, True
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.82, [("Masalah", 0.00, F), ("pengecas", 0.34, T)]),
    (1.80, [("telefon", 0.82, T), ("ni", 1.30, F)]),
    (3.10, [("memang", 1.84, F), ("kerap", 2.00, T), ("terjadi", 2.24, F)]),
    (4.10, [("Pergi", 3.26, F), ("kedai", 3.40, T)]),
    (5.60, [("beli", 4.14, F), ("tengok", 4.84, F), ("tulis", 5.04, F)]),
    (6.80, [("fast", 5.76, T), ("charging", 5.80, T), ("lah", 6.18, F)]),
    (8.20, [("super", 6.98, T), ("charging", 7.26, T), ("lah", 7.72, F)]),
    (9.10, [("macam-macam", 8.24, F)]),
    (10.50, [("Tapi", 9.20, F), ("balik", 9.52, F), ("rumah", 9.80, T)]),
    (11.66, [("charge", 10.60, F), ("telefon", 10.70, F)]),
    (12.55, [("tetap", 11.24, F), ("lambat", 11.68, T), ("juga", 12.06, F)]),
    (14.05, [("Memang", 12.62, F), ("sangat", 12.84, F), ("berkualiti", 13.08, T)]),
    (15.90, [("Dia", 14.12, F), ("120", 14.46, T), ("watt", 15.16, T)]),
    (16.95, [("Ini", 16.10, F), ("bahagian", 16.18, F)]),
    (17.85, [("nak", 16.78, F), ("cucuk", 16.98, T), ("lubang", 17.32, F)]),
    (18.50, [("Bahagian", 17.90, F), ("pin", 18.14, T)]),
    (19.38, [("dia", 18.54, F), ("boleh", 18.64, F), ("buka", 18.82, T)]),
    (20.20, [("dia", 19.42, F), ("boleh", 19.52, F), ("tutup", 19.70, T)]),
    (21.10, [("Sekali", 20.22, F), ("dengan", 20.56, F)]),
    (22.00, [("kabel", 21.12, T), ("lagi", 21.58, F), ("dia", 21.82, F)]),
    (23.38, [("bagi", 22.00, F), ("Type-C", 22.72, T)]),
    (24.50, [("Ada", 23.42, F), ("pelbagai", 23.60, F), ("jenis", 24.04, T)]),
    (25.50, [("pelbagai", 24.54, F), ("saiz", 24.98, T)]),
]
HOOK = dict(end=3.20, x=40, y=110, kicker="Masalah pengecas telefon", title="lambat.", title_at=0.30,
            sub=[(G(("Memang ", F), ("kerap", T), (" terjadi.", F)), 1.84)])
LABELS = [  # (mula, tamat, teks)
    (3.26, 9.15, "kat kedai"),
    (9.20, 12.45, "balik rumah"),
    (12.62, 14.10, "pengecas ni"),
    (20.22, 25.50, "sekali dapat"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.76, 6.95, G(("Fast ", F), ("charging", T))),
    (6.98, 8.20, G(("Super ", F), ("charging", T))),
    (8.24, 9.15, G(("Macam-", F), ("macam.", T))),
    (10.70, 12.50, G(("Tetap ", F), ("lambat.", T))),
    (12.62, 14.10, G(("Sangat ", F), ("berkualiti.", T))),
    (21.12, 23.38, G(("+ Kabel ", F), ("Type-C", T))),
    (23.42, 24.50, G(("Pelbagai ", F), ("jenis", T))),
    (24.54, 25.50, G(("Pelbagai ", F), ("saiz.", T))),
]
PANELS = [
    dict(start=14.12, end=20.22, label="pengecas ni", title=("Pengecas", "120 watt"),
         items=[(14.46, "01", G(("120 ", F), ("watt", T))),
                (16.98, "02", "Cucuk terus ke soket"),
                (18.82, "03", G(("Pin boleh ", F), ("buka · tutup", T)))]),
]
CTA = dict(at=25.56, y=1150, kicker="120 WATT", name=[G(("Pengecas", F)), G(("Telefon", T))],
           desc=G(("Pin buka · tutup. ", F), ("Kabel Type-C", T), (" sekali.", F)),
           button="Tekan beg kuning", button_at=26.10)
COVERS = [  # at = masa video ASAL
    dict(at=37.0, label="pengecas 120w", kicker="Sekali dengan kabel", name=[G(("Pengecas", F)), G(("Telefon", T))],
         points=[G(("120 ", F), ("watt", T)), G(("Pin boleh ", F), ("buka · tutup", T))]),
    dict(at=11.0, label="pengecas telefon", kicker="Sangat berkualiti", name=[G(("Pengecas", F)), G(("120 watt", T))],
         points=[G(("Kabel ", F), ("Type-C", T), (" sekali", F))]),
]
