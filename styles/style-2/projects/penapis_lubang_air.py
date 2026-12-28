# Penapis / filter lubang air berpelekat (Drive 1HMBDIp3DaB0VDkWeNMdFdaxqt5NB0iDU)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>

# --- potongan, masa ikut video ASAL
REMOVE = [
    (0.0, 0.42),      # senyap sebelum "Penapis"
    (3.36, 4.94),     # "dia ber.. dia ber.." (gagap) – kekal "dia berpelekat"
    (6.00, 6.66),     # "okay"
    (9.80, 10.70),    # "aa" sebelum "benang"
    (13.73, 14.00),   # "salu.." (gagap) sebelum "lubang air"
    (17.40, 17.97),   # "sini dia.."
    (19.09, 19.96),   # "okay, aa" sebelum "jadinya"
    (20.46, 22.20),   # "rumah.." (ayat tak habis)
]
SRC_END = 28.50       # selepas ni orang menunduk keluar frame
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 20.92
CAPTION_Y = 655
BRIGHTEN = {"exposure": 0.28, "shadows": 0.25, "blacks": 0.08}  # kurang dari auto (0.4) – produk putih jangan pudar

CAPTIONS = [
    (1.18, [("Penapis", 0.08, "box"), ("ataupun", 0.78, "")]),
    (2.70, [("filter", 1.20, "serif"), ("lubang", 1.68, ""), ("air", 2.13, "")]),
    (4.08, [("ni,", 2.72, ""), ("dia", 3.03, ""), ("berpelekat,", 3.23, "box")]),
    (4.98, [("kita", 4.11, ""), ("tampal", 4.32, "serif"), ("kat", 4.75, "")]),
    (5.94, [("lubang", 5.02, ""), ("air,", 5.42, "")]),
    (7.22, [("jadinya", 5.98, ""), ("mandi,", 6.52, "")]),
    (8.64, [("benang", 7.26, "box"), ("ke,", 7.72, ""), ("rambut", 8.02, "box"), ("ke,", 8.42, "")]),
    (9.60, [("dia", 8.68, ""), ("takkan", 8.90, "serif"), ("masuk", 9.34, "")]),
    (10.86, [("ke dalam", 9.64, ""), ("lubang", 10.16, ""), ("air,", 10.46, "")]),
    (12.38, [("dia", 10.91, ""), ("filter", 11.08, "serif"), ("macam", 11.55, ""), ("ni.", 11.91, "")]),
    (13.48, [("Buka", 12.44, ""), ("pelekat", 12.89, "box"), ("ni,", 13.32, "")]),
    (14.56, [("kita", 13.51, ""), ("tampal", 13.72, "serif"), ("saja,", 14.10, "")]),
    (15.94, [("jadinya", 14.62, ""), ("pengaliran", 15.23, ""), ("air", 15.68, "")]),
    (16.94, [("lebih", 15.98, ""), ("lancar.", 16.24, "serif")]),
    (17.90, [("Berminat", 17.00, ""), ("dengan", 17.42, "")]),
    (18.68, [("filter", 17.98, "box"), ("untuk", 18.38, "")]),
    (19.62, [("lubang", 18.70, ""), ("air", 19.08, ""), ("ni,", 19.34, "")]),
    (20.92, [("dapatkan", 19.66, ""), ("di", 20.00, ""), ("beg kuning.", 20.10, "serif")]),
]

HOOK = dict(start=0.15, end=2.95, text="review **penapis lubang air**", x=300, y=860)

CARDS = [
    dict(kind="check", start=2.95, end=5.95, kicker="01 · PELEKAT", title="Terus *tampal*",
         items=[("Berpelekat", 3.23), ("Tampal kat lubang air", 4.32)]),
    dict(kind="check", start=5.95, end=10.88, kicker="02 · TAPIS", title="Takkan *masuk*",
         items=[("Benang", 7.26), ("Rambut", 8.02), ("Takkan masuk lubang air", 8.90)]),
    dict(kind="check", start=10.88, end=14.58, kicker="03 · CARA GUNA", title="Tampal *saja*",
         items=[("Buka pelekat", 12.44), ("Tampal saja", 13.72)]),
    dict(kind="icon", start=14.58, end=16.95, kicker="04 · HASIL", title="Air *lebih lancar*", icon="bolt"),
]
RAIL = dict(start=2.95, end=16.95, hide=[(12.35, 14.58)],  # label kena muka masa ni
            steps=[(2.95, "Pelekat"), (5.95, "Tapis"), (10.88, "Cara guna"), (14.58, "Lancar")])
CTA = dict(start=16.95, button_at=18.7, button="Tekan *beg kuning*",
           items=["Berpelekat, tampal saja", "Tapis rambut & benang", "Air lebih lancar"])
