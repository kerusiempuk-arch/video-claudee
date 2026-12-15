# Set Senduk 5 pieces (Drive 1Ec2dKVReCbYgZvrStPDD_mHR3eEwrNo7) — produk sama dengan projects/set_sudip.py, video lain
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.40, 2.78),    # "nah"/bunyi selepas "5 pieces"
    (5.12, 6.60),    # bunyi senduk berlaga antara "berkarat" … "Senduk untuk nasi"
    (9.60, 9.76),    # bunyi berlaga antara "goreng ikan" … "untuk nak goreng sayur"
    (11.42, 11.74),  # "haa" sebelum "untuk kuah"
    (12.95, 14.50),  # "ada, haa ni" tergantung → "untuk kuah, macam-macam lagi"
    (17.72, 18.38),  # "okay" sebelum "stainless steel"
    (19.28, 21.88),  # "okay" + "Dengan harga..." tergantung → simpan "dengan satu harga"
]
SRC_END = 29.27
TAIL = 0.8
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 19.00
HEAD_Y = 800          # berdiri, kepala di atas frame → tajuk di dada (sama seperti set_sudip)
LABEL_Y = 46
PHOTO = dict(at=28.6, crop=(60, 1100, 1000, 760))   # 5 senduk dipegang tergantung (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.00, [("Set", 0.00, False), ("senduk,", 0.42, True)]),
    (2.30, [("5", 1.00, True), ("pieces.", 1.36, True)]),
    (3.70, [("Dia", 2.40, False), ("tak", 2.68, False), ("berkarat.", 2.92, True)]),
    (4.70, [("Senduk", 3.76, False), ("untuk", 3.90, False), ("nasi,", 4.10, True)]),
    (6.05, [("untuk", 4.72, False), ("nak", 4.90, False), ("goreng", 5.20, True), ("ikan,", 5.56, True)]),
    (7.22, [("untuk", 6.10, False), ("nak", 6.20, False), ("goreng", 6.38, True), ("sayur,", 6.64, True)]),
    (8.60, [("untuk", 7.26, False), ("kuah,", 7.66, True)]),
    (9.58, [("macam-macam", 8.68, False), ("lagi.", 9.20, True)]),
    (10.44, [("Pemegang", 9.62, False), ("dia", 10.02, False), ("pun", 10.28, False)]),
    (11.42, [("sangat", 10.44, False), ("selesa.", 10.74, True)]),
    (12.30, [("Stainless", 11.50, True), ("steel.", 11.74, True)]),
    (13.50, [("Dengan", 12.40, False), ("satu", 12.62, True), ("harga,", 12.86, True)]),
    (14.90, [("dapat", 13.60, False), ("satu", 13.72, False), ("set", 14.08, True), ("macam", 14.26, False), ("ni.", 14.62, False)]),
    (16.15, [("Memang", 15.02, False), ("sangat", 15.24, False), ("berbaloi.", 15.44, True)]),
]
HOOK = dict(end=2.30, x=40, y=780, kicker="Set dapur", title="Senduk.", title_at=0.0,
            sub=[(G(("5 pieces", True), (" · satu set", False)), 1.00)])
LABELS = [  # (mula, tamat, teks)
    (2.40, 3.60, "stainless"),
    (3.76, 9.50, "kegunaan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.40, 3.60, G(("Tak ", False), ("berkarat.", True))),
    (3.76, 4.66, G(("Senduk ", False), ("nasi", True), (" ✓", False))),
    (4.72, 6.02, G(("Goreng ", False), ("ikan", True), (" ✓", False))),
    (6.10, 7.20, G(("Goreng ", False), ("sayur", True), (" ✓", False))),
    (7.26, 8.60, G(("Untuk ", False), ("kuah", True), (" ✓", False))),
    (8.68, 9.50, G(("Macam-macam ", False), ("lagi.", True))),
    (15.02, 16.15, G(("Memang ", False), ("berbaloi.", True))),
]
PANELS = [
    dict(start=9.62, end=14.92, label="kelebihan", title=("Sangat", "selesa."),
         items=[(9.62, "01", G(("Pemegang ", False), ("selesa", True))),
                (11.50, "02", G(("Stainless ", False), ("steel", True))),
                (12.40, "03", G(("Satu ", False), ("harga", True)))]),
]
CTA = dict(at=16.26, y=1150, kicker="5 PIECES", name=[G(("Set", False)), G(("Senduk", True))],
           desc=G(("Stainless steel. ", False), ("Tak berkarat", True), (".", False)),
           button="Tekan beg kuning", button_at=16.56)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=28.6, label="5 pieces", kicker="Satu set", name=[G(("Set", False)), G(("Senduk", True))],
         points=[G(("Stainless ", False), ("steel", True)), G(("Tak ", False), ("berkarat", True))]),
    dict(at=0.5, label="kegunaan", kicker="Memang berbaloi", name=[G(("Set", False)), G(("Senduk", True))],
         points=[G(("Pemegang ", False), ("selesa", True))]),
]
