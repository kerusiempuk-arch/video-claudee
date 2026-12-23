# Pisau Pengupas / Peeler (Drive 1CUsrRHb3RetV4OI4tFTOGaBeVYXUAPZ7)
REMOVE = [
    (0.00, 1.26),    # "okay" + jeda sebelum "Nak kupas"
    (9.06, 9.56),    # "okay" sebelum "Besi dia"
    (21.74, 22.80),  # "okay" sebelum "Harga"
    (24.60, 25.24),  # "haa" sebelum "Berminat"
    (26.64, 27.12),  # "pemot…" (gagap) – simpan "pengupas"
]
SRC_END = 31.15
TAIL = 1.0
PUNCH_Y = 0.25
END = 22.65
HEAD_Y = 1400         # alat dipegang di dada/pinggang (sampai y ~1330) → tajuk di bawah alat
LABEL_Y = 46
CAPTION_Y = 1580
PHOTO = dict(at=4.0, crop=(250, 500, 560, 425))   # pisau pengupas, bilah nampak (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [
    (1.56, [("Nak", 0.00, False), ("kupas", 0.32, True), ("kulit", 0.80, False), ("buah,", 1.16, False)]),
    (2.70, [("nak", 1.68, False), ("potong", 1.78, True), ("buah,", 2.18, False)]),
    (4.24, [("nak", 2.78, False), ("buka", 2.82, False), ("tudung", 3.16, False), ("botol,", 3.46, True)]),
    (5.10, [("semua", 4.36, False), ("boleh", 4.42, True)]),
    (6.38, [("dengan", 5.18, False), ("pisau", 5.48, False), ("pengupas", 5.82, True)]),
    (7.50, [("ataupun", 6.40, False), ("peeler", 6.80, True), ("ni.", 7.22, False)]),
    (8.92, [("Besi", 7.60, False), ("dia", 7.88, False), ("tengok,", 8.08, False), ("tebal.", 8.44, True)]),
    (9.92, [("Susah", 8.96, False), ("nak", 9.28, False), ("bengkok.", 9.44, True)]),
    (11.40, [("Dan", 9.96, False), ("dia", 10.16, False), ("pun", 10.34, False), ("sangat", 10.50, False), ("tajam,", 10.82, True)]),
    (12.26, [("tak", 11.46, False), ("berkarat.", 11.54, True)]),
    (13.86, [("Pemegang", 12.34, False), ("dia", 12.70, False), ("sangat", 12.96, False), ("selesa.", 13.28, True)]),
    (14.86, [("Dia", 13.94, False), ("melengkung", 14.08, True), ("sikit.", 14.50, False)]),
    (15.96, [("Macam", 14.94, False), ("ni,", 15.00, False), ("kita", 15.28, False), ("pegang,", 15.50, False)]),
    (16.70, [("jadi", 15.98, False), ("kuat.", 16.32, True)]),
    (18.44, [("Harga", 16.74, False), ("sangat-sangat", 17.28, False), ("berbaloi.", 17.84, True)]),
]
HOOK = dict(end=2.70, x=40, y=1120, kicker="Untuk dapur", title="Pengupas.", title_at=0.0,
            sub=[(G(("Kupas ", False), ("kulit", True)), 0.32),
                 (G((" · potong ", False), ("buah", True)), 1.78)])
LABELS = [
    (2.78, 5.10, "kegunaan"),
    (5.18, 7.50, "alat ni"),
    (12.34, 16.68, "pemegang"),
    (16.74, 18.44, "harga"),
]
HEADLINES = [
    (2.78, 4.32, G(("Buka ", False), ("botol", True), (" ✓", False))),
    (4.36, 5.14, G(("Semua ", False), ("boleh.", True))),
    (5.18, 6.38, G(("Pisau ", False), ("pengupas", True))),
    (6.42, 7.50, G(("Atau ", False), ("peeler", True))),
    (12.34, 13.90, G(("Sangat ", False), ("selesa.", True))),
    (13.94, 15.24, G(("Melengkung ", False), ("sikit", True))),
    (15.28, 16.70, G(("Pegang ", False), ("kuat.", True))),
    (16.74, 18.44, G(("Sangat ", False), ("berbaloi.", True))),
]
PANELS = [
    dict(start=7.56, end=12.28, label="pisau pengupas", title=("Besi dia", "tebal."),
         items=[(8.96, "01", G(("Susah ", False), ("bengkok", True))),
                (10.50, "02", G(("Sangat ", False), ("tajam", True))),
                (11.46, "03", G(("Tak ", False), ("berkarat", True)))]),
]
CTA = dict(at=18.50, y=1150, kicker="KUPAS & POTONG", name=[G(("Pisau", False)), G(("Pengupas", True))],
           desc=G(("Besi tebal, tajam. ", False), ("Tak berkarat", True), (".", False)),
           button="Tekan beg kuning", button_at=20.10, photo_y=860)
COVERS = [
    dict(at=28.0, label="untuk dapur", kicker="Kupas & potong", name=[G(("Pisau", False)), G(("Pengupas", True))],
         points=[G(("Besi ", False), ("tebal", True)), G(("Tak ", False), ("berkarat", True))]),
    dict(at=4.0, label="pisau pengupas", kicker="Semua boleh", name=[G(("Pisau", False)), G(("Pengupas", True))],
         points=[G(("Pemegang ", False), ("selesa", True))]),
]
