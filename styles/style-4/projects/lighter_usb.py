# Lighter USB (Drive 1c0JQfU75riziu-VgO_HxWC8TnsrfwTfJ)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.36),    # "ah"
    (4.66, 5.40),    # tangan tutup kamera, senyap
    (7.22, 7.62),    # "okay"
    (18.50, 19.45),  # senyap + "aa" sebelum demo
    (19.95, 21.75),  # jeda demo tolak suis antara "pakai" … "USB"
    (22.45, 24.40),  # "okay" + senyap sebelum CTA
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 20.66
HEAD_Y = 80
LABEL_Y = 46
PHOTO = dict(at=8.5, crop=(330, 900, 520, 400))   # lighter emas di tangan (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.44, [("Tengok,", 0.00, False)]),
    (1.62, [("nampak", 0.46, False), ("lebih", 0.78, False), ("eksklusif,", 1.04, True)]),
    (2.50, [("lebih", 1.72, False), ("menarik.", 1.84, True)]),
    (3.74, [("Ini", 2.58, False), ("yang", 2.72, False), ("biasa.", 3.00, False)]),
    (5.10, [("Ini", 3.78, False), ("adalah", 4.06, False), ("lighter.", 4.40, True)]),
    (6.40, [("Ini", 5.16, False), ("pakai", 5.56, False), ("elektrik", 5.84, True)]),
    (7.80, [("ataupun", 6.40, False), ("lighter", 6.76, False), ("USB.", 7.08, True)]),
    (9.30, [("Ini", 7.98, False), ("pakai", 8.20, False), ("gas.", 8.56, True)]),
    (10.36, [("Udara", 9.42, False), ("berangin,", 9.70, True)]),
    (11.20, [("tangan", 10.42, False), ("basah,", 10.64, True)]),
    (12.40, [("habis", 11.24, False), ("gas,", 11.42, True), ("dia", 11.78, False), ("tak", 11.86, False), ("hidup.", 12.02, False)]),
    (13.95, [("Ini", 12.52, False), ("tak", 12.68, False), ("ada", 12.86, False), ("masalah", 13.00, True), ("semua", 13.42, False), ("itu.", 13.70, False)]),
    (15.10, [("Kita", 14.02, False), ("cas", 14.28, True), ("saja.", 14.54, False)]),
    (16.40, [("Pakai", 15.40, False), ("USB.", 15.74, True)]),
]
HOOK = dict(end=2.50, x=40, y=110, kicker="Lighter tanpa gas", title="Lighter.", title_at=0.0,
            sub=[(G(("Lebih ", False), ("eksklusif", True), (",", False)), 0.78),
                 (G(("lebih ", False), ("menarik", True), (".", False)), 1.72)])
LABELS = [  # (mula, tamat, teks)
    (2.58, 7.90, "beza dia"),
    (7.98, 9.40, "lighter gas"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.58, 3.74, G(("Yang ", False), ("biasa", True))),
    (3.78, 5.10, G(("Lighter ", False), ("USB", True))),
    (5.16, 7.90, G(("Pakai ", False), ("elektrik", True))),
    (7.98, 9.38, G(("Pakai ", False), ("gas", True))),
    (9.42, 10.40, G(("Angin", True), (" ✗", False))),
    (10.42, 11.20, G(("Tangan ", False), ("basah", True), (" ✗", False))),
    (11.24, 12.45, G(("Habis ", False), ("gas", True), (" ✗", False))),
]
PANELS = [
    dict(start=12.50, end=16.45, label="lighter usb", title=("Tak ada", "masalah."),
         items=[(13.00, "01", G(("Tak takut ", False), ("angin", True))),
                (13.42, "02", G(("Tak perlu ", False), ("gas", True))),
                (14.28, "03", G(("Cas guna ", False), ("USB", True)))]),
]
CTA = dict(at=16.60, y=1150, kicker="TANPA GAS", name=[G(("Lighter", False)), G(("USB", True))],
           desc=G(("Nampak eksklusif. ", False), ("Cas USB", True), (".", False)),
           button="Tekan beg kuning", button_at=17.90)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=8.5, label="tanpa gas", kicker="Lebih eksklusif", name=[G(("Lighter", False)), G(("USB", True))],
         points=[G(("Tak takut ", False), ("angin", True)), G(("Cas guna ", False), ("USB", True))]),
    dict(at=26.5, label="lighter usb", kicker="Tak perlu gas", name=[G(("Lighter", False)), G(("USB", True))],
         points=[G(("Pakai ", False), ("elektrik", True))]),
]
