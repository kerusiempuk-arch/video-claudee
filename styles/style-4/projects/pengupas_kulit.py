# Pengupas Kulit (Drive 1vbhXXLZLrAh39ToJYyFrQ0eI9cLpWPx3)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (6.65, 7.75),    # ambilan tergantung "dia termasuk, apa ni?" (simpan ambilan lengkap)
    (20.36, 20.64),  # gagap "dia, dia" – buang "dia" pertama (yang kedua terus ke "melengkung")
    (23.12, 24.25),  # "haa" + jeda
]
SRC_END = 28.30
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.16
HEAD_Y = 820          # duduk, muka di tengah-atas → tajuk bawah dagu
LABEL_Y = 46
CAPTION_Y = 1640      # bawah tangan/produk
PHOTO = dict(at=21.4, crop=(60, 780, 700, 520))   # pengupas di tangan kiri (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.28, [("Nak", 0.00, False), ("kupas", 0.30, True), ("kulit", 0.86, False)]),
    (2.46, [("carrot,", 1.28, True), ("tengok.", 2.22, False)]),
    (3.00, [("Aku", 2.50, False), ("buat", 2.66, False)]),
    (4.00, [("senang", 2.90, True), ("saja.", 3.48, False)]),
    (5.12, [("Berbanding", 4.10, False), ("kalau", 4.56, False)]),
    (6.20, [("pisau", 4.78, False), ("biasa,", 5.12, True)]),
    (7.62, [("dia", 6.34, False), ("jadi", 7.14, False), ("lebih", 7.36, False)]),
    (8.95, [("dalam", 7.62, True), ("semua.", 8.34, False)]),
    (9.75, [("Dengan", 9.10, False), ("ini,", 9.28, False)]),
    (10.70, [("dia", 9.78, False), ("akan", 9.92, False), ("jadi", 10.06, False), ("lebih", 10.42, False)]),
    (11.50, [("sekata.", 10.70, True)]),
    (12.28, [("Senang", 11.62, False), ("nak", 11.84, False), ("buat.", 12.04, False)]),
    (12.85, [("Pisau", 12.28, False)]),
    (13.64, [("sangat", 12.88, False), ("tajam.", 13.18, True)]),
    (14.48, [("Selain", 13.68, False), ("nak", 13.90, False), ("kupas", 14.10, False)]),
    (15.30, [("kulit,", 14.48, True)]),
    (15.98, [("kita", 15.38, False), ("nak", 15.54, False), ("buka", 15.70, False)]),
    (17.10, [("tudung", 15.98, True), ("botol", 16.26, True), ("pun", 16.58, False), ("boleh.", 16.74, False)]),
    (17.70, [("Pemegang", 17.22, False), ("dia", 17.58, False)]),
    (18.66, [("melengkung", 17.70, True), ("macam", 18.16, False), ("ni.", 18.46, False)]),
    (19.85, [("Pegang", 18.72, False), ("lagi", 18.96, False), ("selesa.", 19.18, True)]),
    (21.35, [("Tak", 19.94, False), ("tergelincir.", 20.10, True)]),
]
HOOK = dict(end=4.00, x=40, y=420, kicker="Kupas kulit", title="Pengupas.", title_at=0.0,
            sub=[(G(("Kupas ", False), ("carrot", True), (" · ", False)), 0.86),
                 (G(("Senang ", True), ("saja.", False)), 2.90)])
LABELS = [  # (mula, tamat, teks)
    (4.10, 8.80, "berbanding"),
    (13.68, 17.10, "selain kupas"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.10, 6.30, G(("Pisau ", False), ("biasa", True))),
    (6.34, 8.80, G(("Kupas ", False), ("dalam", True), (" ✗", False))),
    (9.10, 11.55, G(("Lebih ", False), ("sekata.", True))),
    (11.62, 13.64, G(("Sangat ", False), ("tajam.", True))),
    (13.68, 15.34, G(("Kupas ", False), ("kulit", True), (" ✓", False))),
    (15.38, 17.10, G(("Buka ", False), ("tudung", True), (" ✓", False))),
]
PANELS = [
    dict(start=17.22, end=21.35, label="pemegang", title=("Pegang", "selesa."),
         items=[(17.70, "01", G(("Pemegang ", False), ("melengkung", True))),
                (18.72, "02", G(("Lagi ", False), ("selesa", True))),
                (19.94, "03", G(("Tak ", False), ("tergelincir", True)))]),
]
CTA = dict(at=21.45, y=1150, kicker="KUPAS KULIT", name=[G(("Pengupas", False)), G(("Kulit", True))],
           desc=G(("Pisau tajam. ", False), ("Lebih sekata", True), (".", False)),
           button="Tekan beg kuning", button_at=21.75)
COVERS = [  # at = masa ASAL
    dict(at=26.9, label="pengupas", kicker="Kupas kulit", name=[G(("Pengupas", False)), G(("Kulit", True))],
         points=[G(("Pisau ", False), ("tajam", True)), G(("Lebih ", False), ("sekata", True))]),
    dict(at=12.0, label="kupas carrot", kicker="Senang saja", name=[G(("Pengupas", False)), G(("Kulit", True))],
         points=[G(("Pegang ", False), ("selesa", True))]),
]
