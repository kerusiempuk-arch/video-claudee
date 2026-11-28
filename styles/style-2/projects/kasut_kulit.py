# Kasut slip-on hitam (Drive 1CgfWonndcsZAhZbPgwXyMrVBxOeaVgPh)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.00, 2.42),     # "Ah, tunjuk apa dulu, kamu nak berkecek? Aa, okay" (sembang luar)
    (7.15, 7.58),     # "aa"
    (12.10, 22.02),   # "selalu pakai slipper. Okey. <bisik latar> dan dia nampak kurangnya" (ulangan pertama + bunyi latar)
    (23.20, 24.07),   # "okey. aa"
    (24.98, 25.20),   # "aa"
    (27.12, 27.82),   # "okey. aa"
    (31.03, 31.86),   # "okey"
    (33.25, 34.00),   # "dan ya,"
    (34.55, 35.31),   # "aa"
    (37.62, 39.46),   # "okey. kalau kotor, atau" (ulangan pertama)
    (43.15, 44.24),   # "okey. aa"
]
SRC_END = 50.46
TAIL = 0.7

# --- overlay, masa ikut video SELEPAS dipotong
END = 28.87
CAPTION_Y = 655
CARD_TOP = 1350   # dinaikkan supaya kasut di kaki nampak

CAPTIONS = [
    (1.59, [("Biasa", 0.08, ""), ("orang", 0.40, ""), ("laki", 0.89, ""), ("pergi", 1.13, "")]),
    (3.07, [("kenduri", 1.59, "box"), ("ke", 2.11, ""), ("apa", 2.27, ""), ("semua,", 2.60, "")]),
    (4.33, [("ataupun", 3.07, ""), ("majlis-majlis.", 3.40, "serif")]),
    (5.78, [("Pakai", 4.33, ""), ("baju", 4.88, ""), ("dah", 4.98, ""), ("smart,", 5.28, "box")]),
    (7.20, [("seluar", 5.78, ""), ("dah", 6.43, ""), ("smart.", 6.74, "serif")]),
    (8.63, [("Tapi", 7.20, ""), ("masalah", 7.51, ""), ("kaki", 8.16, "")]),          # "Kak Aki" – SAHKAN
    (10.04, [("selalu", 8.63, ""), ("pakai", 8.96, ""), ("slipper.", 9.34, "box")]),
    (10.76, [("Cuba", 10.04, ""), ("kasut", 10.28, ""), ("ni.", 10.58, "")]),
    (11.88, [("Tengok", 10.76, ""), ("lagi", 11.15, ""), ("smart,", 11.42, "box")]),
    (12.68, [("lagi", 11.88, ""), ("bergaya.", 12.19, "serif")]),
    (14.16, [("Design", 12.68, "box"), ("sangat", 13.08, ""), ("menarik.", 13.64, "")]),
    (15.32, [("Dia", 14.16, ""), ("punya", 14.35, ""), ("tapak", 14.69, ""), ("dia,", 15.12, "")]),
    (15.92, [("anti-slip.", 15.32, "box")]),
    (17.08, [("Ada", 15.92, ""), ("pelbagai", 16.15, ""), ("size.", 16.88, "serif")]),
    (17.88, [("Dan", 17.08, ""), ("lagi,", 17.35, ""), ("belah", 17.55, "")]),
    (19.12, [("dalam", 17.88, ""), ("dia", 18.21, ""), ("ada", 18.41, ""), ("span.", 18.68, "box")]),
    (20.28, [("Kita", 19.12, ""), ("boleh", 19.41, ""), ("buka.", 19.77, "serif")]),
    (21.37, [("Kalau", 20.28, ""), ("kotor", 20.60, ""), ("ataupun", 20.92, "")]),
    (22.14, [("dah", 21.37, ""), ("berbau,", 21.56, "box")]),
    (23.16, [("kita", 22.14, ""), ("boleh", 22.33, ""), ("cuci.", 22.63, "serif")]),
    (24.60, [("Nak", 23.16, ""), ("polish,", 23.45, ""), ("pakai,", 24.12, "")]),      # "polis" – SAHKAN polish
    (25.66, [("nak", 24.60, ""), ("polish", 24.89, "box"), ("pun", 25.37, "")]),
    (26.64, [("lagi", 25.66, ""), ("senang.", 26.04, "serif")]),
    (27.74, [("Berminat,", 26.64, ""), ("dapatkan", 27.17, "")]),
    (28.87, [("di", 27.74, ""), ("beg kuning", 27.87, "serif")]),
]

HOOK = dict(start=0.15, end=4.2, text="review **kasut lelaki**", x=350, y=860)

CARDS = [
    dict(kind="vs", start=7.20, end=12.68, kicker="PERGI MAJLIS", old="Slipper", new="Kasut", new_at=10.28),
    dict(kind="icon", start=12.68, end=14.16, kicker="01 · DESIGN", title="Sangat *menarik*", icon="star"),
    dict(kind="icon", start=14.16, end=15.92, kicker="02 · TAPAK", title="Tapak *anti-slip*", icon="shield"),
    dict(kind="icon", start=15.92, end=17.08, kicker="03 · SAIZ", title="Pelbagai *size*", icon="tag"),
    dict(kind="check", start=17.08, end=23.16, kicker="04 · BAHAGIAN DALAM", title="Ada *span*",
         items=[("Boleh buka", 19.77), ("Boleh cuci", 22.63)]),
    dict(kind="icon", start=23.16, end=25.40, kicker="05 · JAGA", title="Senang *polish*", icon="bolt"),
]
RAIL = dict(start=12.68, end=25.40, steps=[(12.68, "Design"), (14.16, "Anti-slip"), (15.92, "Size"),
                                           (17.08, "Span"), (23.16, "Polish")])
CTA = dict(start=25.40, button_at=27.17, button="Tekan *beg kuning*",
           items=["Design sangat menarik", "Tapak anti-slip", "Span boleh buka & cuci", "Pelbagai size"])
