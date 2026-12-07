# Paip Singki (Drive 1QIfMByiSqZ2syhPvTBGce3514vEVgm6-)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.24),    # "ha"
    (5.70, 6.02),    # "ha"
    (13.40, 14.30),  # "okay" + senyap
    (17.66, 18.30),  # "semua," gagap
    (18.95, 23.56),  # "okay. nak tahu, berminat dengan paip ni," → simpan CTA terakhir
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 19.56
HEAD_Y = 105
LABEL_Y = 46
CAPTION_Y = 1640      # paip di kiri paras 1160–1480 → kapsyen atas singki
PHOTO = dict(at=26.0, crop=(0, 1000, 600, 450))   # paip hitam atas singki (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.40, [("Tengok,", 0.00, False)]),
    (1.00, [("Nak", 0.40, False), ("tunduk", 0.62, True)]),
    (1.70, [("ke", 0.82, False), ("bawah", 1.00, False), ("boleh,", 1.28, False)]),
    (2.24, [("nak", 1.82, False), ("dongak", 1.92, True)]),
    (3.10, [("ke", 2.24, False), ("atas", 2.42, False), ("boleh.", 2.68, False)]),
    (4.08, [("Nak", 3.24, False), ("ke", 3.26, False), ("kanan,", 3.48, True)]),
    (5.10, [("nak", 4.14, False), ("ke", 4.32, False), ("kiri.", 4.60, True)]),
    (5.64, [("Kalau", 5.20, False), ("tak", 5.32, False), ("ada", 5.48, False)]),
    (6.32, [("dinding", 5.64, False), ("ni,", 5.98, False)]),
    (7.20, [("dia", 6.36, False), ("boleh", 6.50, False), ("pusing", 6.68, True)]),
    (8.86, [("360", 7.20, True), ("darjah.", 8.18, False)]),
    (9.88, [("Ada", 8.92, False), ("pelbagai", 9.10, False), ("warna,", 9.56, True)]),
    (10.98, [("ada", 9.88, False), ("warna", 10.14, False), ("hitam,", 10.44, True)]),
    (12.04, [("ada", 11.10, False), ("warna", 11.18, False), ("silver.", 11.48, True)]),
    (12.70, [("Paip", 12.10, False), ("ni,", 12.28, False)]),
    (13.16, [("bukan", 12.78, False), ("setakat", 12.84, False)]),
    (14.20, [("nak", 13.16, False), ("cuci", 13.34, False), ("pinggan,", 13.62, True)]),
    (15.14, [("nak", 14.26, False), ("cuci", 14.38, False), ("singki", 14.70, True)]),
    (15.42, [("ke", 15.14, False), ("apa,", 15.30, False)]),
    (16.06, [("semua", 15.44, False), ("boleh.", 15.62, True)]),
]
HOOK = dict(end=3.10, x=40, y=110, kicker="Paip singki boleh laras", title="Paip.", title_at=0.0,
            sub=[(G(("Tunduk ke ", False), ("bawah", True), (",", False)), 0.62),
                 (G(("dongak ke ", False), ("atas", True), (".", False)), 1.92)])
LABELS = [  # (mula, tamat, teks)
    (3.24, 8.86, "boleh pusing"),
    (12.10, 16.06, "kegunaan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.24, 4.10, G(("Ke ", False), ("kanan", True), (" ✓", False))),
    (4.14, 5.12, G(("Ke ", False), ("kiri", True), (" ✓", False))),
    (5.20, 8.86, G(("Pusing ", False), ("360°", True))),
    (12.10, 13.14, G(("Paip ", False), ("singki", True))),
    (13.16, 14.22, G(("Cuci ", False), ("pinggan", True), (" ✓", False))),
    (14.26, 15.42, G(("Cuci ", False), ("singki", True), (" ✓", False))),
    (15.44, 16.06, G(("Semua ", False), ("boleh.", True))),
]
PANELS = [
    dict(start=8.92, end=12.06, label="pilihan warna", title=("Pelbagai", "warna."),
         items=[(9.56, "01", G(("Pelbagai ", False), ("warna", True))),
                (10.44, "02", G(("Warna ", False), ("hitam", True))),
                (11.48, "03", G(("Warna ", False), ("silver", True)))]),
]
CTA = dict(at=16.10, y=1150, kicker="BOLEH PUSING 360°", name=[G(("Paip", False)), G(("Singki", True))],
           desc=G(("Tunduk, dongak, kanan, kiri. ", False), ("Hitam & silver", True), (".", False)),
           button="Tekan beg kuning", button_at=16.90, photo_y=1000)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=26.0, y=560, label="paip singki", kicker="Boleh pusing 360°", name=[G(("Paip", False)), G(("Singki", True))],
         points=[G(("Tunduk & ", False), ("dongak", True)), G(("Hitam & ", False), ("silver", True))]),
    dict(at=12.0, y=620, label="pelbagai warna", kicker="Cuci pinggan & singki", name=[G(("Paip", False)), G(("Singki", True))],
         points=[G(("Pusing ", False), ("360°", True))]),
]
