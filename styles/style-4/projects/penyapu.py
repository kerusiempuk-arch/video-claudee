# Penyapu + penyodok lipat (Drive 1-_I5vSVNhr-WxSjU7AtGiyqE0AMdwX1X)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.72),    # "Nah,"
    (5.14, 5.52),    # "Okay,"
    (10.60, 11.00),  # "Ya,"
    (18.20, 19.38),  # "Okay," + jeda
    (11.25, 11.83),  # "Kita san-" tergantung – simpan "Kita letakkan" (11.85)
    (13.66, 15.34),  # "Ini lubangnya" pertama (ulang terus) – simpan take kedua
    (31.42, 31.79),  # jeda
    (31.94, 32.46),  # "ok," (jangan kena "lagi" @32.52)
    (33.20, 33.84),  # "aa" (kita bermula 33.88)
    (41.25, 43.05),  # jeda + "Berminat" pertama (gagap, 41.9–42.6) – simpan yang kedua (43.1) terus ke "dapatkan"
]
SRC_END = 45.6
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 33.39
HEAD_Y = 165          # ada ruang atas kepala (shot lebar)
LABEL_Y = 46
PHOTO = dict(at=44.8, crop=(20, 1180, 760, 570))   # penyodok + penyapu dipegang (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.90, [("Nak", 0.00, False), ("sapu", 0.30, True)]),
    (1.84, [("kat", 0.74, False), ("rumah", 0.90, True)]),
    (3.12, [("dengan", 1.84, False), ("menggunakan", 2.22, False)]),
    (4.04, [("penyapu", 3.12, True), ("ni.", 3.82, False)]),
    (4.98, [("Lagi", 4.04, False), ("senang,", 4.28, True)]),
    (6.40, [("lagi", 4.98, False), ("memudahkan.", 5.22, True)]),
    (7.44, [("Tak", 6.52, False), ("nak", 6.56, False), ("guna,", 6.66, False)]),
    (8.50, [("kita", 7.44, False), ("boleh", 7.58, False), ("lipat.", 7.78, True)]),
    (9.41, [("Kita", 8.55, False), ("letakkan", 8.81, False)]),
    (10.23, [("kat", 9.41, False), ("belakang", 9.51, True), ("ni.", 9.99, False)]),
    (11.19, [("Ni", 10.23, False), ("lubang", 10.43, True), ("ni.", 11.05, False)]),
    (12.13, [("Kita", 11.19, False), ("boleh", 11.47, False), ("sangkut", 11.75, True)]),
    (12.89, [("kat", 12.13, False), ("dinding.", 12.31, True)]),
    (14.01, [("Bagi", 12.89, False), ("penyodok", 13.13, True), ("ni,", 13.67, False)]),
    (14.85, [("dia", 14.01, False), ("bergigi", 14.25, True)]),
    (15.89, [("macam", 14.85, False), ("ni.", 15.15, False)]),
    (17.17, [("Sekiranya", 16.01, False), ("terlekat", 16.61, False)]),
    (18.31, [("rambut", 17.17, True), ("ataupun", 17.61, False)]),
    (19.79, [("sarang", 18.31, True), ("labah-labah,", 18.73, True)]),
    (20.51, [("kita", 19.93, False), ("buat", 20.31, False)]),
    (21.79, [("macam", 20.51, False), ("tu", 20.85, False), ("saja.", 21.01, False)]),
    (22.79, [("Dia", 21.95, False), ("akan", 22.11, False), ("tanggal", 22.35, True)]),
    (24.09, [("daripada", 22.79, False), ("brus", 23.19, True), ("dia ni.", 23.55, False)]),
    (25.09, [("Lagi", 24.11, False), ("satu,", 24.29, False)]),
    (26.13, [("kita", 25.47, False), ("boleh", 25.59, False), ("lipat", 25.79, True)]),
    (27.41, [("macam", 26.13, False), ("ni,", 26.45, False), ("nak", 26.71, False)]),
    (28.89, [("cuci", 27.41, True), ("belah", 28.19, False), ("atas,", 28.63, True)]),
    (29.71, [("belah", 29.07, False), ("tingkap,", 29.13, True)]),
    (30.47, [("apa-apa", 29.71, False), ("semua", 29.97, False)]),
    (31.11, [("boleh.", 30.47, True)]),
]
HOOK = dict(end=4.00, x=40, y=110, kicker="Sapu rumah", title="Penyapu.", title_at=0.30,
            sub=[(G(("Lagi ", False), ("senang", True)), 3.12)])
LABELS = [  # (mula, tamat, teks)
    (4.04, 6.40, "kelebihan"),
    (6.52, 12.79, "simpan"),
    (24.11, 31.11, "lagi satu"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)]) – satu baris, ≤ ~16 huruf
    (4.04, 6.40, G(("Lagi ", False), ("mudah.", True))),
    (7.44, 8.14, G(("Boleh ", False), ("lipat.", True))),
    (8.55, 10.19, G(("Letak ", False), ("belakang", True), (" ✓", False))),
    (11.19, 12.79, G(("Sangkut ", False), ("dinding", True), (" ✓", False))),
    (25.47, 26.69, G(("Boleh ", False), ("lipat", True), (" ✓", False))),
    (26.71, 28.99, G(("Cuci ", False), ("atas", True), (" ✓", False))),
    (29.07, 29.94, G(("Cuci ", False), ("tingkap", True), (" ✓", False))),
    (29.97, 31.11, G(("Semua ", False), ("boleh.", True))),
]
PANELS = [  # panel navy skrin penuh + senarai 01/02/03 + gambar produk + PiP
    dict(start=12.89, end=24.04, label="penyodok", title=("Penyodok", "bergigi."),
         items=[(14.25, "01", G(("Penyodok ", False), ("bergigi", True))),
                (17.17, "02", G(("Rambut", True), (" · ", False), ("sawang", True))),
                (22.35, "03", G(("Tanggal ", False), ("dari brus", True)))]),
]
CTA = dict(at=31.11, y=1150, kicker="BOLEH LIPAT", name=[G(("Penyapu", False)), G(("Penyodok", True))],
           desc=G(("Penyodok bergigi. ", False), ("Sangkut dinding", True), (".", False)),
           button="Tekan beg kuning", button_at=31.19)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=16.8, y=640, label="boleh lipat", kicker="Lagi senang", name=[G(("Penyapu", False)), G(("Penyodok", True))],
         points=[G(("Penyodok ", False), ("bergigi", True)), G(("Sangkut ", False), ("dinding", True))]),
    dict(at=36.0, label="kegunaan", kicker="Cuci atas", name=[G(("Penyapu", False)), G(("Penyodok", True))],
         points=[G(("Boleh ", False), ("lipat", True))]),
]
