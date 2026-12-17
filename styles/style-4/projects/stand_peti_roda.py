# Stand peti sejuk beroda (Drive 1S44y8-Osf7upRfWdrNVT9NBgOFEfRm4i) — produk sama pernah diedit: styles/style-3/projects/stand_peti.py
REMOVE = [
    (0.00, 0.28),    # "Ha"
    (2.05, 2.97),    # "Ha, ini." (gagap sebelum "Ini adalah stand")
    (4.74, 5.06),    # "Ha"
    (10.46, 11.12),  # "Ha" (simpan hujung "berat" 10.2–10.45)
]
SRC_END = 24.85
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 21.65
# duduk bersila, kepala di bucu atas, produk di lantai depan → tajuk di dada
HEAD_Y = 640
LABEL_Y = 46
PHOTO = dict(at=22.4, crop=(40, 910, 1000, 780))   # dua rel dipegang, roda nampak
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.60, [("Tengok", 0.00, False), ("ni", 0.30, False)]),
    (1.85, [("Dia", 0.64, False), ("ada", 0.86, False), ("roda", 1.00, True), ("dia", 1.40, False)]),
    (3.00, [("Ini", 1.92, False), ("adalah", 2.16, False), ("stand", 2.62, True)]),
    (4.30, [("Nak", 3.10, False), ("letak", 3.12, False), ("peti", 3.44, False), ("sejuk", 3.60, True), ("boleh", 3.90, False)]),
    (5.85, [("nak", 4.44, False), ("letak", 4.50, False), ("peti", 4.78, False), ("ais", 5.08, True), ("boleh", 5.28, False)]),
    (6.90, [("ataupun", 5.96, False), ("apa-apa", 6.48, False)]),
    (8.20, [("barang", 6.90, False), ("yang", 7.36, False), ("berat", 7.62, True)]),
    (9.00, [("Tujuannya", 8.30, False), ("bila", 8.94, False)]),
    (10.15, [("kita", 9.02, False), ("letak", 9.26, False), ("atas", 9.60, True), ("ni", 9.86, False)]),
    (11.10, [("senang", 10.40, True), ("kita", 10.74, False), ("nak", 10.96, False)]),
    (11.95, [("gerakkan", 11.16, True), ("ni", 11.66, False)]),
    (13.30, [("ke", 11.80, False), ("depan", 11.96, True), ("ke", 12.74, False), ("belakang", 12.74, True)]),
    (14.30, [("Senang", 13.36, False), ("kita", 13.70, False), ("nak", 13.88, False), ("cuci", 14.04, True)]),
    (15.15, [("bahagian", 14.34, False), ("bawah", 14.60, True)]),
    (15.95, [("bahagian", 15.22, False), ("belakang", 15.42, True)]),
    (17.10, [("Ataupun", 16.00, False), ("kita", 16.24, False), ("nak", 16.50, False), ("alihkan", 16.70, True)]),
    (17.90, [("ke", 17.08, False), ("tempat", 17.18, False), ("lain", 17.42, True)]),
    (19.45, [("Harga", 18.46, False), ("sangat", 18.58, False), ("murah", 18.84, True)]),
]
HOOK = dict(end=3.40, x=40, y=420, kicker="Stand peti sejuk", title="Beroda.", title_at=1.00,
            sub=[(G(("Ini adalah ", False), ("stand", True), (".", False)), 2.16)])
LABELS = [  # (mula, tamat, teks)
    (3.10, 8.20, "boleh letak"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.44, 4.40, G(("Peti ", False), ("sejuk", True), (" ✓", False))),
    (4.78, 5.90, G(("Peti ", False), ("ais", True), (" ✓", False))),
    (6.90, 8.20, G(("Barang ", False), ("berat", True), (" ✓", False))),
    (9.26, 10.35, G(("Letak ", False), ("atas", True), (" ni.", False))),
    (18.46, 19.40, G(("Harga ", False), ("murah.", True))),
]
PANELS = [
    dict(start=10.40, end=17.95, label="tujuannya", title=("Senang", "gerak."),
         items=[(11.80, "01", G(("Ke depan ", False), ("& belakang", True))),
                (14.04, "02", G(("Senang ", False), ("cuci bawah", True))),
                (16.70, "03", G(("Alih ", False), ("tempat lain", True)))]),
]
CTA = dict(at=19.40, y=1150, kicker="STAND BERODA", name=[G(("Stand", False)), G(("Peti Sejuk", True))],
           desc=G(("Ada roda. ", False), ("Senang gerak", True), (" · senang cuci.", False)),
           button="Tekan beg kuning", button_at=19.60)
COVERS = [  # at = masa video ASAL
    dict(at=8.6, label="stand beroda", kicker="Peti sejuk · peti ais", name=[G(("Stand", False)), G(("Peti Sejuk", True))],
         points=[G(("Ada ", False), ("roda", True))]),
    dict(at=22.6, label="tujuannya", kicker="Senang gerak", name=[G(("Stand", False)), G(("Peti Sejuk", True))],
         points=[G(("Senang ", False), ("cuci bawah", True)), G(("Alih ", False), ("tempat lain", True))]),
]
