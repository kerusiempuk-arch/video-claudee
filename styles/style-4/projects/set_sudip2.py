# Set Sudip 5 pieces (Drive 1aiZbae5Apy-3TR9AR8d9UGA5fLB3Sv1o) — produk sama dengan projects/set_sudip.py, video lain
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.20),    # "Ha, tengok"
    (3.76, 4.52),    # "okey. So dia"
    (6.80, 6.98),    # bunyi sudip selepas "gorengkan"
    (10.15, 10.42),  # "okey"
    (12.33, 12.49),  # bunyi sudip berlaga selepas "selesa"
    (15.90, 16.12),  # gagap "-sangat" (simpan "sangat" pertama)
]
SRC_END = 19.25     # sebelum bunyi sudip berlaga di hujung
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 15.70
HEAD_Y = 800          # berdiri, kepala di atas frame → tajuk di dada (sama seperti set_sudip.py)
LABEL_Y = 46
PHOTO = dict(at=9.8, crop=(100, 1080, 920, 690))   # 5 sudip dipegang depan badan, kepala sudip nampak (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.50, [("Dengan", 0.00, False), ("satu", 0.48, False), ("harga,", 0.78, True)]),
    (2.42, [("dapat", 1.60, False), ("5", 1.66, True), ("pieces.", 1.96, True)]),
    (3.60, [("Untuk", 2.44, False), ("nasi,", 2.68, True)]),
    (4.80, [("untuk", 3.64, False), ("gorengkan,", 3.80, True)]),
    (5.78, [("untuk", 4.86, False), ("sayur,", 4.90, True)]),
    (6.36, [("untuk", 5.80, False), ("nak", 5.90, False), ("kacau", 6.08, False)]),
    (7.30, [("gulai,", 6.38, True)]),
    (8.05, [("semuanya", 7.36, False), ("ada.", 7.56, True)]),
    (8.78, [("Pemegang", 8.10, False), ("dia", 8.44, False), ("pun", 8.62, False)]),
    (9.95, [("sangat", 8.80, False), ("selesa.", 9.10, True)]),
    (11.02, [("Dia", 10.02, False), ("stainless", 10.28, True), ("steel,", 10.64, True)]),
    (12.00, [("tak", 11.06, False), ("berkarat.", 11.18, True)]),
    (12.90, [("Harga", 12.06, False), ("memang", 12.62, False)]),
    (13.58, [("sangat", 12.92, False), ("murah.", 13.20, True)]),
]
HOOK = dict(end=2.42, x=40, y=620, kicker="Set dapur", title="Sudip.", title_at=0.0,
            sub=[(G(("Satu ", False), ("harga", True), (" · ", False)), 0.48),
                 (G(("5 pieces", True), (".", False)), 1.66)])
LABELS = [  # (mula, tamat, teks)
    (2.44, 8.05, "kegunaan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.44, 3.60, G(("Untuk ", False), ("nasi", True), (" ✓", False))),
    (3.64, 4.82, G(("Goreng", True), (" ✓", False))),
    (4.86, 5.78, G(("Untuk ", False), ("sayur", True), (" ✓", False))),
    (5.80, 7.32, G(("Kacau ", False), ("gulai", True), (" ✓", False))),
    (7.36, 8.05, G(("Semua ", False), ("ada.", True))),
    (12.06, 13.56, G(("Sangat ", False), ("murah.", True))),
]
PANELS = [
    dict(start=8.10, end=12.00, label="kelebihan", title=("Sangat", "selesa."),
         items=[(8.10, "01", G(("Pemegang ", False), ("selesa", True))),
                (10.28, "02", G(("Stainless ", False), ("steel", True))),
                (11.18, "03", G(("Tak ", False), ("berkarat", True)))]),
]
CTA = dict(at=13.56, y=1150, kicker="5 PIECES", name=[G(("Set", False)), G(("Sudip", True))],
           desc=G(("Stainless steel. ", False), ("Tak berkarat", True), (".", False)),
           button="Tekan beg kuning", button_at=13.62)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=18.0, label="5 pieces", kicker="Satu harga", name=[G(("Set", False)), G(("Sudip", True))],
         points=[G(("Stainless ", False), ("steel", True)), G(("Tak ", False), ("berkarat", True))]),
    dict(at=13.0, label="kegunaan", kicker="Harga sangat murah", name=[G(("Set", False)), G(("Sudip", True))],
         points=[G(("Nasi · goreng · ", False), ("gulai", True)), G(("Pemegang ", False), ("selesa", True))]),
]
