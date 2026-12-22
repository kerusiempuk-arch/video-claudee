# Tester Pen 2 – uji pada suis & kotak kipas (Drive 1xv-GNb4f074OCvtPz_VfUnMY-e2ZI2lW)
REMOVE = [
    (4.09, 9.80),    # "Tengok, aku sentuh kat suis saja, dia terus menyala" (owner minta buang) + "Dekat, dekat."
    (30.50, 34.00),  # ambilan pertama "Dia ada dua jenis, dekat." (simpan ambilan kedua yang lengkap)
]
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 27.68
HEAD_Y = 1330         # suis, kotak kipas, hujung mata skru di tengah atas → tajuk di bawahnya
CAPTION_Y = 1470
LABEL_Y = 46
PHOTO = dict(at=28.2, crop=(320, 990, 660, 500))   # seluruh tester pen di tangan (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.25, [("Tester", 0.00, False), ("pen.", 0.58, True)]),
    (2.72, [("Ini", 1.30, False), ("spesial", 1.78, True), ("punya.", 2.30, False)]),
    (3.49, [("Tengok", 2.85, False), ("aku", 3.03, False), ("letak", 3.25, False)]),
    (4.48, [("kat", 3.51, False), ("suis", 3.67, True), ("saja,", 3.89, False)]),
    (5.78, [("dia", 4.55, False), ("terus", 4.73, False), ("menyala.", 4.91, True)]),
    (7.13, [("Kat", 5.89, False), ("ini", 5.97, False), ("kotak", 6.27, True)]),
    (8.73, [("untuk", 7.15, False), ("kipas,", 7.99, True)]),
    (10.15, [("dia", 8.79, False), ("terus", 8.91, False), ("menyala", 9.19, True), ("juga.", 9.73, False)]),
    (11.71, [("Kat", 10.25, False), ("batang", 10.47, False), ("paip", 10.83, True), ("luar", 11.01, False), ("ni", 11.31, False), ("pun,", 11.45, False)]),
    (12.63, [("dia", 11.75, False), ("menyala.", 11.87, True)]),
    (14.25, [("Kalau", 12.75, False), ("test", 13.07, False), ("pen", 13.39, False), ("yang", 13.57, False), ("biasa,", 13.77, True)]),
    (15.83, [("kita", 14.31, False), ("kena", 14.51, False), ("sentuh", 14.69, True), ("dawai", 15.01, True), ("dia,", 15.47, False)]),
    (16.98, [("baru", 15.95, False), ("dia", 16.11, False), ("menyala.", 16.23, False)]),
    (18.05, [("Itu", 17.11, False), ("spesial", 17.29, True), ("dia.", 17.79, False)]),
    (18.98, [("Pemegang", 18.09, True), ("dia", 18.47, False), ("pun,", 18.67, False)]),
    (20.23, [("dia", 19.01, False), ("bergrip", 19.17, True), ("macam", 19.65, False), ("ni.", 19.95, False)]),
    (20.97, [("Lebih", 20.29, False), ("selamat.", 20.59, True)]),
    (21.93, [("Dia", 21.01, False), ("ada", 21.17, False), ("dua", 21.31, True), ("jenis,", 21.49, True)]),
    (22.98, [("mata", 22.15, False), ("leper", 22.37, True)]),
    (24.25, [("mata", 23.28, False), ("bunga.", 23.55, True)]),
    (25.53, [("Harga", 24.31, False), ("sangat", 24.79, False), ("murah.", 25.17, True)]),
]
HOOK = dict(end=2.80, x=40, y=800, kicker="Letak kat suis saja", title="Tester Pen.", title_at=0.0,
            sub=[(G(("Ini ", False), ("spesial", True), (" punya.", False)), 1.40)])
LABELS = [  # (mula, tamat, teks)
    (2.75, 5.78, "suis"),
    (5.89, 10.15, "kotak kipas"),
    (10.25, 12.63, "paip luar"),
    (12.75, 16.98, "pen biasa"),
    (21.01, 24.23, "dua jenis"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.85, 4.49, G(("Letak kat ", False), ("suis", True))),
    (4.55, 5.78, G(("Terus ", False), ("menyala", True), (" ✓", False))),
    (5.89, 8.73, G(("Kotak ", False), ("kipas", True))),
    (8.79, 10.15, G(("Menyala ", True), ("juga ✓", False))),
    (10.25, 11.69, G(("Paip ", False), ("luar", True))),
    (11.75, 12.63, G(("Menyala", True), (" ✓", False))),
    (12.75, 14.25, G(("Pen ", False), ("biasa", True))),
    (14.31, 16.98, G(("Kena sentuh ", False), ("dawai", True), (" ✗", False))),
    (21.01, 21.93, G(("Ada ", False), ("dua jenis", True))),
    (21.99, 22.91, G(("Mata ", False), ("leper", True), (" ✓", False))),
    (22.97, 24.23, G(("Mata ", False), ("bunga", True), (" ✓", False))),
]
PANELS = [
    dict(start=17.05, end=20.99, label="tester pen", title=("Itu", "spesialnya."),
         items=[(17.58, "01", G(("Letak kat ", False), ("suis saja", True))),
                (19.01, "02", G(("Pemegang ", False), ("bergrip", True))),
                (20.29, "03", G(("Lebih ", False), ("selamat", True)))]),
]
CTA = dict(at=25.53, y=1150, kicker="LETAK KAT SUIS SAJA", name=[G(("Tester", False)), G(("Pen", True))],
           desc=G(("Pemegang bergrip. ", False), ("Mata leper & bunga", True), (".", False)),
           button="Tekan beg kuning", button_at=25.65)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = lampu menyala pada suis
    dict(at=40.0, y=1260, label="tester pen", kicker="Letak kat suis saja", name=[G(("Tester", False)), G(("Pen", True))],
         points=[G(("Mata ", False), ("leper & bunga", True))]),
    dict(at=16.1, label="cara guna", kicker="Terus menyala", name=[G(("Tester", False)), G(("Pen", True))],
         points=[G(("Suis · kotak kipas · ", False), ("paip luar", True))]),
]
