# Stand mesin basuh boleh laras (Drive 1UeNfpLcKDvmMHA8XWLT4PWLoIdrmfRXS) — Style 4
# Produk sama pernah diedit Style 3: styles/style-3/projects/stand_peti.py (video lain)
REMOVE = [
    (18.40, 20.56),  # "ikut saiz." (ulang – simpan "Ikut saiz mesin basuh ni" yang lengkap)
    (41.45, 41.98),  # "okey"
    (46.46, 46.68),  # gagap "-ada" (simpan "Ada" pertama)
]
SRC_END = 55.60       # selepas "...di belakang ni" (buang "terima kasih")
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 46.30
HEAD_Y = 165          # mencangkung, shot lebar – ada ruang dinding atas kepala
LABEL_Y = 46
PHOTO = dict(at=30.0, crop=(40, 1060, 780, 600))
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.68, [("Tapak", 0.00, False), ("mesin", 1.00, False), ("basuh", 1.30, True)]),
    (2.40, [("ni", 1.68, False), ("sangat", 2.14, False)]),
    (3.12, [("sesuai,", 2.42, True)]),
    (4.55, [("letak", 3.14, False), ("kat", 3.50, False), ("bawah", 3.68, True)]),
    (5.00, [("Senang.", 4.60, True)]),
    (6.10, [("Kita", 5.02, False), ("nak", 5.28, False), ("cuci", 5.44, True)]),
    (7.08, [("bahagian", 5.82, False), ("bawah,", 6.10, True)]),
    (7.96, [("bahagian", 6.72, False), ("belakang", 7.10, True)]),
    (8.72, [("dengan", 7.68, False), ("letak", 7.98, False), ("barang", 8.36, False)]),
    (9.82, [("ni", 8.74, False), ("kat", 9.18, False), ("atas", 9.54, False)]),
    (10.60, [("stand", 9.84, True), ("dia", 10.08, False), ("ni,", 10.30, False)]),
    (11.46, [("jadi", 10.66, False), ("senang", 10.80, True), ("kita", 11.16, False)]),
    (12.20, [("nak", 11.46, False), ("gerak.", 11.64, True)]),
    (12.86, [("Dia", 12.26, False), ("kita", 12.44, False), ("boleh", 12.72, False)]),
    (13.80, [("nak", 12.86, False), ("adjust.", 13.08, True)]),
    (14.90, [("Nak", 13.84, False), ("panjang,", 13.90, True)]),
    (15.58, [("nak", 14.92, False), ("besar,", 15.06, True)]),
    (16.30, [("nak", 15.60, False), ("kecil,", 15.78, True)]),
    (17.60, [("ikut", 16.32, False), ("saiz", 16.56, True)]),
    (19.45, [("mesin", 18.16, False), ("basuh", 18.52, False), ("ni.", 18.94, False)]),
    (20.88, [("Dia", 19.50, False), ("ada", 19.90, False), ("span.", 20.10, True)]),
    (21.64, [("Jadinya", 20.90, False), ("bahagian", 21.26, False)]),
    (22.56, [("bawah", 21.66, False), ("dia", 22.24, False), ("tak", 22.42, False)]),
    (23.28, [("rosak.", 22.58, True)]),
    (24.40, [("Ada", 23.30, False), ("lagi", 23.42, False), ("satu,", 23.80, False)]),
    (25.92, [("dia", 24.48, False), ("ada", 24.68, False), ("bacaan", 24.98, True), ("air", 25.66, True)]),
    (27.14, [("untuk", 25.92, False), ("keseimbangan", 26.28, True)]),
    (28.34, [("dia.", 27.14, False), ("Jadinya,", 27.54, False)]),
    (29.40, [("nak", 28.60, False), ("letak,", 28.78, False)]),
    (30.48, [("nak", 29.46, False), ("balance,", 29.50, True)]),
    (31.04, [("kita", 29.90, False), ("boleh", 30.50, False), ("tengok", 30.72, False)]),
    (32.00, [("bacaan", 31.04, True), ("air.", 31.40, True)]),
    (32.86, [("Yang", 31.62, False), ("bawah", 32.16, False), ("ni,", 32.62, False)]),
    (33.64, [("dia", 32.86, False), ("ada", 33.02, False), ("roda", 33.14, True)]),
    (34.94, [("empat", 33.64, True), ("penjuru.", 33.98, False)]),
    (35.68, [("Roda", 34.94, True), ("ni", 35.34, False), ("boleh", 35.46, False)]),
    (36.94, [("pusing", 35.70, False), ("360", 36.14, True)]),
    (37.70, [("darjah,", 36.96, False)]),
    (38.76, [("dan", 37.72, False), ("dia", 37.96, False), ("juga", 38.08, False), ("boleh", 38.22, False)]),
    (39.10, [("lock.", 38.52, True)]),
    (40.36, [("Ada", 38.78, False), ("juga", 39.12, False), ("tapak", 39.78, True)]),
    (41.84, [("supaya", 41.06, False), ("dia", 41.48, False), ("lebih", 41.60, False)]),
    (42.18, [("kuat.", 41.84, True)]),
]
HOOK = dict(end=4.55, x=330, y=30, kicker="Tapak mesin basuh", title="Stand.", title_at=0.30,
            sub=[(G(("Sangat ", False), ("sesuai", True), (",", False)), 2.14),
                 (G(("letak kat ", False), ("bawah", True), (".", False)), 3.14)])
LABELS = [  # (mula, tamat, teks)
    (4.60, 12.20, "senang"),
    (12.26, 19.45, "boleh laras"),
    (19.50, 23.28, "bahagian bawah"),
    (23.30, 32.00, "ada lagi satu"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.60, 5.40, G(("Senang.", True))),
    (5.44, 7.08, G(("Cuci ", False), ("bawah", True), (" ✓", False))),
    (7.10, 10.62, G(("Cuci ", False), ("belakang", True), (" ✓", False))),
    (10.66, 12.22, G(("Senang ", False), ("gerak", True), (" ✓", False))),
    (12.26, 13.80, G(("Boleh ", False), ("adjust.", True))),
    (13.84, 14.90, G(("Panjang", True), (" ✓", False))),
    (14.92, 15.58, G(("Besar", True), (" ✓", False))),
    (15.60, 16.30, G(("Kecil", True), (" ✓", False))),
    (16.32, 19.45, G(("Ikut ", False), ("saiz.", True))),
    (19.50, 20.88, G(("Ada ", False), ("span.", True))),
    (20.90, 23.28, G(("Tak ", False), ("rosak", True), (" ✓", False))),
    (24.48, 27.50, G(("Bacaan ", False), ("air", True), (" ✓", False))),
    (27.54, 32.00, G(("Senang ", False), ("balance", True), (" ✓", False))),
    (38.78, 42.18, G(("Lebih ", False), ("kuat.", True))),
]
PANELS = [
    dict(start=32.10, end=38.76, label="bahagian bawah", title=("Ada", "roda."),
         items=[(33.14, "01", G(("Roda ", False), ("4 penjuru", True))),
                (35.70, "02", G(("Pusing ", False), ("360°", True))),
                (38.22, "03", G(("Boleh ", False), ("lock", True)))]),
]
CTA = dict(at=42.18, y=1150, kicker="BOLEH LARAS", name=[G(("Stand", False)), G(("Mesin Basuh", True))],
           desc=G(("Ikut saiz. ", False), ("Roda 360°", True), (" · boleh lock.", False)),
           button="Tekan beg kuning", button_at=42.80)
COVERS = [  # at = masa video ASAL
    dict(at=52.0, label="boleh laras", kicker="Tapak mesin basuh", name=[G(("Stand", False)), G(("Mesin Basuh", True))],
         points=[G(("Roda ", False), ("360°", True), (" · boleh lock", False))]),
    dict(at=30.0, label="senang cuci", kicker="Ikut saiz mesin", name=[G(("Stand", False)), G(("Mesin Basuh", True))],
         points=[G(("Boleh ", False), ("adjust", True)), G(("Senang ", False), ("gerak", True))]),
]
