# Atap nipah tiruan – hiasan pagar (Drive 1VQgu6qphuRRIWCLqtuOWfMO6KupPCo61)
# Produk sama pernah diedit (video lain): Style 4 atap_hiasan + atap_nipah, Style 1/2 atap_nipah, Style 3 atapnipah
REMOVE = [  # titik potong ikut RMS (Whisper lewat ~0.2 s pada klip ni)
    (0.00, 0.57),    # "Nah,"
    (2.95, 3.25),    # "Ha," sebelum "ni aku buat hiasan"
    (5.98, 6.52),    # "Okay,"
    (8.66, 9.17),    # "Okay,"
    (10.64, 10.82),  # jeda; bunyi 10.45–10.60 ialah "-ter" (me-TER), BUKAN "nah" – jangan potong
    (12.62, 13.02),  # nafas; bunyi 12.45–12.57 ialah "-ter" (me-TER), BUKAN "ha" – jangan potong
    (15.88, 16.54),  # nafas + "ha" (16.58 = "gan-" dalam "gantung")
    (22.55, 23.28),  # "Okay,"
    (24.50, 24.95),  # jeda "dengan … atap"
]
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 21.08
HEAD_Y = 1450         # atap di paras pagar + baju hijau → tajuk di bawah atap (atas rumput/jeans)
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=2.3, crop=(200, 680, 800, 600))   # atap di pagar, hujung ke hujung
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.98, [("Kat", 0.03, False), ("belakang", 0.18, False), ("aku", 0.56, False), ("ni", 0.78, False)]),
    (1.86, [("atap", 0.98, False), ("tiruan", 1.32, False)]),
    (2.98, [("Ni", 1.88, False), ("aku", 2.04, False), ("buat", 2.28, False), ("hiasan", 2.42, True)]),
    (3.70, [("Aku", 3.00, False), ("gantung", 3.16, False), ("kat", 3.54, False)]),
    (4.60, [("pagar", 3.70, True), ("rumah", 3.98, False), ("aku", 4.30, False)]),
    (5.50, [("Daripada", 4.62, False), ("hujung", 4.98, True), ("sana", 5.22, False)]),
    (6.45, [("ke", 5.52, False), ("hujung", 5.76, True), ("sini", 6.04, False)]),
    (7.20, [("Panjang", 6.50, False), ("dia", 6.96, False)]),
    (8.14, [("3", 7.24, True), ("meter", 7.42, True)]),
    (8.72, [("Lebar", 8.14, False), ("dia", 8.58, False)]),
    (9.76, [("0.5", 8.74, True), ("meter", 9.14, True)]),
    (10.96, [("Dia", 9.78, False), ("susah", 9.94, False), ("nak", 10.28, False), ("mereput", 10.44, True)]),
    (11.88, [("Hujan", 11.00, True), ("panas", 11.40, True)]),
    (12.62, [("tak", 11.92, False), ("ada", 12.06, False), ("masalah", 12.20, True)]),
    (14.36, [("Gantung", 12.64, False), ("pada", 13.30, False), ("gazebo", 13.62, True)]),
    (15.66, [("pada", 14.40, False), ("serambi", 14.78, True), ("rumah", 15.22, False)]),
    (16.35, [("pada", 15.68, False), ("pagar", 15.90, True)]),
    (17.24, [("Sangat", 16.42, False), ("sesuai", 16.72, True)]),
]
HOOK = dict(end=2.98, x=40, y=1290, kicker="Hiasan pagar rumah", title="Atap.", title_at=0.25,
            sub=[(G(("Atap ", False), ("tiruan", True), (",", False)), 0.98), (G(("buat ", False), ("hiasan", True), (".", False)), 2.28)])
LABELS = [  # (mula, tamat, teks)
    (3.00, 4.62, "gantung kat"),
    (6.50, 9.74, "saiz"),
    (14.40, 17.24, "sesuai untuk"),
]
HEADLINES = [  # senarai ✓ akhir: teks putih (baju hijau di belakang), ✓ sahaja hijau
    (3.54, 4.62, G(("Pagar ", True), ("rumah ✓", False))),
    (4.70, 6.45, G(("Hujung ke ", False), ("hujung.", True))),
    (6.50, 8.12, G(("Panjang ", False), ("3 meter", True))),
    (8.14, 9.74, G(("Lebar ", False), ("0.5 meter", True))),
    (13.58, 14.38, G(("Gazebo", False), (" ✓", True))),
    (14.74, 15.66, G(("Serambi rumah", False), (" ✓", True))),
    (15.86, 16.38, G(("Pagar", False), (" ✓", True))),
    (16.42, 17.24, G(("Sangat sesuai.", False))),
]
PANELS = [
    dict(start=9.76, end=12.64, label="atap ni", title=("Susah nak", "mereput."),
         items=[(10.92, "01", G(("Kena ", False), ("hujan", True))),
                (11.26, "02", G(("Kena ", False), ("panas", True))),
                (11.62, "03", G(("Tak ada ", False), ("masalah", True)))]),
]
CTA = dict(at=17.26, y=1230, kicker="HIASAN RUMAH", name=[G(("Atap Nipah", False)), G(("Tiruan", True))],
           desc=G(("Panjang 3 m · lebar 0.5 m. ", False), ("Susah nak mereput", True), (".", False)),
           button="Tekan beg kuning", button_at=17.90)
COVERS = [  # at = masa ASAL
    dict(at=13.4, y=1230, label="hiasan rumah", kicker="Susah nak mereput", name=[G(("Atap Nipah", False)), G(("Tiruan", True))],
         points=[G(("Panjang ", False), ("3 meter", True))]),
    dict(at=2.7, y=1270, label="sesuai untuk", kicker="Pagar · gazebo · serambi", name=[G(("Atap Nipah", False)), G(("Tiruan", True))],
         points=[G(("Panjang ", False), ("3 meter", True))]),
]
