# Underpads Company Love (Drive 19l3QyOK9lKDTPztMl-W3VBajgXpt4BD2)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.86, 3.44),    # jeda
    (5.02, 5.46),    # jeda
    (7.22, 7.70),    # jeda
    (12.66, 13.06),  # jeda
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 15.78
HEAD_Y = 150
LABEL_Y = 46
PHOTO = dict(at=15.5, crop=(340, 790, 520, 600))   # gambar produk (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.10, [("Underpads", 0.00, True)]),
    (2.95, [("daripada", 1.12, False), ("Company", 1.94, True), ("Love", 2.42, True)]),
    (4.40, [("Super", 3.10, False), ("leak-proof", 3.36, True)]),
    (5.18, [("Memang", 4.48, False), ("sangat", 4.88, False)]),
    (6.50, [("kalis", 5.18, False), ("bocor", 5.52, True)]),
    (7.55, [("Pakai", 6.58, False), ("pun", 6.74, False), ("selesa", 6.94, True)]),
    (8.28, [("Menyerap", 7.64, True), ("air", 7.98, True)]),
    (9.40, [("dengan", 8.28, False), ("sangat", 8.66, False), ("baik", 9.02, True)]),
    (10.75, [("Ada", 9.54, False), ("pelbagai", 9.74, False), ("saiz", 10.16, True)]),
]
HOOK = dict(end=4.40, x=330, y=110, kicker="Daripada Company Love", title="Underpads.", title_at=0.20,
            sub=[(G(("Super ", False), ("leak-proof", True), (".", False)), 3.10)])
LABELS = [  # (mula, tamat, teks)
    (4.48, 6.50, "kelebihan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.48, 6.50, G(("Kalis ", False), ("bocor.", True))),
]
PANELS = [
    dict(start=6.55, end=10.75, label="pakai underpads ni", title=("Pakai", "selesa"),
         items=[(6.94, "01", "Selesa dipakai"), (7.64, "02", G(("Serap air ", False), ("sangat baik", True))),
                (9.74, "03", G(("Pelbagai ", False), ("saiz", True)))]),
]
CTA = dict(at=10.80, y=1150, kicker="SUPER LEAK-PROOF", name=[G(("Underpads", False)), G(("Company Love", True))],
           desc=G(("Kalis bocor. ", False), ("Serap air", True), (" · pelbagai saiz.", False)),
           button="Tekan beg kuning", button_at=12.60)
COVERS = [  # at = masa ASAL
    dict(at=15.5, label="super leak-proof", kicker="Kalis bocor", name=[G(("Underpads", False)), G(("Company Love", True))],
         points=[G(("Pakai ", False), ("selesa", True)), G(("Serap air · ", False), ("pelbagai saiz", True))]),
    dict(at=5.0, label="kelebihan", kicker="Super leak-proof", name=[G(("Underpads", False)), G(("Company Love", True))],
         points=[G(("Kalis ", False), ("bocor", True), (" · serap air", False))]),
]
