# Aluminium Foil Storage Bag (Drive 1qXL9QmQlrGohaGRcMr05tci_mencli6v)
REMOVE = [
    (5.58, 6.41),    # jeda "saiz S … 10"
    (8.04, 8.32),    # "dah," (gagap)
    (9.42, 9.94),    # "okay. Ha,"
    (15.30, 16.10),  # "Okay."
    (21.20, 22.40),  # "aaa"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 28.09
HEAD_Y = 640           # kepala di bucu atas frame → tajuk paras dada
LABEL_Y = 46
CAPTION_Y = 1640       # produk dipegang paras pinggang → kapsyen di bawahnya
PHOTO = dict(at=2.5, crop=(420, 1080, 660, 500))   # pek "Aluminium Foil Storage Bag"
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.98, [("Saiz", 0.00, False), ("M", 0.88, True), ("10", 1.18, False), ("pieces", 1.54, False)]),
    (3.74, [("saiz", 2.12, False), ("L", 2.42, True), ("10", 2.84, False), ("pieces", 3.26, False)]),
    (5.90, [("dan", 4.02, False), ("saiz", 4.08, False), ("S", 4.40, True), ("10", 4.90, False), ("pieces", 5.46, False)]),
    (6.70, [("Aku", 5.94, False), ("dah", 6.16, False), ("buka", 6.30, False)]),
    (7.64, [("dah", 6.76, False), ("guna", 6.88, True), ("dah", 7.36, False)]),
    (9.14, [("Sangat", 7.72, False), ("berpuas", 8.16, True), ("hati", 8.50, True)]),
    (10.20, [("Simpan", 9.36, False), ("sayur", 9.50, True)]),
    (11.50, [("cili", 10.24, True), ("apa", 10.78, False), ("semua", 10.96, False)]),
    (12.90, [("Lebih", 11.72, False), ("tahan", 12.18, True), ("lama", 12.44, True)]),
    (14.00, [("Yang", 13.08, False), ("lagi", 13.24, False), ("besar", 13.58, True)]),
    (15.46, [("boleh", 14.32, False), ("nak", 14.40, False), ("simpan", 14.62, False), ("ikan", 14.92, True)]),
    (17.00, [("ataupun", 15.46, False), ("nak", 15.82, False), ("simpan", 16.00, False), ("ayam", 16.28, True)]),
    (18.00, [("Setiap", 17.16, False), ("beg", 17.52, False), ("ni", 17.62, False)]),
    (19.20, [("jenis", 17.98, False), ("yang", 18.32, False), ("berlainan", 18.48, True)]),
    (20.66, [("Makanan", 19.28, False), ("lebih", 19.92, False), ("bersih", 20.20, True)]),
    (21.80, [("lebih", 20.76, False), ("sihat", 21.02, True)]),
]
HOOK = dict(end=5.90, x=40, y=640, kicker="Aluminium foil", title="Storage Bag.", title_at=0.30,
            sub=[(G(("Saiz ", False), ("M", True)), 0.88), (G(("· ", False), ("L", True)), 2.42),
                 (G(("· ", False), ("S", True), (" – 10 pieces", False)), 4.40)])
LABELS = [  # (mula, tamat, teks)
    (5.94, 9.20, "dah guna"),
    (9.36, 17.10, "kegunaan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (6.76, 7.70, G(("Dah ", False), ("guna", True), (" ✓", False))),
    (7.72, 9.25, G(("Berpuas ", False), ("hati.", True))),
    (9.36, 10.20, G(("Sayur", True), (" ✓", False))),
    (10.24, 11.65, G(("Cili", True), (" ✓", False))),
    (11.72, 13.05, G(("Tahan ", False), ("lama.", True))),
    (14.92, 16.25, G(("Ikan", True), (" ✓", False))),
    (16.28, 17.12, G(("Ayam", True), (" ✓", False))),
]
PANELS = [
    dict(start=17.16, end=21.80, label="setiap beg", title=("Jenis", "berlainan."),
         items=[(17.98, "01", G(("Saiz ", False), ("M · L · S", True))), (20.20, "02", "Lebih bersih"),
                (21.02, "03", "Lebih sihat")]),
]
CTA = dict(at=21.92, y=1150, kicker="BEG SIMPAN MAKANAN", name=[G(("Aluminium Foil", False)), G(("Storage Bag", True))],
           desc=G(("Saiz M · L · S. ", False), ("10 pieces", True), (" setiap saiz.", False)),
           button="Tekan beg kuning", button_at=22.40)
COVERS = [  # at = masa video ASAL
    dict(at=2.5, label="saiz M · L · S", kicker="Beg simpan makanan", name=[G(("Aluminium Foil", False)), G(("Storage Bag", True))],
         points=[G(("10 pieces", True), (" setiap saiz", False))]),
    dict(at=31.0, label="tahan lama", kicker="Simpan sayur, ikan, ayam", name=[G(("Aluminium Foil", False)), G(("Storage Bag", True))],
         points=[G(("Makanan lebih ", False), ("bersih", True))]),
]
