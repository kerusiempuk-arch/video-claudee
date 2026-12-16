# Set Periuk 5 pieces (Drive 11HE8O5YbsqKG74d9_tic4aqyOUbwC_ac)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 2.60),    # "Ready lah." sebelum mula
    (14.20, 16.16),  # "Dia tak berkarat." diulang (dah disebut pada 6.58)
    (19.17, 19.77),  # "Okay." sebelum "Barang sangat berkualiti"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.64
HEAD_Y = 165          # ada ruang atas kepala + pil label
LABEL_Y = 46
PHOTO = dict(at=17.0, crop=(60, 720, 1020, 780))   # 4 periuk bertindan + periuk besar (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.10, [("Set", 0.00, True), ("periuk,", 0.42, True)]),
    (1.84, [("5", 1.10, True), ("pieces.", 1.30, True)]),
    (3.00, [("Barang", 1.86, False), ("stainless", 2.34, True), ("steel.", 2.56, True)]),
    (4.10, [("Tak", 3.04, False), ("berkarat.", 3.16, True)]),
    (5.40, [("Nak", 4.24, False), ("buat", 4.58, False), ("gulai,", 4.84, True)]),
    (6.52, [("nak", 5.52, False), ("buat", 5.56, False), ("sayur,", 5.94, True)]),
    (7.24, [("nak", 6.54, False), ("rebus,", 6.68, True)]),
    (8.40, [("nak", 7.30, False), ("masak", 7.46, False), ("nasi.", 7.70, True)]),
    (9.10, [("Semua", 8.44, False), ("boleh.", 8.66, True)]),
    (10.24, [("Ada", 9.18, False), ("pelbagai", 9.40, False), ("saiz,", 9.80, True)]),
    (11.60, [("ada", 10.36, False), ("pelbagai", 10.48, False), ("warna.", 10.90, True)]),
    (13.30, [("Barang", 11.76, False), ("sangat", 12.00, False), ("berkualiti.", 12.36, True)]),
]
HOOK = dict(end=1.84, x=300, y=30, kicker="Set dapur", title="Periuk.", title_at=0.0,
            sub=[(G(("5 ", True), ("pieces", True)), 1.10)])
LABELS = [  # (mula, tamat, teks)
    (1.86, 4.10, "bahan"),
    (4.24, 9.10, "kegunaan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (1.86, 3.00, G(("Stainless ", False), ("steel.", True))),
    (3.04, 4.10, G(("Tak ", False), ("berkarat.", True))),
    (4.24, 5.46, G(("Buat ", False), ("gulai", True), (" ✓", False))),
    (5.52, 6.52, G(("Buat ", False), ("sayur", True), (" ✓", False))),
    (6.54, 7.24, G(("Rebus", True), (" ✓", False))),
    (7.30, 8.40, G(("Masak ", False), ("nasi", True), (" ✓", False))),
    (8.44, 9.10, G(("Semua ", False), ("boleh.", True))),
]
PANELS = [
    dict(start=9.18, end=13.30, label="kelebihan", title=("Barang", "berkualiti."),
         items=[(9.18, "01", G(("Pelbagai ", False), ("saiz", True))),
                (10.36, "02", G(("Pelbagai ", False), ("warna", True))),
                (11.76, "03", G(("Sangat ", False), ("berkualiti", True)))]),
]
CTA = dict(at=13.36, y=1150, kicker="5 PIECES", name=[G(("Set", False)), G(("Periuk", True))],
           desc=G(("Stainless steel. ", False), ("Tak berkarat", True), (".", False)),
           button="Tekan beg kuning", button_at=13.90)
COVERS = [  # at = masa ASAL
    dict(at=21.0, label="5 pieces", kicker="Set dapur", name=[G(("Set", False)), G(("Periuk", True))],
         points=[G(("Stainless ", False), ("steel", True)), G(("Tak ", False), ("berkarat", True))]),
    dict(at=4.0, label="kegunaan", kicker="Semua boleh", name=[G(("Set", False)), G(("Periuk", True))],
         points=[G(("Pelbagai ", False), ("saiz", True))]),
]
