# Paip Sinki Double Bowl (Drive 125keDvQHvUt3c-_fPrCFVuQWecZ6tyD3)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.80),    # "Ha" + senyap
    (2.92, 3.90),    # "okey" + jeda
    (8.40, 9.00),    # "okey"
    (10.48, 11.68),  # "okey" + "Ha"
    (17.00, 17.30),  # "Ha"
    (18.40, 19.98),  # "Ha, kat sini pun dia ada" (ulang – simpan yang kedua)
    (21.18, 24.10),  # "Dia punya waf dia" (tak jelas) + "okey" + "Ha"
    (32.50, 32.80),  # "binatang-" gagap
    (37.00, 39.94),  # "Berminat dengan" ambilan pertama
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 30.93
HEAD_Y = 1090         # berdiri, kepala di bucu atas + produk di pinggang → tajuk di bawah produk (paras peha)
LABEL_Y = 46
CAPTION_Y = 1400
PHOTO = dict(at=13.9, crop=(420, 690, 660, 500))   # close-up set drain + mangkuk (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.10, [("Sinki", 0.00, False), ("rumah", 0.42, False), ("aku", 0.74, False)]),
    (1.82, [("double", 1.16, True), ("sink,", 1.44, True)]),
    (3.25, [("jadinya", 1.82, False), ("aku", 2.72, False), ("kena", 3.04, False)]),
    (4.50, [("pakai", 3.26, False), ("drain", 3.80, True)]),
    (5.84, [("double", 4.90, True), ("bowl", 5.26, True)]),
    (6.40, [("macam", 5.86, False), ("ni.", 6.14, False)]),
    (7.28, [("Yang", 6.44, False), ("spesialnya", 6.52, True), ("ni,", 7.06, False)]),
    (8.06, [("dia", 7.30, False), ("warna", 7.40, False), ("jernih,", 7.62, True)]),
    (8.55, [("macam", 8.08, False), ("ni.", 8.32, False)]),
    (9.58, [("Kalau", 8.62, False), ("ada", 8.80, False), ("kelodak", 9.10, True)]),
    (10.20, [("apa-apa", 9.58, False), ("semua,", 9.92, False)]),
    (11.14, [("kita", 10.24, False), ("boleh", 10.44, False), ("nampak", 10.62, True)]),
    (12.20, [("ataupun", 11.14, False), ("tersumbat.", 11.58, True)]),
    (13.28, [("Dia", 12.22, False), ("one", 12.62, True), ("way.", 12.90, True)]),
    (14.46, [("Kat", 13.34, False), ("sini", 13.54, False), ("pun", 13.80, False), ("dia", 14.02, False), ("ada.", 14.28, False)]),
    (15.52, [("Dia", 14.50, False), ("punya", 14.74, False), ("mangkuk", 15.00, True)]),
    (16.32, [("dia", 15.52, False), ("ni", 15.76, False), ("untuk", 15.98, False)]),
    (17.56, [("kat", 16.34, False), ("dalam", 16.62, False), ("sinki", 16.84, True), ("ni,", 17.34, False)]),
    (18.56, [("anti", 17.56, False), ("odor,", 18.02, True)]),
    (19.66, [("anti", 18.60, False), ("serangga.", 18.90, True)]),
    (20.40, [("Jadinya,", 19.72, False)]),
    (21.40, [("bau", 20.42, True), ("daripada", 20.52, False), ("luar,", 20.86, False)]),
    (22.38, [("binatang", 21.54, False), ("berbisa", 21.88, True)]),
    (23.12, [("daripada", 22.38, False), ("luar,", 22.70, False)]),
    (24.02, [("dia", 23.14, False), ("tak", 23.28, True), ("dapat", 23.44, True), ("masuk", 23.62, True)]),
    (25.30, [("ke", 24.02, False), ("ruangan", 24.24, False), ("dapur", 24.50, True), ("kita.", 24.96, False)]),
]
HOOK = dict(end=3.75, x=40, y=1080, kicker="Sinki double bowl", title="Drain.", title_at=0.0,
            sub=[(G(("Untuk ", False), ("double sink", True)), 1.16),
                 (G(("Kena ", False), ("pakai", True), (" ini.", False)), 3.26)])
LABELS = [  # (mula, tamat, teks)
    (3.80, 6.40, "drain sink"),
    (6.44, 12.20, "yang spesial"),
    (12.22, 14.46, "one way"),
    (19.72, 25.30, "tak masuk"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.80, 6.40, G(("Double ", False), ("bowl.", True))),
    (6.44, 7.28, G(("Yang ", False), ("spesial.", True))),
    (7.30, 8.58, G(("Warna ", False), ("jernih.", True))),
    (8.62, 10.20, G(("Nampak ", False), ("kelodak", True), (" ✓", False))),
    (10.24, 12.20, G(("Nampak ", False), ("sumbat", True), (" ✓", False))),
    (12.22, 14.46, G(("One ", False), ("way.", True))),
    (20.42, 21.50, G(("Bau ", False), ("luar", True), (" ✗", False))),
    (21.54, 23.10, G(("Binatang ", False), ("bisa", True), (" ✗", False))),
    (23.14, 25.30, G(("Tak dapat ", False), ("masuk.", True))),
]
PANELS = [
    dict(start=14.50, end=19.68, label="mangkuk sinki", title=("Ada", "mangkuk."),
         items=[(16.34, "01", G(("Dalam ", False), ("sinki", True))),
                (17.56, "02", G(("Anti ", False), ("odor", True))),
                (18.60, "03", G(("Anti ", False), ("serangga", True)))]),
]
CTA = dict(at=25.82, y=1150, kicker="UNTUK SINKI DOUBLE BOWL", name=[G(("Drain", False)), G(("Sink.", True))],
           desc=G(("Warna jernih. ", False), ("Anti bau & serangga", True), (".", False)),
           button="Tekan beg kuning", button_at=26.90)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=30.0, label="double bowl", kicker="Warna jernih", name=[G(("Drain", False)), G(("Sink.", True))],
         points=[G(("Anti ", False), ("bau", True)), G(("Anti ", False), ("serangga", True))]),
    dict(at=20.5, label="drain sink", kicker="Untuk double sink", name=[G(("Drain", False)), G(("Sink.", True))],
         points=[G(("Nampak ", False), ("kelodak", True))]),
]
