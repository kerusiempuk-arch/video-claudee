# Tester Pen 2 – uji pada suis & kotak kipas (Drive 1xv-GNb4f074OCvtPz_VfUnMY-e2ZI2lW)
REMOVE = [
    (7.36, 9.80),    # "Dekat, dekat." (arahan kepada jurukamera)
    (30.50, 34.00),  # ambilan pertama "Dia ada dua jenis, dekat." (simpan ambilan kedua yang lengkap)
]
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 30.95
HEAD_Y = 1330         # suis, kotak kipas, hujung mata skru di tengah atas → tajuk di bawahnya
CAPTION_Y = 1470
LABEL_Y = 46
PHOTO = dict(at=28.2, crop=(320, 990, 660, 500))   # seluruh tester pen di tangan (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.25, [("Tester", 0.00, False), ("pen.", 0.58, True)]),
    (2.78, [("Ini", 1.30, False), ("spesial", 1.78, True), ("punya.", 2.30, False)]),
    (3.30, [("Tengok.", 2.82, False)]),
    (4.95, [("Aku", 3.34, False), ("sentuh", 3.52, False), ("kat", 3.88, False), ("suis", 4.04, True), ("saja,", 4.28, False)]),
    (6.08, [("dia", 5.14, False), ("terus", 5.32, False), ("menyala.", 5.54, True)]),
    (6.76, [("Tengok", 6.12, False), ("aku", 6.30, False), ("letak", 6.52, False)]),
    (7.75, [("kat", 6.78, False), ("suis", 6.94, True), ("saja,", 7.16, False)]),
    (9.05, [("dia", 7.82, False), ("terus", 8.00, False), ("menyala.", 8.18, True)]),
    (10.40, [("Kat", 9.16, False), ("ini", 9.24, False), ("kotak", 9.54, True)]),
    (12.00, [("untuk", 10.42, False), ("kipas,", 11.26, True)]),
    (13.42, [("dia", 12.06, False), ("terus", 12.18, False), ("menyala", 12.46, True), ("juga.", 13.00, False)]),
    (14.98, [("Kat", 13.52, False), ("batang", 13.74, False), ("paip", 14.10, True), ("luar", 14.28, False), ("ni", 14.58, False), ("pun,", 14.72, False)]),
    (15.90, [("dia", 15.02, False), ("menyala.", 15.14, True)]),
    (17.52, [("Kalau", 16.02, False), ("test", 16.34, False), ("pen", 16.66, False), ("yang", 16.84, False), ("biasa,", 17.04, True)]),
    (19.10, [("kita", 17.58, False), ("kena", 17.78, False), ("sentuh", 17.96, True), ("dawai", 18.28, True), ("dia,", 18.74, False)]),
    (20.25, [("baru", 19.22, False), ("dia", 19.38, False), ("menyala.", 19.50, False)]),
    (21.32, [("Itu", 20.38, False), ("spesial", 20.56, True), ("dia.", 21.06, False)]),
    (22.25, [("Pemegang", 21.36, True), ("dia", 21.74, False), ("pun,", 21.94, False)]),
    (23.50, [("dia", 22.28, False), ("bergrip", 22.44, True), ("macam", 22.92, False), ("ni.", 23.22, False)]),
    (24.24, [("Lebih", 23.56, False), ("selamat.", 23.86, True)]),
    (25.20, [("Dia", 24.28, False), ("ada", 24.44, False), ("dua", 24.58, True), ("jenis,", 24.76, True)]),
    (26.25, [("yang", 25.26, False), ("mata", 25.42, False), ("leper", 25.64, True)]),
    (27.52, [("dan", 26.20, False), ("yang", 26.38, False), ("mata", 26.55, False), ("bunga.", 26.82, True)]),
    (28.80, [("Harga", 27.58, False), ("sangat", 28.06, False), ("murah.", 28.44, True)]),
]
HOOK = dict(end=3.28, x=40, y=800, kicker="Sentuh suis saja", title="Tester Pen.", title_at=0.0,
            sub=[(G(("Ini ", False), ("spesial", True), (" punya.", False)), 1.40)])
LABELS = [  # (mula, tamat, teks)
    (3.34, 9.05, "suis"),
    (9.16, 13.42, "kotak kipas"),
    (13.52, 15.90, "paip luar"),
    (16.02, 20.25, "pen biasa"),
    (24.28, 27.50, "dua jenis"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.34, 5.08, G(("Sentuh ", False), ("suis", True), (" saja", False))),
    (5.14, 6.08, G(("Terus ", False), ("menyala", True), (" ✓", False))),
    (6.12, 7.76, G(("Letak kat ", False), ("suis", True))),
    (7.82, 9.05, G(("Terus ", False), ("menyala", True), (" ✓", False))),
    (9.16, 12.00, G(("Kotak ", False), ("kipas", True))),
    (12.06, 13.42, G(("Menyala ", True), ("juga ✓", False))),
    (13.52, 14.96, G(("Paip ", False), ("luar", True))),
    (15.02, 15.90, G(("Menyala", True), (" ✓", False))),
    (16.02, 17.52, G(("Pen ", False), ("biasa", True))),
    (17.58, 20.25, G(("Kena sentuh ", False), ("dawai", True), (" ✗", False))),
    (24.28, 25.20, G(("Ada ", False), ("dua jenis", True))),
    (25.26, 26.18, G(("Mata ", False), ("leper", True), (" ✓", False))),
    (26.24, 27.50, G(("Mata ", False), ("bunga", True), (" ✓", False))),
]
PANELS = [
    dict(start=20.32, end=24.26, label="tester pen", title=("Itu", "spesialnya."),
         items=[(20.85, "01", G(("Sentuh ", False), ("suis saja", True))),
                (22.28, "02", G(("Pemegang ", False), ("bergrip", True))),
                (23.56, "03", G(("Lebih ", False), ("selamat", True)))]),
]
CTA = dict(at=28.80, y=1150, kicker="SENTUH SUIS SAJA", name=[G(("Tester", False)), G(("Pen", True))],
           desc=G(("Pemegang bergrip. ", False), ("Mata leper & bunga", True), (".", False)),
           button="Tekan beg kuning", button_at=28.92)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = lampu menyala pada suis
    dict(at=40.0, y=1260, label="tester pen", kicker="Sentuh suis saja", name=[G(("Tester", False)), G(("Pen", True))],
         points=[G(("Mata ", False), ("leper & bunga", True))]),
    dict(at=16.1, label="cara guna", kicker="Terus menyala", name=[G(("Tester", False)), G(("Pen", True))],
         points=[G(("Suis · kotak kipas · ", False), ("paip luar", True))]),
]
