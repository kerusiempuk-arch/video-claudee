# Penyapu + penyodok lipat (Drive 1-_I5vSVNhr-WxSjU7AtGiyqE0AMdwX1X)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.72),    # "Nah,"
    (5.14, 5.52),    # "Okay,"
    (10.60, 11.00),  # "Ya,"
    (18.20, 19.38),  # "Okay," + jeda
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
END = 33.78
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
    (8.60, [("kita", 7.44, False), ("boleh", 7.58, False), ("lipat.", 7.78, True)]),
    (9.92, [("Kita", 8.72, False), ("letakkan", 9.32, False)]),
    (10.74, [("kat", 9.92, False), ("belakang", 10.02, True), ("ni.", 10.50, False)]),
    (11.70, [("Ni", 10.74, False), ("lubang", 10.94, True), ("ni.", 11.56, False)]),
    (12.64, [("Kita", 11.70, False), ("boleh", 11.98, False), ("sangkut", 12.26, True)]),
    (13.40, [("kat", 12.64, False), ("dinding.", 12.82, True)]),
    (14.52, [("Bagi", 13.40, False), ("penyodok", 13.64, True), ("ni,", 14.18, False)]),
    (15.36, [("dia", 14.52, False), ("bergigi", 14.76, True)]),
    (16.40, [("macam", 15.36, False), ("ni.", 15.66, False)]),
    (17.68, [("Sekiranya", 16.52, False), ("terlekat", 17.12, False)]),
    (18.82, [("rambut", 17.68, True), ("ataupun", 18.12, False)]),
    (20.30, [("sarang", 18.82, True), ("labah-labah,", 19.24, True)]),
    (21.02, [("kita", 20.44, False), ("buat", 20.82, False)]),
    (22.30, [("macam", 21.02, False), ("tu", 21.36, False), ("saja.", 21.52, False)]),
    (23.30, [("Dia", 22.46, False), ("akan", 22.62, False), ("tanggal", 22.86, True)]),
    (24.60, [("daripada", 23.30, False), ("brus", 23.70, True), ("dia ni.", 24.06, False)]),
    (25.60, [("Lagi", 24.62, False), ("satu,", 24.80, False)]),
    (26.64, [("kita", 25.98, False), ("boleh", 26.10, False), ("lipat", 26.30, True)]),
    (27.92, [("macam", 26.64, False), ("ni,", 26.96, False), ("nak", 27.22, False)]),
    (29.40, [("cuci", 27.92, True), ("belah", 28.70, False), ("atas,", 29.14, True)]),
    (30.22, [("belah", 29.58, False), ("tingkap,", 29.64, True)]),
    (30.98, [("apa-apa", 30.22, False), ("semua", 30.48, False)]),
    (31.62, [("boleh.", 30.98, True)]),
]
HOOK = dict(end=4.00, x=40, y=110, kicker="Sapu rumah", title="Penyapu.", title_at=0.30,
            sub=[(G(("Lagi ", False), ("senang", True)), 3.12)])
LABELS = [  # (mula, tamat, teks)
    (4.04, 6.40, "kelebihan"),
    (6.52, 13.30, "simpan"),
    (24.62, 31.62, "lagi satu"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)]) – satu baris, ≤ ~16 huruf
    (4.04, 6.40, G(("Lagi ", False), ("mudah.", True))),
    (7.44, 8.65, G(("Boleh ", False), ("lipat.", True))),
    (8.72, 10.70, G(("Letak ", False), ("belakang", True), (" ✓", False))),
    (11.70, 13.30, G(("Sangkut ", False), ("dinding", True), (" ✓", False))),
    (25.98, 27.20, G(("Boleh ", False), ("lipat", True), (" ✓", False))),
    (27.22, 29.50, G(("Cuci ", False), ("atas", True), (" ✓", False))),
    (29.58, 30.45, G(("Cuci ", False), ("tingkap", True), (" ✓", False))),
    (30.48, 31.62, G(("Semua ", False), ("boleh.", True))),
]
PANELS = [  # panel navy skrin penuh + senarai 01/02/03 + gambar produk + PiP
    dict(start=13.40, end=24.55, label="penyodok", title=("Penyodok", "bergigi."),
         items=[(14.76, "01", G(("Penyodok ", False), ("bergigi", True))),
                (17.68, "02", G(("Rambut", True), (" · ", False), ("sawang", True))),
                (22.86, "03", G(("Tanggal ", False), ("dari brus", True)))]),
]
CTA = dict(at=31.62, y=1150, kicker="BOLEH LIPAT", name=[G(("Penyapu", False)), G(("Penyodok", True))],
           desc=G(("Penyodok bergigi. ", False), ("Sangkut dinding", True), (".", False)),
           button="Tekan beg kuning", button_at=31.70)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=44.8, label="boleh lipat", kicker="Lagi senang", name=[G(("Penyapu", False)), G(("Penyodok", True))],
         points=[G(("Penyodok ", False), ("bergigi", True)), G(("Sangkut ", False), ("dinding", True))]),
    dict(at=36.0, label="kegunaan", kicker="Cuci atas", name=[G(("Penyapu", False)), G(("Penyodok", True))],
         points=[G(("Boleh ", False), ("lipat", True))]),
]
