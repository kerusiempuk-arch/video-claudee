# Set Sudu Travel (Drive 1RWT3QpIsP28MAPhT07ZnlWyE1732VyWC)
# produk sama dengan styles/style-1/projects/set_sudu_travel.py (video lain)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.04, 2.33),    # "aa" sebelum "senang"
    (3.05, 3.62),    # "aa" sebelum "dia dalam kes"
    (5.28, 6.50),    # "okay" + bunyi buka kotak sebelum "di dalam"
    (7.40, 8.12),    # "okay" sebelum "ada garfu"
    (21.88, 22.41),  # "aa" sebelum "tangan kotor"
    (26.76, 27.08),  # "okay" sebelum "harga"
    (28.70, 29.17),  # bunyi pendek sebelum "ada pelbagai warna"
]
SRC_END = 39.30      # selepas ini bunyi kamera dipegang
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 33.84
HEAD_Y = 110          # tajuk hanya selepas 13.6 s (sebelum itu kepala di bucu atas / close-up tangan)
LABEL_Y = 46
CAPTION_Y = 1640      # bawah produk
CAPTION_PILL = True   # kotak putih + meja cerah
SHADE = True          # dinding cerah di belakang tajuk
PHOTO = dict(at=6.4, crop=(0, 660, 1080, 830))
G = lambda *p: list(p)
CAPTIONS = [
    (1.08, [("Set", 0.10, False), ("sudu", 0.52, True)]),
    (2.02, [("untuk", 1.12, False), ("travel", 1.48, True)]),
    (2.74, [("Senang", 2.10, True)]),
    (3.56, [("Dia", 2.84, False), ("dalam", 3.26, False)]),
    (4.40, [("kes", 3.56, True), ("macam", 3.84, False), ("ni", 4.18, False)]),
    (5.10, [("Di", 4.46, False), ("dalam", 4.70, False)]),
    (6.90, [("ada", 5.20, False), ("garfu", 5.95, True)]),
    (7.90, [("ada", 7.02, False), ("sudu", 7.30, True)]),
    (9.05, [("dan", 7.92, False), ("ada", 8.20, False)]),
    (10.24, [("sepasang", 9.08, False), ("chopstick", 9.60, True)]),
    (11.42, [("Jadi", 10.28, False), ("senang", 10.72, True)]),
    (12.46, [("Nak", 11.48, False), ("pergi", 11.72, False), ("mana-mana", 11.92, True)]),
    (13.50, [("pergi", 12.54, False), ("travel", 12.74, True)]),
    (14.74, [("outstation", 13.70, True), ("ke", 14.26, False)]),
    (15.72, [("Dengan", 14.86, False), ("satu", 15.22, False), ("set", 15.54, True)]),
    (16.42, [("macam", 15.74, False), ("ni", 16.06, False)]),
    (17.70, [("Senang", 16.50, True), ("complete", 16.94, False), ("lengkap", 17.44, True)]),
    (18.42, [("Nak", 17.80, False), ("makan", 17.98, True)]),
    (19.42, [("tangan", 18.48, False), ("kotor", 18.84, True)]),
    (20.60, [("ini", 19.50, False), ("senang", 20.10, True)]),
    (21.56, [("Lepas", 20.70, False), ("guna", 21.06, True)]),
    (22.64, [("terus masuk", 21.62, True), ("dalam", 22.12, False), ("ni", 22.38, False)]),
    (24.02, [("Harga", 22.72, False), ("sangat", 23.30, False), ("murah", 23.64, True)]),
]
HOOK = dict(end=2.72, x=40, y=690, kicker="Dalam satu kotak", title="Set sudu.", title_at=0.20,
            sub=[(G(("Untuk ", False), ("travel", True), (".", False)), 1.12)])
LABELS = [
    (4.50, 10.24, "isi kotak"),
    (13.70, 16.42, "travel"),
    (20.70, 21.56, "lepas guna"),
]
HEADLINES = [
    (13.72, 14.80, G(("Outstation", True), (" ✓", False))),
    (15.22, 16.42, G(("Satu ", False), ("set.", True))),
    (16.50, 17.70, G(("Lengkap.", True))),
    (17.80, 19.44, G(("Tangan ", False), ("kotor?", True))),
    (19.50, 20.62, G(("Ini ", False), ("senang.", True))),
    (21.62, 22.64, G(("Terus ", False), ("masuk.", True))),
    (22.76, 24.04, G(("Sangat ", False), ("murah.", True))),
]
PANELS = [
    dict(start=24.14, end=29.80, label="set sudu travel", title=("Pelbagai", "warna."),
         items=[(25.48, "01", G(("Warna ", False), ("pink", True))),
                (26.52, "02", G(("Warna ", False), ("biru", True))),
                (27.38, "03", G(("Warna ", False), ("hijau", True))),
                (28.42, "04", G(("Warna ", False), ("putih", True))),
                (29.10, "05", G(("Warna ", False), ("beige", True)))]),
]
CTA = dict(at=29.92, y=1250, kicker="SENANG DIBAWA", name=[G(("Set Sudu", False)), G(("Travel", True))],
           desc=G(("Garfu, sudu, chopstick. ", False), ("Satu kotak", True), (".", False)),
           button="Tekan beg kuning", button_at=30.90)
COVERS = [  # at = masa video ASAL
    dict(at=38.5, y=1330, label="set sudu travel", kicker="Sangat murah", name=[G(("Set Sudu", False)), G(("Travel", True))],
         points=[G(("Garfu · sudu · ", False), ("chopstick", True))]),
    dict(at=6.4, y=1350, label="isi kotak", kicker="Lengkap satu kotak", name=[G(("Set Sudu", False)), G(("Travel", True))],
         points=[G(("Garfu · sudu · ", False), ("chopstick", True))]),
]
