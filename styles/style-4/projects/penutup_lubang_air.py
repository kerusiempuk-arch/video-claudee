# Penutup Lubang Air (Drive 1IsN6DR83kEWMJVpIXKSvdKO--Am8raC0)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.70),    # "aa"
    (2.30, 3.20),    # "aa"
    (4.30, 4.56),    # "aa"
    (7.20, 7.66),    # "aa"/"nah"
    (9.62, 12.54),   # "okey, aa, boleh buka" (ulang – simpan "ni boleh buka, boleh tutup") + "aa"
    (14.52, 14.82),  # "aa"
    (17.30, 17.62),  # "aa"
    (20.10, 20.66),  # "aa"
    (24.80, 26.10),  # "okey, aa"
    (27.10, 28.45),  # "okey"
]
SRC_END = 32.3   # selepas "beg kuning" (bunyi pendek di hujung)
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 20.27
HEAD_Y = 700          # berdiri, kepala di atas frame → tajuk di dada (produk di paras pinggang)
LABEL_Y = 46
PHOTO = dict(at=30.5, crop=(175, 1250, 640, 500))
G = lambda *p: list(p)
CAPTIONS = [
    (1.30, [("Penutup", 0.00, False), ("lubang", 0.58, True), ("air", 0.94, True)]),
    (1.88, [("Untuk", 1.32, False), ("nak", 1.74, False)]),
    (2.70, [("lebih", 1.90, False), ("selamat", 2.14, True)]),
    (4.22, [("Dia", 3.00, False), ("ada", 3.18, False), ("penutup", 3.44, True)]),
    (4.68, [("macam", 4.28, False), ("ni", 4.46, False)]),
    (5.50, [("Dia", 4.70, False), ("one", 4.94, True), ("way", 5.24, True)]),
    (6.60, [("Ni", 5.52, False), ("boleh", 5.86, False), ("buka", 6.00, True)]),
    (7.55, [("boleh", 6.70, False), ("tutup", 6.90, True)]),
    (8.45, [("Daripada", 7.64, False), ("luar", 7.84, True)]),
    (8.95, [("nak", 8.48, False), ("masuk", 8.54, True)]),
    (9.45, [("ke", 8.80, False), ("dalam", 8.98, True)]),
    (10.00, [("tak", 9.50, False), ("boleh", 9.62, True)]),
    (11.00, [("Daripada", 10.04, False), ("dalam", 10.38, True)]),
    (11.80, [("nak", 11.06, False), ("keluar", 11.18, True)]),
    (12.06, [("boleh", 11.84, True)]),
    (12.95, [("Lebih", 12.10, False), ("selamat", 12.34, True)]),
    (13.55, [("Serangga", 12.98, True)]),
    (14.70, [("binatang", 13.58, False), ("berbisa", 13.88, True)]),
    (15.00, [("tak", 14.72, False), ("dapat", 14.76, False)]),
    (15.56, [("nak", 15.02, False), ("masuk", 15.18, True)]),
    (16.02, [("Ini", 15.58, False), ("dia", 15.92, False)]),
    (16.60, [("ada", 16.04, False), ("filter", 16.16, True)]),
]
HOOK = dict(end=4.20, x=40, y=420, kicker="Penutup lubang air", title="Selamat.", title_at=0.30,
            sub=[(G(("Untuk lebih ", False), ("selamat", True), (".", False)), 1.32),
                 (G(("Ada ", False), ("penutup", True), (".", False)), 3.18)])
LABELS = [  # (mula, tamat, teks)
    (4.70, 12.06, "one way"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.70, 5.84, G(("Dia ", False), ("one way.", True))),
    (5.86, 7.55, G(("Buka ", False), ("& tutup", True), (" ✓", False))),
    (7.64, 9.98, G(("Luar → ", False), ("dalam", True), (" ✗", False))),
    (10.04, 12.06, G(("Dalam → ", False), ("luar", True), (" ✓", False))),
]
PANELS = [
    dict(start=12.10, end=16.62, label="tak dapat masuk", title=("Lebih", "selamat."),
         items=[(12.98, "01", "Serangga"), (13.58, "02", G(("Binatang ", False), ("berbisa", True))),
                (16.16, "03", G(("Ada ", False), ("filter", True)))]),
]
CTA = dict(at=16.62, y=1150, kicker="LEBIH SELAMAT", name=[G(("Penutup", False)), G(("Lubang Air", True))],
           desc=G(("One way. ", False), ("Ada filter", True), (".", False)),
           button="Tekan beg kuning", button_at=17.54)
COVERS = [  # at = masa video ASAL
    dict(at=30.5, y=600, label="one way", kicker="Lebih selamat", name=[G(("Penutup", False)), G(("Lubang Air", True))],
         points=[G(("Serangga ", False), ("tak masuk", True)), G(("Ada ", False), ("filter", True))]),
    dict(at=24.0, y=1250, label="ada filter", kicker="Dia one way", name=[G(("Penutup", False)), G(("Lubang Air", True))],
         points=[G(("Binatang berbisa ", False), ("tak masuk", True))]),
]
