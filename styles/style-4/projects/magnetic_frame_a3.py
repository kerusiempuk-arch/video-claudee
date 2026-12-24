# Magnetic Frame A3 (Drive 1cdBUWrRiaUI8YhZQDGdWfpp2N0oJKdxV)
REMOVE = [
    (6.70, 6.86),    # jeda
    (14.72, 14.90),  # jeda ("kau boleh" mula 15.00 – bukan "okay", jangan buang)
    (17.22, 17.98),  # jeda + bunyi sebelum "harga"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.15
HEAD_Y = 545          # berdiri di kanan, produk di pinggang → tajuk di dada (bawah dagu, atas produk)
LABEL_Y = 46
CAPTION_Y = 1640      # bawah produk
PHOTO = dict(at=12.3, crop=(0, 480, 1080, 860))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # atas tanah/rumput → putih; hijau hanya semasa panel
    (1.46, [("Frame", 0.05, False), ("Magnetic", 0.56, False)]),
    (2.28, [("A3", 1.50, False)]),
    (3.30, [("saiz", 2.55, False), ("dia", 2.92, False)]),
    (4.28, [("A4", 3.40, False), ("pun", 3.70, False), ("ada", 3.92, False)]),
    (5.18, [("Aku", 4.46, False), ("baru", 4.62, False), ("dapat", 4.80, False)]),
    (6.95, [("10", 5.20, False), ("pieces", 5.58, False), ("A3", 6.08, False)]),
    (7.70, [("Tengok", 7.10, False), ("contoh", 7.30, False)]),
    (8.72, [("aku", 7.76, False), ("letak", 7.90, False), ("gambar", 8.24, False)]),
    (9.60, [("di", 8.76, False), ("dalam", 8.86, False), ("ni", 9.12, False)]),
    (11.18, [("Tengok,", 9.80, False), ("sangat", 10.14, False), ("cantik", 10.42, False)]),
    (12.48, [("Frame,", 11.24, False), ("bingkai", 11.50, False), ("dia", 12.00, False)]),
    (13.18, [("warna", 12.56, False), ("gold", 12.80, True)]),
    (14.28, [("ada", 13.24, False), ("yang", 13.40, False), ("warna", 13.54, False), ("hitam", 13.80, True)]),
    (15.04, [("Boleh", 14.46, False), ("pilih", 14.66, True)]),
    (15.64, [("ikut", 15.06, False), ("selera", 15.32, False)]),
    (16.55, [("masing-masing", 15.66, False)]),
    (17.90, [("Harga", 16.62, False), ("sangat", 17.04, False), ("murah", 17.42, False)]),
]
HOOK = dict(end=3.34, x=40, y=110, kicker="Bingkai gambar magnet", title="Magnetic.", title_at=0.56,
            sub=[(G(("Saiz ", False), ("A3", True), (".", False)), 1.50)])
LABELS = [
    (3.40, 6.95, "saiz"),
    (7.10, 11.10, "contoh"),
]
HEADLINES = [
    (3.40, 5.10, G(("A4 ", True), ("pun ada ✓", False))),
    (5.20, 6.95, G(("10 pieces ", False), ("A3", True))),
    (7.90, 9.68, G(("Letak ", False), ("gambar", True), (" ✓", True))),
    (10.14, 11.18, G(("Sangat cantik", False), (" ✓", True))),
]
PANELS = [
    dict(start=11.24, end=16.58, label="bingkai dia", title=("Pilih ikut", "selera."),
         items=[(12.56, "01", G(("Warna ", False), ("gold", True))), (13.54, "02", G(("Warna ", False), ("hitam", True))),
                (14.64, "03", G(("Boleh ", False), ("pilih", True)))]),
]
CTA = dict(at=17.94, y=1230, kicker="HARGA MURAH", name=[G(("Magnetic", False)), G(("Frame A3", True))],
           desc=G(("Saiz A3 & A4. ", False), ("Gold / hitam", True), (".", False)),
           button="Tekan beg kuning", button_at=18.60, photo_y=560)
COVERS = [  # at = masa ASAL
    dict(at=19.6, y=1180, label="saiz A3", kicker="Bingkai gambar magnet", name=[G(("Magnetic", False)), G(("Frame A3", True))],
         points=[G(("Warna ", False), ("gold & hitam", True))]),
    dict(at=7.6, y=1200, label="letak gambar", kicker="Sangat cantik", name=[G(("Magnetic", False)), G(("Frame A3", True))],
         points=[G(("Saiz A4 ", False), ("pun ada", True))]),
]
