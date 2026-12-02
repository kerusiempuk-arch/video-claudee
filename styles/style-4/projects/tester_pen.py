# Tester Pen (Drive 1HPWFSKXbmU-gYb8o4VIINEN5FCu2AObh)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.17, 2.79),    # "okay"
    (7.64, 7.96),    # bunyi pendek antara ayat
    (10.62, 11.24),  # "okay"
    (14.22, 14.72),  # "okay"
    (42.00, 46.40),  # ambilan pertama "Dia ada dua jenis. Dia lepe, dekatlah." (simpan ambilan kedua)
    (31.12, 31.28),  # "okay"
    (37.03, 37.87),  # "okay"
    (54.60, 55.40),  # "eh"
]
TAIL = 1.0
PUNCH_Y = 0.25

END = 41.10
HEAD_Y = 800          # kepala di atas frame + punch-in → tajuk di dada
LABEL_Y = 46
PHOTO = dict(at=46.8, crop=(40, 700, 1000, 760))   # dua tester pen di tangan (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.72, [("Ini", 0.00, False), ("tester", 0.76, False), ("pen.", 1.26, True)]),
    (3.10, [("Yang", 1.72, False), ("spesialnya,", 2.24, True)]),
    (4.38, [("berbanding", 3.10, False), ("yang", 3.70, False), ("biasa", 3.88, False)]),
    (4.64, [("tu,", 4.38, False)]),
    (5.34, [("tak", 4.64, False), ("payah", 4.78, False), ("sentuh", 5.00, True)]),
    (5.66, [("dawai.", 5.34, True)]),
    (7.08, [("Dia", 5.66, False), ("dapat", 5.98, False), ("detect", 6.68, False)]),
    (7.94, [("voltage.", 7.08, True)]),
    (8.62, [("Tengok.", 7.94, False)]),
    (9.92, [("Ini", 8.62, False), ("dawai", 8.84, False), ("sahaja.", 9.30, False)]),
    (10.54, [("Aku", 9.92, False), ("letak", 10.10, False), ("pada", 10.30, False)]),
    (11.60, [("bahagian", 10.54, False), ("dawai", 10.88, False), ("elektrik", 11.14, True)]),
    (11.88, [("ni.", 11.60, False)]),
    (13.30, [("Dia", 11.88, False), ("terus", 12.30, False), ("menyala.", 12.46, True)]),
    (14.02, [("Dia", 13.30, False), ("hidup.", 13.44, True)]),
    (15.36, [("Kalau", 14.02, False), ("nak", 14.58, False), ("check", 15.18, False)]),
    (16.22, [("wire", 15.36, False), ("putus", 15.58, True), ("pun,", 16.04, False)]),
    (16.92, [("kita", 16.22, False), ("boleh", 16.48, False), ("guna", 16.68, False)]),
    (17.62, [("macam", 16.92, False), ("ni.", 17.18, False)]),
    (18.28, [("Just", 17.62, False), ("kita", 17.76, False), ("letak", 18.00, False)]),
    (18.78, [("kat", 18.28, False), ("luar,", 18.46, True)]),
    (19.72, [("kita", 18.78, False), ("gerak", 19.14, True), ("macam", 19.42, False)]),
    (20.62, [("tu", 19.72, False), ("saja.", 19.96, False)]),
    (21.72, [("Dia", 20.62, False), ("akan", 20.84, False), ("menyala.", 21.02, True)]),
    (22.06, [("Tengok,", 21.72, False)]),
    (22.84, [("aku", 22.06, False), ("cuba", 22.30, False), ("letak", 22.54, False)]),
    (23.80, [("kat", 22.84, False), ("bahagian", 23.06, False), ("suis", 23.52, True)]),
    (24.38, [("ini.", 23.80, False)]),
    (24.76, [("Tengok,", 24.38, False)]),
    (25.72, [("dah", 24.76, False), ("menyala.", 24.82, True)]),
    (26.10, [("Ini", 25.78, False), ("pun", 25.88, False), ("dah", 25.96, False)]),
    (26.74, [("menyala.", 26.10, True)]),
    (27.74, [("Kalau", 26.74, False), ("menggunakan", 26.96, False), ("tester", 27.46, False)]),
    (28.58, [("pen", 27.74, False), ("biasa,", 27.88, False)]),
    (29.14, [("dia", 28.58, False), ("kena", 28.66, False), ("sentuh", 28.82, True)]),
    (29.48, [("dawai.", 29.14, False)]),
    (29.98, [("Dia", 29.48, False), ("ada", 29.70, False), ("dua", 29.80, True)]),
    (30.54, [("jenis,", 29.98, True)]),
    (31.22, [("dia", 30.54, False), ("leper", 30.64, True), ("dan", 30.94, False)]),
    (31.86, [("dia", 31.22, False), ("bunga.", 31.44, True)]),
    (32.48, [("Dan", 31.86, False), ("dia", 32.10, False), ("pun", 32.30, False)]),
    (33.30, [("lagi", 32.48, False), ("safety.", 32.76, True)]),
    (34.38, [("Tengok", 33.30, False), ("dia", 33.68, False), ("punya", 33.82, False)]),
    (35.32, [("salut", 34.38, True), ("dia", 34.80, False), ("sampai", 35.02, False)]),
    (35.96, [("ke", 35.32, False), ("hujung.", 35.48, True)]),
    (36.94, [("Pemegang", 35.96, False), ("dia", 36.48, False), ("pun", 36.74, False)]),
    (37.84, [("sangat", 36.94, False), ("selesa,", 37.28, True)]),
    (38.85, [("tak", 37.84, False), ("licin,", 38.02, True)]),
]
HOOK = dict(end=5.60, x=40, y=620, kicker="Tak sama macam biasa", title="Tester Pen.", title_at=0.0,
            sub=[(G(("Yang ", False), ("spesialnya", True), (",", False)), 1.72),
                 (G(("tak payah ", False), ("sentuh dawai", True), (".", False)), 4.64)])
LABELS = [  # (mula, tamat, teks)
    (5.66, 13.95, "cara guna"),
    (14.02, 21.70, "wayar putus"),
    (21.72, 26.70, "suis"),
    (26.74, 29.45, "pen biasa"),
    (35.96, 38.85, "pemegang"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.66, 7.94, G(("Detect ", False), ("voltage", True))),
    (8.62, 11.88, G(("Letak pada ", False), ("dawai", True))),
    (11.88, 13.95, G(("Terus ", False), ("menyala", True), (" ✓", False))),
    (14.02, 17.60, G(("Wayar ", False), ("putus", True), ("?", False))),
    (17.62, 21.70, G(("Gerak di ", False), ("luar", True))),
    (21.72, 24.38, G(("Cuba di ", False), ("suis", True))),
    (24.38, 26.70, G(("Dah ", False), ("menyala", True), (" ✓", False))),
    (26.74, 28.58, G(("Pen ", False), ("biasa", True))),
    (28.58, 29.45, G(("Kena ", False), ("sentuh", True), (" ✗", False))),
    (35.96, 37.84, G(("Pemegang ", False), ("selesa", True))),
    (37.84, 38.85, G(("Tak ", False), ("licin", True), (" ✓", False))),
]
PANELS = [
    dict(start=29.48, end=35.92, label="tester pen", title=("Ada dua", "jenis."),
         items=[(30.54, "01", G(("Skru leper & ", False), ("bunga", True))),
                (32.48, "02", G(("Lebih ", False), ("safety", True))),
                (33.30, "03", G(("Salut sampai ", False), ("hujung", True)))]),
]
CTA = dict(at=38.92, y=1150, kicker="TAK PAYAH SENTUH DAWAI", name=[G(("Tester", False)), G(("Pen", True))],
           desc=G(("Detect voltage. ", False), ("Skru leper & bunga", True), (".", False)),
           button="Tekan beg kuning", button_at=39.05)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=60.8, label="tester pen", kicker="Tak payah sentuh dawai", name=[G(("Tester", False)), G(("Pen", True))],
         points=[G(("Detect ", False), ("voltage", True)), G(("Skru leper & ", False), ("bunga", True))]),
    dict(at=38.6, label="cara guna", kicker="Terus menyala", name=[G(("Tester", False)), G(("Pen", True))],
         points=[G(("Check ", False), ("wayar putus", True))]),
]
