# Mesin rambut / hair clipper (Drive 1mw3r-xwT3rKzrRBl78rqhAzCmngbZi2Y)
REMOVE = [
    (7.72, 8.52),    # "okey"
    (16.85, 17.35),  # "aa"
    (20.36, 20.68),  # "okey"
    (22.75, 27.94),  # "okey, beli ni" pertama + cari kotak + "aa" – diulang
    (37.20, 37.72),  # "okey"
]
SRC_END = 39.75
TAIL = 0.7

# --- overlay, masa ikut video SELEPAS dipotong
END = 29.25
CAPTION_Y = 655

CAPTIONS = [
    (1.42, [("Tengok", 0.38, ""), ("potong", 0.95, "box")]),
    (2.40, [("rambut,", 1.42, "serif")]),
    (4.16, [("aku", 3.08, ""), ("potong", 3.20, ""), ("rambut", 3.44, "")]),
    (5.28, [("anak", 4.16, "box"), ("aku,", 4.55, "")]),
    (6.18, [("buat", 5.28, ""), ("sendiri", 5.51, "serif"), ("saja,", 5.87, "")]),
    (7.07, [("tak", 6.18, ""), ("payah", 6.34, ""), ("nak", 6.60, ""), ("hantar", 6.76, "")]),
    (7.58, [("kedai.", 7.07, "box")]),
    (8.92, [("Aku", 7.58, ""), ("menggunakan", 7.85, "")]),
    (10.08, [("mesin", 8.92, ""), ("rambut", 9.23, "serif"), ("ni,", 9.67, "")]),
    (10.67, [("Sportsman.", 10.08, "box")]),
    (12.32, [("Tengok,", 10.67, ""), ("lain", 11.12, "box"), ("pada", 11.42, ""), ("lain.", 11.72, "box")]),
    (13.68, [("Design", 12.32, ""), ("sangat", 12.68, ""), ("menarik,", 13.04, "serif")]),
    (14.58, [("pemegang", 13.68, "box"), ("dia", 14.11, ""), ("pun.", 14.28, "")]),
    (15.68, [("Tengok,", 14.58, ""), ("sebahagian", 14.95, "")]),
    (17.18, [("sangat", 15.68, ""), ("berkualiti.", 16.14, "serif")]),
    (18.24, [("Siap", 17.18, ""), ("ada", 17.44, ""), ("indikator", 17.64, "box")]),
    (19.50, [("bateri", 18.24, "serif"), ("lagi.", 18.64, "")]),
    (20.36, [("Beli", 19.50, ""), ("ni,", 19.83, "")]),
    (21.83, [("dia", 20.36, ""), ("bagi", 20.68, ""), ("satu", 21.10, ""), ("set", 21.52, "")]),
    (22.52, [("sikat,", 21.83, "box")]),
    (23.62, [("satu", 22.52, ""), ("set", 22.76, ""), ("gunting", 22.96, "box")]),
    (24.51, [("untuk", 23.62, ""), ("nak", 23.90, ""), ("layer,", 24.06, "serif")]),
    (25.82, [("gunting-gunting", 24.51, ""), ("biasa.", 25.31, "")]),
    (27.20, [("Begitu", 25.82, ""), ("juga", 26.26, ""), ("sikat.", 26.56, "box")]),
    (28.42, [("Berminat,", 27.20, ""), ("dapatkan", 27.77, ""), ("dia", 28.29, "")]),
    (29.25, [("beg kuning", 28.42, "serif")]),
]

HOOK = dict(start=0.15, end=2.4, text="review **mesin rambut**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.40, end=10.67, kicker="01 · JIMAT", title="Potong *sendiri*",
         items=[("Potong rambut anak", 4.16), ("Tak payah hantar kedai", 7.07)]),
    dict(kind="check", start=10.67, end=14.58, kicker="02 · DESIGN", title="Sangat *menarik*",
         items=[("Lain daripada lain", 11.72), ("Design menarik", 13.04), ("Pemegang pun menarik", 14.11)]),
    dict(kind="icon", start=14.58, end=17.18, kicker="03 · KUALITI", title="Sangat *berkualiti*", icon="star"),
    dict(kind="icon", start=17.18, end=19.50, kicker="04 · BATERI", title="Indikator *bateri*", icon="bolt"),
    dict(kind="check", start=19.50, end=25.82, kicker="05 · DAPAT SEKALI", title="Bonus *sikat & gunting*",
         items=[("Satu set sikat", 21.83), ("Satu set gunting", 22.96), ("Gunting layer & biasa", 25.31)]),
]
RAIL = dict(start=2.40, end=25.82, steps=[(2.40, "Sendiri"), (10.67, "Design"), (14.58, "Kualiti"),
                                         (17.18, "Bateri"), (19.50, "Bonus")])
CTA = dict(start=25.82, button_at=27.77, button="Tekan *beg kuning*",
           items=["Mesin rambut Sportsman", "Potong rambut sendiri", "Ada indikator bateri", "Bonus sikat & gunting"])
