# Test Pen (Drive 1hjJo6W025V4Vwd_peucXXi2744mhQbym)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.48),    # "ha"
    (8.42, 8.74),    # "nah"
    (14.22, 14.52),  # "ha"
    (16.95, 18.62),  # "okay" + "aa, ini…"
    (24.82, 25.08),  # "ha"
    (29.12, 29.72),  # bunyi sebelum "Berminat"
    (30.55, 31.52),  # jeda dalam "dengan"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 26.45
HEAD_Y = 165          # ada ruang atas kepala (80 bertindih pil label)
LABEL_Y = 46
PHOTO = dict(at=7.6, crop=(250, 640, 720, 540))   # test pen pada kotak DB (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.60, [("Tengok,", 0.00, False)]),
    (2.14, [("ini", 1.26, False), ("kotak,", 1.34, True)]),
    (3.20, [("apa", 2.16, False), ("ni,", 2.72, False)]),
    (4.50, [("punca", 3.62, False), ("api", 3.76, True), ("dia.", 4.20, False)]),
    (5.70, [("Aku", 4.78, False), ("sentuh", 4.94, False), ("kat", 5.32, False)]),
    (6.60, [("luar", 5.50, True), ("kotak", 5.70, False), ("ni", 6.10, False), ("pun,", 6.22, False)]),
    (7.20, [("dah", 6.68, False), ("menyala.", 6.72, True)]),
    (8.45, [("Belum", 7.32, False), ("sentuh", 7.42, False), ("kat", 7.80, False), ("dalam,", 8.02, True)]),
    (10.90, [("kat", 9.50, False), ("bahagian", 9.56, False), ("fius,", 9.96, True)]),
    (11.75, [("terus", 11.02, False), ("menyala.", 11.14, True)]),
    (12.95, [("Kalau", 11.88, False), ("test", 12.04, False), ("pen", 12.34, False), ("biasa,", 12.42, True)]),
    (13.95, [("dia", 13.10, False), ("tak", 13.24, False), ("menyala.", 13.38, True)]),
    (14.95, [("Test", 14.10, False), ("pen", 14.24, False), ("biasa", 14.36, False), ("kena", 14.74, False)]),
    (16.05, [("sentuh", 14.98, False), ("dawai", 15.30, True), ("dulu,", 15.58, False)]),
    (17.10, [("baru", 16.18, False), ("dia", 16.34, False), ("menyala.", 16.52, True)]),
    (18.40, [("Itu", 17.36, False), ("yang", 17.48, False), ("spesialnya.", 17.68, True)]),
    (19.45, [("Pemegang", 18.60, False), ("dia", 18.98, False), ("grip.", 19.18, True)]),
    (20.25, [("Bahagian", 19.64, False), ("hujung", 19.78, False), ("ni,", 20.06, False)]),
    (21.65, [("dia", 20.32, False), ("salut", 20.50, True), ("sampai", 20.70, False), ("ke", 21.02, False), ("hujung.", 21.16, False)]),
    (22.50, [("Lebih", 21.78, False), ("tebal,", 21.96, True)]),
    (23.25, [("lebih", 22.60, False), ("selamat.", 22.76, True)]),
]
HOOK = dict(end=3.55, x=330, y=110, kicker="Tengok ni", title="Test pen.", title_at=0.0,
            sub=[(G(("Ini ", False), ("kotak", True), (",", False)), 1.26),
                 (G(("punca ", False), ("api", True), (" dia.", False)), 3.20)])
LABELS = [  # (mula, tamat, teks)
    (3.62, 11.80, "test pen ini"),
    (11.88, 17.20, "test pen biasa"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)]) – satu baris, ≤ ~16 huruf
    (3.62, 4.70, G(("Punca ", False), ("api.", True))),
    (4.78, 6.62, G(("Sentuh ", False), ("luar", True))),
    (6.68, 7.28, G(("Dah ", False), ("menyala", True), (" ✓", False))),
    (7.32, 10.98, G(("Belum ", False), ("sentuh.", True))),
    (11.02, 11.82, G(("Terus ", False), ("menyala", True), (" ✓", False))),
    (11.88, 13.05, G(("Test pen ", False), ("biasa", True))),
    (13.10, 14.02, G(("Tak ", False), ("menyala", True), (" ✗", False))),
    (14.10, 17.20, G(("Sentuh ", False), ("dawai", True), (" ✗", False))),
]
PANELS = [
    dict(start=17.36, end=23.25, label="test pen ini", title=("Itu yang", "spesialnya."),
         items=[(18.60, "01", G(("Pemegang ", False), ("grip", True))),
                (20.50, "02", G(("Salut ", False), ("sampai hujung", True))),
                (21.78, "03", G(("Lebih tebal, ", False), ("selamat", True)))]),
]
CTA = dict(at=23.38, y=1150, kicker="TAK PERLU SENTUH DAWAI", name=[G(("Test", False)), G(("Pen", True))],
           desc=G(("Salut sampai hujung. ", False), ("Lebih selamat", True), (".", False)),
           button="Tekan beg kuning", button_at=24.10, photo_y=740)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=30.0, y=1280, label="test pen", kicker="Tak perlu sentuh dawai", name=[G(("Test", False)), G(("Pen", True))],
         points=[G(("Sentuh luar ", False), ("terus menyala", True)), G(("Lebih ", False), ("selamat", True))]),
    dict(at=15.28, label="test pen", kicker="Sentuh luar kotak", name=[G(("Test", False)), G(("Pen", True))],
         points=[G(("Terus ", False), ("menyala", True)), G(("Salut ", False), ("sampai hujung", True))]),
]
