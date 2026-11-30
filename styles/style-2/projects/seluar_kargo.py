# Seluar kargo (Drive 1vaHN0fIRWrC4AbLBUZFvR_Ys3SrgFNWr)
REMOVE = [
    (0.00, 0.72),   # "Aa" di awal
    (2.74, 3.36),   # "Aa" sebelum "kerja kebun"
]
SRC_END = 16.15
TAIL = 0.7
END = 14.09
CAPTION_Y = 655

CAPTIONS = [
    (0.97, [("Seluar", 0.01, ""), ("kargo,", 0.49, "box")]),
    (2.15, [("seluar", 0.97, ""), ("yang", 1.30, ""), ("lasak,", 1.54, "serif")]),   # "seluaya" = "seluar yang"
    (3.07, [("kerja", 2.15, ""), ("kebun,", 2.54, "box")]),
    (4.08, [("naik", 3.07, ""), ("motor,", 3.51, "box")]),
    (5.11, [("nak", 4.08, ""), ("pergi", 4.20, ""), ("memancing,", 4.31, "serif")]),   # "lagi mancing" – SAHKAN "nak gi mancing"
    (6.56, [("camping,", 5.11, "box"), ("sangat", 5.72, ""), ("sesuai.", 6.09, "serif")]),
    (7.91, [("Poket", 6.56, "box"), ("pun", 6.98, ""), ("banyak.", 7.23, "serif")]),
    (9.42, [("Ada", 7.91, ""), ("pelbagai", 8.16, ""), ("warna,", 8.83, "box")]),
    (10.64, [("pelbagai", 9.42, ""), ("saiz.", 10.09, "serif")]),
    (11.95, [("Berminat", 10.64, ""), ("dengan", 11.16, ""), ("seluar", 11.65, "")]),
    (12.92, [("kargo", 11.95, "box"), ("ini,", 12.29, ""), ("dapatkan", 12.38, "")]),
    (14.09, [("di", 12.92, ""), ("beg kuning", 13.05, "serif"), ("ni.", 13.48, "")]),
]

HOOK = dict(start=0.15, end=2.15, text="review **seluar kargo**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=0.97, end=2.15, kicker="01 · LASAK", title="Seluar *lasak*", icon="shield"),
    dict(kind="check", start=2.15, end=6.56, kicker="02 · SESUAI", title="Sangat *sesuai*",
         items=[("Kerja kebun", 2.54), ("Naik motor", 3.51), ("Memancing", 4.31), ("Camping", 5.11)]),
    dict(kind="icon", start=6.56, end=7.91, kicker="03 · POKET", title="Poket *banyak*", icon="star"),
    dict(kind="check", start=7.91, end=10.64, kicker="04 · PILIHAN", title="Warna & *saiz*",
         items=[("Pelbagai warna", 8.83), ("Pelbagai saiz", 10.09)]),
]
RAIL = dict(start=0.97, end=10.64, steps=[(0.97, "Lasak"), (2.15, "Sesuai"), (6.56, "Poket"), (7.91, "Pilihan")])
CTA = dict(start=10.64, button_at=11.9, button="Tekan *beg kuning*",
           items=["Seluar kargo lasak", "Sesuai kerja & outdoor", "Poket banyak", "Pelbagai warna & saiz"])
