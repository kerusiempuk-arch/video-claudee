# Magnetic Frame A4 (Drive 1ZTrQBtC-vdXfRLTiHr-gvTMgDVSnWiUO)
REMOVE = [
    (3.26, 4.08),    # "Nak letak," (ulang; simpan "nak letak gambar…")
    (7.42, 7.86),    # "Ya" (bunyi pendek sebelum "ini dia punya")
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.06
HEAD_Y = 1450          # kepala di bucu atas frame, produk dipegang di dada → tajuk di bawah produk
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=17.0, crop=(120, 820, 960, 720))   # frame penuh (kad panel + CTA)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.45, [("Magnetic", 0.00, True), ("frame", 0.80, True)]),
    (2.90, [("saiz", 1.54, False), ("A4", 1.80, True)]),
    (3.68, [("Nak", 3.02, False), ("letak", 3.28, False)]),
    (4.98, [("gambar", 3.68, True), ("ke", 4.36, False), ("apa", 4.48, False), ("semua", 4.58, False)]),
    (6.15, [("sangat", 5.12, False), ("sesuai", 5.40, True)]),
    (7.06, [("Aku", 6.26, False), ("ni", 6.40, False), ("dia", 6.72, False), ("punya", 6.84, False)]),
    (8.55, [("frame", 7.06, False), ("warna", 7.56, False), ("gold", 8.16, True)]),
    (9.80, [("Sangat", 8.90, False), ("menarik", 9.18, True)]),
    (11.40, [("Dia", 9.96, False), ("ada", 10.10, False), ("pelbagai", 10.32, False), ("saiz", 10.76, True)]),
    (13.10, [("dan", 11.38, False), ("ada", 11.70, False), ("pelbagai", 11.86, False), ("warna", 12.38, True)]),
]
HOOK = dict(end=2.95, x=40, y=1250, kicker="Bingkai gambar magnet", title="Magnetic.", title_at=0.30,
            sub=[(G(("Saiz ", False), ("A4", True), (".", False)), 1.54)])
LABELS = [  # (mula, tamat, teks)
    (3.02, 6.15, "kegunaan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.68, 5.10, G(("Letak ", False), ("gambar", True), (" ✓", False))),
    (5.12, 6.20, G(("Sangat ", False), ("sesuai.", True))),
]
PANELS = [
    dict(start=6.26, end=13.10, label="frame ni", title=("Sangat", "menarik."),
         items=[(7.56, "01", G(("Warna ", False), ("gold", True))), (10.32, "02", "Pelbagai saiz"),
                (11.86, "03", "Pelbagai warna")]),
]
CTA = dict(at=13.24, y=1150, kicker="BINGKAI MAGNET", name=[G(("Magnetic", False)), G(("Frame", True))],
           desc=G(("Saiz A4. ", False), ("Warna gold", True), (" · pelbagai saiz.", False)),
           button="Tekan beg kuning", button_at=13.90)
COVERS = [  # at = masa video ASAL
    dict(at=17.0, label="saiz A4", kicker="Bingkai gambar magnet", name=[G(("Magnetic", False)), G(("Frame", True))],
         points=[G(("Warna ", False), ("gold", True))]),
    dict(at=1.0, label="frame ni", kicker="Letak gambar sangat sesuai", name=[G(("Magnetic", False)), G(("Frame", True))],
         points=[G(("Pelbagai ", False), ("saiz", True), (" & warna", False))]),
]
