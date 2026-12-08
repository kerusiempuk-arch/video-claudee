# Penutup lubang air / floor trap one-way (Drive 1M-EqFRF12GBRKxhqLbpoOZEViCdGeW8p) — tangan sahaja, tiada muka
REMOVE = [
    (0.00, 0.48),   # "aa"
    (3.15, 4.05),   # "aa" + jeda
    (6.45, 7.02),   # "aa"
    (8.65, 9.60),   # "dia ke, ke" (gagap)
    (12.25, 12.88), # "aa"
    (16.60, 17.13), # "aa"
]
SRC_END = 31.1
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 25.24
CAPTION_Y = 1300  # tangan sahaja, produk di tengah (~500–1150) → sari kata bawah produk, atas kad (1530)

CAPTIONS = [
    (1.56, [("Ini", 0.06, ""), ("penutup", 0.20, "box"), ("lubang", 0.70, ""), ("air,", 1.26, "")]),
    (2.53, [("ini", 1.56, ""), ("filter", 1.80, "serif"), ("dia.", 2.27, "")]),
    (3.55, [("Ada", 2.76, ""), ("valve", 2.96, "box"), ("dia", 3.16, ""), ("kat", 3.44, "")]),
    (5.00, [("belakang", 3.55, ""), ("ni,", 4.04, ""), ("dia", 4.27, ""), ("one way.", 4.38, "serif")]),
    (6.26, [("Air", 5.00, ""), ("dari", 5.33, ""), ("atas", 5.48, ""), ("ni,", 5.86, "")]),
    (7.59, [("dia", 6.26, ""), ("keluar", 6.53, "box"), ("ikut", 7.11, "")]),
    (9.00, [("bawah,", 7.59, ""), ("ni", 8.13, ""), ("dia", 8.44, ""), ("terbuka.", 8.56, "serif")]),
    (11.05, [("Kalau", 9.00, ""), ("belah", 9.38, ""), ("daripada", 9.91, ""), ("luar,", 10.52, "box")]),
    (12.20, [("dia", 11.05, ""), ("tak", 11.17, ""), ("akan", 11.34, ""), ("tertutup.", 11.61, "")]),
    (14.03, [("Contohnya,", 12.20, ""), ("paip", 13.04, "box"), ("tersumbat", 13.42, "")]),
    (14.81, [("ke", 14.03, ""), ("apa", 14.25, ""), ("semua,", 14.45, "")]),
    (16.20, [("binatang", 14.81, "box"), ("berbisa", 15.36, ""), ("ke,", 15.99, "")]),
    (17.29, [("bau", 16.20, "serif"), ("ke,", 16.79, "")]),
    (18.20, [("dia", 17.29, ""), ("tak", 17.43, ""), ("dapat", 17.57, ""), ("masuk.", 17.80, "box")]),
    (19.13, [("Dia", 18.20, ""), ("akan", 18.39, ""), ("tertutup", 18.66, "serif")]),
    (20.20, [("dengan", 19.13, ""), ("sendiri.", 19.51, "")]),
    (20.90, [("Design", 20.20, "box"), ("yang", 20.45, ""), ("besar", 20.62, "")]),
    (21.70, [("sangat", 20.90, ""), ("menarik,", 21.16, "serif")]),
    (23.00, [("nak", 21.70, ""), ("pasang", 21.99, ""), ("apa", 22.25, ""), ("senang.", 22.42, "box")]),
    (23.67, [("Berminat,", 23.00, ""), ("klik", 23.40, "")]),
    (25.24, [("beg kuning.", 23.67, "serif")]),
]

HOOK = dict(start=0.15, end=2.53, text="review **penutup lubang air**", x=350, y=420)

CARDS = [
    dict(kind="check", start=0.15, end=2.53, kicker="DAPAT", title="Penutup & *filter*",
         items=[("Penutup lubang air", 0.20), ("Filter", 1.80)]),
    dict(kind="check", start=2.53, end=9.07, kicker="01 · ONE WAY", title="Valve *one way*",
         items=[("Valve di belakang", 2.96), ("Air keluar ikut bawah", 6.53), ("Terbuka sendiri", 8.56)]),
    dict(kind="check", start=9.07, end=18.29, kicker="02 · HALANG", title="Tak dapat *masuk*",
         items=[("Binatang berbisa", 14.81), ("Bau", 16.20)]),
    dict(kind="icon", start=18.29, end=20.20, kicker="03 · AUTO", title="Tutup *sendiri*", icon="shield"),
]
RAIL = dict(start=2.53, end=20.20, steps=[(2.53, "One way"), (9.07, "Halang"), (18.29, "Auto")])
CTA = dict(start=20.20, button_at=23.04, button="Tekan *beg kuning*",
           items=["Valve one way", "Binatang & bau tak masuk", "Tertutup sendiri", "Senang pasang"])
