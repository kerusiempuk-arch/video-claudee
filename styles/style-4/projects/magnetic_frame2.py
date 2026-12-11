# Magnetic Frame A4 – banding frame lama vs baru (Drive 1x7Xier2dWFn6xxV1ckT7uNR4yFMJuXMy)
REMOVE = [
    (5.99, 6.21),    # "okay"
    (7.66, 8.74),    # "okay, frame ini" (mula semula – simpan "Frame ini sesuai…")
    (12.88, 13.52),  # "aa" (+ "macam")
    (13.64, 14.28),  # "aku," gagap
    (17.25, 17.45),  # "okay"
    (19.69, 19.89),  # "aa"
    (23.11, 23.41),  # "aa"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 29.62
HEAD_Y = 105
LABEL_Y = 46
PHOTO = dict(at=2.6, crop=(170, 1130, 660, 500))   # frame magnet gold dipegang di dada
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.50, [("Ini", 0.00, False), ("frame", 0.66, False), ("lama", 1.10, True)]),
    (3.30, [("ini", 1.92, False), ("frame", 2.44, False), ("baru", 2.92, True)]),
    (4.47, [("Kalau", 3.62, False), ("jatuh", 3.98, True)]),
    (5.14, [("dia", 4.48, False), ("rosak", 4.70, True)]),
    (6.40, [("Pecah", 5.32, True), ("ke", 5.80, False), ("apa", 5.92, False), ("semua", 6.06, False)]),
    (7.86, [("Frame", 6.74, False), ("ini", 6.86, False), ("sesuai", 7.26, True)]),
    (9.10, [("untuk", 7.84, False), ("letak", 8.28, False), ("gambar", 8.48, True)]),
    (10.10, [("untuk", 9.16, False), ("letak", 9.46, False), ("sijil", 9.68, True)]),
    (11.20, [("Aku", 10.28, False), ("bagi", 10.52, False), ("anak", 10.98, True)]),
    (12.70, [("untuk", 11.42, False), ("dia", 11.76, False), ("letak", 11.94, False), ("sijil", 12.12, True)]),
    (13.68, [("Frame", 13.06, False), ("ini", 13.34, False)]),
    (14.50, [("dia", 13.86, False), ("bermagnet", 13.96, True)]),
    (15.50, [("Contoh", 14.54, False), ("aku", 15.06, False), ("letak", 15.24, False)]),
    (16.48, [("sijil", 15.50, True), ("anak", 15.88, False), ("aku", 16.18, False)]),
    (17.55, [("Nak", 16.54, False), ("buka", 16.64, False), ("pun", 16.98, False), ("senang", 17.12, True)]),
    (18.95, [("kita", 17.60, False), ("tanggal", 17.80, True), ("macam", 18.16, False), ("tu", 18.42, False), ("saja", 18.64, False)]),
    (19.94, [("Dia", 19.24, False), ("melekat", 19.40, True)]),
    (21.28, [("Ada", 19.98, False), ("beberapa", 20.38, False), ("color", 20.90, True)]),
    (22.36, [("Yang", 21.34, False), ("aku", 21.56, False), ("pilih", 21.80, False), ("ni", 22.10, False)]),
    (23.18, [("warna", 22.58, False), ("gold", 22.90, True)]),
    (24.45, [("Ada", 23.38, False), ("lagi", 23.56, False), ("warna", 23.80, False), ("lain-lain", 24.02, True)]),
    (26.10, [("Saiz", 24.66, False), ("dia", 24.98, False), ("A4", 25.24, True)]),
]
HOOK = dict(end=3.40, x=300, y=30, kicker="Frame lama vs baru", title="Magnetic.", title_at=0.30,
            sub=[(G(("Yang ", False), ("lama", True), (" vs", False)), 0.66),
                 (G(("yang ", False), ("baru", True), (".", False)), 2.44)])
LABELS = [  # (mula, tamat, teks)
    (3.62, 6.40, "frame lama"),
    (6.74, 12.70, "kegunaan"),
    (19.98, 26.10, "pilihan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.98, 5.14, G(("Jatuh ", False), ("rosak", True), (" ✗", False))),
    (5.32, 6.42, G(("Pecah", True), (" ✗", False))),
    (6.86, 8.46, G(("Sangat ", False), ("sesuai.", True))),
    (8.48, 9.14, G(("Gambar", True), (" ✓", False))),
    (9.68, 12.70, G(("Sijil ", False), ("anak", True), (" ✓", False))),
    (20.38, 22.50, G(("Beberapa ", False), ("warna", True))),
    (22.58, 23.36, G(("Warna ", False), ("gold", True), (" ✓", False))),
    (23.38, 24.60, G(("Warna ", False), ("lain", True), (" ✓", False))),
    (24.66, 26.12, G(("Saiz ", False), ("A4.", True))),
]
PANELS = [
    dict(start=13.06, end=19.94, label="frame baru", title=("Dia", "bermagnet."),
         items=[(13.96, "01", "Bermagnet"), (16.64, "02", G(("Senang ", False), ("buka", True))),
                (17.80, "03", "Tanggal & lekat")]),
]
CTA = dict(at=26.30, y=1150, kicker="BINGKAI MAGNET", name=[G(("Magnetic", False)), G(("Frame", True))],
           desc=G(("Saiz A4. ", False), ("Senang buka", True), (" · pelbagai warna.", False)),
           button="Tekan beg kuning", button_at=26.90)
COVERS = [  # at = masa video ASAL
    dict(at=2.6, label="frame baru", kicker="Tak pecah, tak rosak", name=[G(("Magnetic", False)), G(("Frame", True))],
         points=[G(("Saiz ", False), ("A4", True)), G(("Senang ", False), ("buka", True))]),
    dict(at=33.0, label="saiz A4", kicker="Letak gambar & sijil", name=[G(("Magnetic", False)), G(("Frame", True))],
         points=[G(("Bermagnet · ", False), ("senang buka", True))]),
]
