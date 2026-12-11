# Set Sudip 5 in 1 (Drive 1Iqm-oPaXefDOl4_aueYYveoethx5jgxC)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (11.46, 12.38),  # bunyi sudip berlaga + senyap selepas "berkarat"
    (15.55, 15.95),  # bunyi sudip antara "gorengkan" … "untuk kacau"
    # bunyi angin luar rumah → jeda senyap tak dikesan auto: buang jeda secara manual di sini
    # CTA diulang beberapa kali → simpan ambilan TERAKHIR yang terus ke "dapatkan di beg kuning"
    # (mula, tamat),  # "aa" / "okay" / ayat ulang (simpan ayat pembuka/lengkap)
]
SRC_END = 22.08
TAIL = 0.6
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 18.06
HEAD_Y = 800          # berdiri, kepala di atas frame → tajuk di dada
LABEL_Y = 46
PHOTO = dict(at=18.5, crop=(20, 1100, 1040, 800))   # 4 sudip dipegang depan badan (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.26, [("Sudip", 0.00, True), ("memang", 0.90, False)]),
    (2.24, [("murah", 1.26, True), ("harga", 1.60, False), ("dia.", 1.98, False)]),
    (3.20, [("5", 2.28, True), ("in", 2.48, True), ("1.", 2.72, True)]),
    (4.14, [("5", 3.32, False), ("sudip", 3.46, False), ("dalam", 3.90, False)]),
    (5.10, [("satu", 4.14, True), ("harga.", 4.42, True)]),
    (6.16, [("Pemegang", 5.20, False), ("sangat", 5.66, False)]),
    (6.95, [("selesa.", 6.16, True)]),
    (7.66, [("Kaler", 7.06, False), ("pun", 7.22, False), ("sangat", 7.40, False)]),
    (8.20, [("menarik.", 7.66, True)]),
    (9.20, [("Dia", 8.24, False), ("stainless", 8.40, True), ("steel,", 8.74, True)]),
    (10.20, [("tak", 9.22, False), ("berkarat.", 9.36, True)]),
    (11.16, [("Untuk", 10.24, False), ("nak", 10.52, False), ("masak", 10.90, False)]),
    (11.72, [("nasi,", 11.16, True)]),
    (12.70, [("untuk", 11.74, False), ("gorengkan,", 11.86, True)]),
    (13.50, [("untuk", 12.74, False), ("kacau", 12.82, False), ("kuah,", 13.14, True)]),
    (14.60, [("kacau", 13.56, False), ("sayur,", 13.82, True)]),
    (15.15, [("semua", 14.64, False), ("boleh.", 14.74, True)]),
]
HOOK = dict(end=3.20, x=40, y=620, kicker="Set dapur", title="Sudip.", title_at=0.0,
            sub=[(G(("Memang ", False), ("murah", True), (" · ", False)), 1.26),
                 (G(("5 in 1", True)), 2.28)])
LABELS = [  # (mula, tamat, teks)
    (3.32, 5.10, "5 in 1"),
    (10.24, 15.15, "kegunaan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.32, 5.10, G(("Satu ", False), ("harga.", True))),
    (10.24, 11.70, G(("Masak ", False), ("nasi", True), (" ✓", False))),
    (11.74, 12.70, G(("Goreng", True), (" ✓", False))),
    (12.74, 13.52, G(("Kacau ", False), ("kuah", True), (" ✓", False))),
    (13.56, 14.60, G(("Kacau ", False), ("sayur", True), (" ✓", False))),
    (14.64, 15.15, G(("Semua ", False), ("boleh.", True))),
]
PANELS = [
    dict(start=5.20, end=10.15, label="kelebihan", title=("Sangat", "selesa."),
         items=[(5.20, "01", G(("Pemegang ", False), ("selesa", True))),
                (7.06, "02", G(("Kaler ", False), ("menarik", True))),
                (8.40, "03", G(("Stainless ", False), ("steel", True)))]),
]
CTA = dict(at=15.20, y=1150, kicker="5 IN 1", name=[G(("Set", False)), G(("Sudip", True))],
           desc=G(("Stainless steel. ", False), ("Tak berkarat", True), (".", False)),
           button="Tekan beg kuning", button_at=15.60)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=18.5, label="5 in 1", kicker="Satu harga", name=[G(("Set", False)), G(("Sudip", True))],
         points=[G(("Stainless ", False), ("steel", True)), G(("Tak ", False), ("berkarat", True))]),
    dict(at=12.6, label="kegunaan", kicker="Murah harga dia", name=[G(("Set", False)), G(("Sudip", True))],
         points=[G(("Pemegang ", False), ("selesa", True))]),
]
