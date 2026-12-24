# Mop Baldi Berputar (Drive 1SHQDadLe7F5xn2C3G51dGDAxQ5y4wnvr)
REMOVE = [
    (0.0, 2.07),     # "nah… tekan" (arahan kamera)
    (5.25, 6.12),    # "okay, ha"
    (9.65, 10.84),   # "okay, ha"
    (12.85, 13.33),  # jeda
    (14.92, 15.37),  # "okay"
    (17.30, 20.17),  # gumam + "ha, tengok" ulang
    (22.30, 23.10),  # "okay"
    (24.10, 24.40),  # bunyi baldi
    (25.45, 26.10),  # "ha"
    (27.85, 29.25),  # "okay, ha"
    (30.28, 35.84),  # "okay…", "satu lagi… ini" (ayat tergantung)
]
SRC_END = 40.66
TAIL = 1.0
PAD = 0.12
MIN_SILENCE = 0.36
PUNCH_Y = 0.55       # produk di lantai (kebanyakan shot tanpa muka)

# ---------- overlay – masa ikut video SELEPAS dipotong
# RAW build = raw_b.mp4 (jenama baldi cat di latar dikaburkan dengan projects/mop_putar_blur.py)
END = 23.77
HEAD_Y = 165
LABEL_Y = 46
CAPTION_Y = 1710
CAPTION_PILL = True   # lantai & baldi cerah
SHADE = False
PHOTO = dict(at=25.0, crop=(50, 640, 820, 620))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (0.76, [("Tengok", 0.05, False), ("aku", 0.50, False)]),
    (1.46, [("mop", 0.76, False), ("lantai", 0.94, True)]),
    (3.10, [("kat", 1.46, False), ("dapur", 1.98, False), ("rumah", 2.48, False), ("aku", 2.70, False)]),
    (4.94, [("Mop ni", 3.34, False), ("boleh nak", 3.88, False), ("tegak", 4.32, True)]),
    (6.04, [("boleh nak", 5.22, False), ("senget", 5.56, True)]),
    (6.71, [("sudut", 6.04, False), ("dia", 6.48, False)]),
    (7.72, [("Bila", 6.90, False), ("kotor", 7.12, True)]),
    (8.70, [("kita", 7.84, False), ("nak", 7.94, False), ("cuci", 8.12, True)]),
    (9.50, [("kita", 8.82, False), ("masuk", 8.92, False), ("dalam", 9.24, False)]),
    (10.24, [("baldi", 9.50, True), ("dia ni", 9.92, False)]),
    (11.46, [("Ini", 10.30, False), ("mop", 10.48, False), ("berputar", 10.70, True)]),
    (12.18, [("Tengok", 11.62, False)]),
    (13.16, [("Jadinya", 12.24, False), ("dia", 12.80, False), ("akan", 12.98, False)]),
    (14.30, [("cuci", 13.16, True), ("dengan", 13.52, False), ("sendiri", 13.78, True)]),
    (15.42, [("Nak", 14.44, False), ("buka", 14.70, False)]),
    (16.38, [("nak", 15.58, False), ("guna", 15.74, False), ("balik", 16.08, True)]),
    (17.00, [("kita", 16.48, False), ("angkat", 16.58, True)]),
    (18.05, [("kita", 17.16, False), ("mop", 17.38, False), ("balik", 17.64, True)]),
    (19.05, [("Sangat", 18.12, False), ("senang", 18.48, True)]),
]
HOOK = dict(end=3.20, x=40, y=60, kicker="Mop lantai dapur", title="Berputar.", title_at=0.05,
            sub=[(G(("Tengok aku mop ", False), ("lantai", True)), 0.76),
                 (G(("dapur rumah aku.", False),), 1.98)])
LABELS = [
    (3.34, 6.65, "mop ni"),
    (8.80, 14.30, "cara cuci"),
]
HEADLINES = [
    (3.90, 5.12, G(("Boleh ", False), ("tegak", True), (" ✓", True))),
    (5.20, 6.68, G(("Boleh ", False), ("senget", True), (" ✓", True))),
    (6.92, 7.80, G(("Dah ", False), ("kotor?", True))),
    (10.32, 12.18, G(("Mop ", False), ("berputar.", True))),
    (13.10, 14.32, G(("Cuci ", False), ("sendiri.", True))),
]
PANELS = [
    dict(start=15.46, end=19.10, label="lepas cuci", title=("Nak guna", "balik?"),
         items=[(16.48, "01", G(("Kita ", False), ("angkat", True))), (17.16, "02", G(("Mop ", False), ("balik", True))),
                (18.12, "03", G(("Sangat ", False), ("senang", True)))]),
]
CTA = dict(at=19.16, y=1150, photo_y=440, kicker="CUCI SENDIRI", name=[G(("Mop baldi", False)), G(("berputar", True))],
           desc=G(("Boleh tegak, ", False), ("boleh senget", True), (".", False)),
           button="Tekan beg kuning", button_at=21.00)
COVERS = [  # at = masa ASAL
    dict(at=33.9, y=1200, label="mop lantai", kicker="Cuci sendiri", name=[G(("Mop baldi", False)), G(("berputar", True))],
         points=[G(("Boleh ", False), ("tegak & senget", True))]),
    dict(at=25.0, y=1270, label="mop lantai", kicker="Cuci sendiri", name=[G(("Mop baldi", False)), G(("berputar", True))],
         points=[G(("Sangat ", False), ("senang", True))]),
]
