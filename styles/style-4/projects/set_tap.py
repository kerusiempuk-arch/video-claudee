# Set Mata Tap (Drive 1qb-vhUim-qcw2i2mn77YsCB7XYpmdrde)
# RAW untuk build.py + cover.py = work/set_tap/raw_blur.mp4 (tulisan baju dikaburkan: tools/blur_shirt_set_tap.py)
REMOVE = [
    (0.0, 2.60),     # senyap + "Haa" sebelum "Thread dah loose" (plat motor pun hanya nampak di sini)
    (16.44, 16.98),  # "Haa," sebelum "dia dah bagi"
    (18.76, 18.98),  # jeda sebelum "Ada pelbagai saiz"
    (23.84, 25.08),  # jeda + bunyi pendek selepas "M12"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.88
HEAD_Y = 640           # kepala di atas frame, mata tap dipegang di dada (~1000) → tajuk di antaranya
LABEL_Y = 730          # bawah tajuk (atas frame kena rambut/muka)
PHOTO = dict(at=21.0, crop=(0, 380, 1080, 830))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.24, [("Thread", 0.05, True), ("dah", 0.40, False), ("loose", 0.64, True)]),
    (3.40, [("ataupun", 1.24, False), ("ada", 2.32, False), ("nut", 2.84, False), ("atau", 2.94, False), ("skru", 3.18, True)]),
    (4.70, [("yang", 3.40, False), ("dah", 3.62, False), ("patah", 3.84, True), ("kat", 4.14, False), ("dalam", 4.30, False), ("ni", 4.46, False)]),
    (6.36, [("kita", 4.74, False), ("boleh", 4.96, False), ("buka", 5.16, True), ("pakai", 5.56, False), ("ni", 5.94, False)]),
    (7.95, [("Tak", 6.42, False), ("payah", 6.52, False), ("nak", 6.78, False), ("pergi", 7.00, False), ("kedai", 7.18, True)]),
    (9.46, [("nak", 8.02, False), ("welding", 8.16, True), ("nak", 8.80, False), ("buka", 8.88, False)]),
    (10.60, [("Dengan", 9.52, False), ("ada", 9.78, False), ("alat", 9.98, True), ("ni", 10.28, False)]),
    (11.44, [("lagi", 10.72, False), ("senang", 10.82, True)]),
    (12.50, [("lagi", 11.48, False), ("memudahkan", 11.66, True)]),
    (13.54, [("Buat", 12.56, False), ("sendiri", 12.78, True), ("saja", 13.20, False)]),
    (15.40, [("Dia", 13.60, False), ("dah", 13.74, False), ("bagi", 13.88, False), ("complete", 14.24, True), ("set", 14.64, True), ("macam", 14.84, False), ("ni", 15.14, False)]),
    (16.64, [("Ada", 15.44, False), ("pelbagai", 15.78, False), ("saiz", 16.20, True)]),
    (17.58, [("daripada", 16.68, False), ("saiz", 16.98, False), ("6", 17.24, True)]),
    (19.70, [("sampai", 17.58, False), ("saiz", 18.20, False), ("M12", 18.88, True)]),
    (21.30, [("Barang", 19.96, False), ("heavy", 20.40, True), ("duty", 20.78, True)]),
]
HOOK = dict(end=4.68, x=40, y=110, kicker="Baiki motor sendiri", title="Skru patah?", title_at=0.30,
            sub=[(G(("Thread ", False), ("loose", True), (",", False)), 0.40), (G(("nut atau skru ", False), ("patah", True), (".", False)), 2.84)])
LABELS = [  # (mula, tamat, teks)
    (6.42, 9.46, "tak payah"),
    (9.52, 13.54, "dengan alat ni"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.74, 6.36, G(("Boleh ", False), ("buka", True), (" ✓", False))),
    (6.78, 7.98, G(("Pergi ", False), ("kedai", True), (" ✗", False))),
    (8.02, 9.46, G(("Nak ", False), ("welding", True), (" ✗", False))),
    (10.72, 12.50, G(("Lagi ", False), ("senang.", True))),
    (12.56, 13.54, G(("Buat ", False), ("sendiri.", True))),
    (14.10, 15.42, G(("Complete ", False), ("set.", True))),
]
PANELS = [
    dict(start=15.46, end=21.38, label="dalam set ni", title=("Pelbagai", "saiz."),
         items=[(16.98, "01", G(("Dari saiz ", False), ("6", True))), (18.20, "02", G(("Sampai saiz ", False), ("M12", True))),
                (20.40, "03", G(("Heavy ", False), ("duty", True)))]),
]
CTA = dict(at=21.38, y=1150, kicker="BAIKI SENDIRI", name=[G(("Set Mata", False)), G(("Tap", True))],
           desc=G(("Heavy duty. ", False), ("Tak berkarat", True), (".", False)), button="Tekan beg kuning", button_at=21.78)
COVERS = [  # at = masa video ASAL
    dict(at=28.5, y=600, label="complete set", kicker="Skru patah? Thread loose?", name=[G(("Set Mata", False)), G(("Tap", True))],
         points=[G(("Buat ", False), ("sendiri", True), (" saja", False))]),
    dict(at=21.0, label="saiz 6 – M12", kicker="Skru patah? Thread loose?", name=[G(("Set Mata", False)), G(("Tap", True))],
         points=[G(("Heavy duty, ", False), ("tak berkarat", True))]),
]
