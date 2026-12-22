# Payung auto (Drive 1YfZK5nNQKJEfm8qoFIK0vkAqmvMo85Y1)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.96),    # "boleh?" (isyarat sebelum mula)
    (6.95, 7.52),    # "okay"
    (9.70, 10.52),   # "ha, ni"
    (13.62, 14.24),  # "okay"
    (15.42, 15.84),  # "ha"
    (17.24, 18.32),  # "ha"
    (20.06, 21.26),  # "ha, just"
    (22.74, 24.76),  # "okay ... ha"
    (26.74, 27.44),  # "okay"
]
SRC_END = 34.50      # "... beg kuning"
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.97
HEAD_Y = 1400         # kepala di bucu atas + pemegang close-up di tengah → tajuk bawah produk
CAPTION_Y = 1540
LABEL_Y = 46
PHOTO = dict(at=7.5, crop=(0, 0, 1080, 1560))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.55, [('Payung', 0.0, False), ('auto', 0.54, True)]),
    (2.75, [('Tekan', 1.68, True), ('saja', 2.12, False)]),
    (3.72, [('dia', 2.96, False), ('terus', 3.08, False), ('terbuka', 3.26, True)]),
    (4.34, [('macam', 3.72, False), ('ni', 4.04, False)]),
    (5.56, [('Pemegang', 4.36, True), ('dia', 4.84, False), ('tengok', 5.12, False)]),
    (6.38, [('lain', 5.6, True), ('pada', 5.74, False), ('lain', 5.98, True)]),
    (7.0, [('Kita', 6.48, False), ('boleh', 6.62, False), ('nak', 6.82, False)]),
    (7.74, [('sangkut', 7.02, True)]),
    (8.7, [('sekiranya', 7.76, False), ('kita', 8.36, False)]),
    (9.54, [('tak', 8.72, False), ('nak', 8.9, False), ('guna', 9.0, False)]),
    (10.62, [('Aku', 9.66, False), ('tutup', 9.78, True), ('tengok', 10.2, False)]),
    (11.22, [('Dia', 10.64, False), ('berlipat', 10.8, True)]),
    (12.02, [('dengan', 11.24, False), ('sendiri', 11.46, True)]),
    (12.86, [('Kemudian', 12.14, False)]),
    (13.66, [('tali', 12.88, True), ('dia', 13.3, False), ('ni', 13.42, False)]),
    (14.16, [('kita', 13.7, False), ('lilit', 13.88, True)]),
    (15.08, [('macam', 14.18, False), ('tu', 14.5, False), ('saja', 14.72, False)]),
    (16.1, [('Tengok', 15.12, False), ('senang', 15.72, True)]),
    (16.81, [('Nak', 16.14, False), ('buka', 16.24, True)]),
    (17.56, [('nak', 16.86, False), ('kemas', 16.94, True)]),
    (18.51, [('sangat', 17.7, False), ('senang', 17.9, True)]),
    (19.86, [('Ada', 18.58, False), ('pelbagai', 18.72, False), ('warna', 19.16, True)]),
]
HOOK = dict(end=2.90, x=36, y=46, kicker="Payung buka sendiri", title="auto.", title_at=0.40,
            sub=[(G(("Tekan ", True), ("saja.", False)), 1.68)])
LABELS = [
    (2.96, 4.30, "tekan saja"),
    (4.36, 9.55, "pemegang"),
    (9.66, 12.05, "tutup"),
    (12.14, 15.00, "tali"),
]
HEADLINES = [
    (3.08, 4.32, G(("Terus ", False), ("terbuka.", True))),
    (5.54, 6.60, G(("Lain ", False), ("pada lain.", True))),
    (6.62, 9.55, G(("Boleh ", False), ("sangkut", True), (" ✓", False))),
    (10.80, 12.05, G(("Lipat ", False), ("sendiri.", True))),
    (13.70, 15.00, G(("Lilit ", True), ("saja.", False))),
]
PANELS = [
    dict(start=15.10, end=19.90, label="payung ni", title=("Sangat", "senang."),
         items=[(16.24, "01", G(("Senang ", False), ("buka", True))), (16.94, "02", G(("Senang ", False), ("kemas", True))),
                (18.72, "03", G(("Pelbagai ", False), ("warna", True)))]),
]
CTA = dict(at=19.96, y=1150, kicker="TEKAN, TERUS TERBUKA", name=[G(("Payung", False)), G(("Auto", True))],
           desc=G(("Lipat sendiri. ", False), ("Pelbagai warna", True), (".", False)),
           button="Tekan beg kuning", button_at=20.50, photo_y=770)
COVERS = [  # at = masa video ASAL
    dict(at=34.4, label="tekan saja", kicker="Buka sendiri", name=[G(("Payung", False)), G(("Auto", True))],
         points=[G(("Lipat ", False), ("sendiri", True)), G(("Pelbagai ", False), ("warna", True))]),
    dict(at=7.5, label="payung ni", kicker="Sangat senang", name=[G(("Payung", False)), G(("Auto", True))],
         points=[G(("Senang buka · ", False), ("senang kemas", True))]),
]
