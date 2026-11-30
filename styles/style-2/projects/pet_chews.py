# Pet Chews – makanan/suplemen kucing (Drive 1FoIx39AiJucofR8EOmmgWbZiOdmOH3yB)
REMOVE = [
    (0.0, 5.22),    # "Pet chews… pe… pe…" – permulaan tersangkut/tak jelas, ambil take terakhir "Pet chews"
    (6.00, 6.74),   # "aa"
    (10.74, 12.10), # "aa ni. Okay, aa"
    (16.40, 17.00), # "aa"
    (18.30, 19.15), # "Okay, aa"
    (20.28, 21.62), # "aku dah cuba dah kat" – ulangan pertama
    (26.50, 27.42), # "Okay, aa, ba-"
]
SRC_END = 33.4
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 20.95
CAPTION_Y = 655

CAPTIONS = [
    (1.07, [("Pet Chews", 0.08, "box"), ("untuk", 0.66, "")]),
    (2.39, [("masalah", 1.07, ""), ("cacing,", 1.70, "serif")]),
    (3.55, [("masalah", 2.39, ""), ("kutu,", 2.92, "box")]),
    (4.82, [("masalah", 3.55, ""), ("parasit.", 4.08, "serif")]),
    (5.87, [("Kalau", 4.82, ""), ("nampak", 5.08, ""), ("kucing", 5.48, "box")]),
    (7.16, [("dah", 5.87, ""), ("asyik", 6.07, ""), ("garu-garu,", 6.20, "serif")]),
    (8.03, [("tak", 7.16, ""), ("sihat,", 7.38, "box")]),
    (8.80, [("tak", 8.03, ""), ("bermaya", 8.14, "serif"), ("tu.", 8.63, "")]),
    (10.10, [("Ini", 8.80, ""), ("dia", 9.16, ""), ("jawapan", 9.34, "box"), ("dia.", 9.80, "")]),
    (11.00, [("Sangat", 10.10, ""), ("berkesan.", 10.50, "serif")]),
    (12.31, [("Aku", 11.00, ""), ("dah", 11.35, ""), ("cuba", 11.44, "box"), ("dah", 11.87, "")]),
    (13.02, [("kat", 12.09, ""), ("kucing", 12.31, ""), ("aku,", 12.74, "")]),
    (14.68, [("kucing", 13.02, ""), ("pun", 13.42, ""), ("sangat", 13.62, ""), ("berselera", 14.13, "serif")]),
    (15.48, [("makan", 14.68, ""), ("benda", 15.02, ""), ("ni.", 15.38, "")]),
    (16.21, [("Bau", 15.48, "box"), ("saja", 15.65, ""), ("dia", 15.96, "")]),
    (17.24, [("terus", 16.21, ""), ("datang.", 16.60, "serif")]),
    (18.16, [("Berminat", 17.24, ""), ("dengan", 17.73, "")]),
    (18.68, [("Pet Chews", 18.16, "box"), ("ni,", 18.57, "")]),
    (19.26, [("dapatkan", 18.68, ""), ("di", 19.14, "")]),
    (20.95, [("beg kuning", 19.26, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **Pet Chews**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.07, end=4.82, kicker="01 · ATASI", title="Cacing & *kutu*",
         items=[("Cacing", 1.70), ("Kutu", 2.92), ("Parasit", 4.08)]),
    dict(kind="check", start=4.82, end=9.14, kicker="02 · TANDA", title="Kucing *tak sihat*",
         items=[("Asyik garu-garu", 6.20), ("Tak sihat", 7.38), ("Tak bermaya", 8.14)]),
    dict(kind="icon", start=9.14, end=11.00, kicker="03 · JAWAPAN", title="Sangat *berkesan*", icon="star"),
    dict(kind="icon", start=11.00, end=15.48, kicker="04 · DAH CUBA", title="Kucing *berselera*", icon="heart"),
    dict(kind="icon", start=15.48, end=17.24, kicker="05 · BAU", title="Terus *datang*", icon="wind"),
]
RAIL = dict(start=1.07, end=17.24, steps=[(1.07, "Parasit"), (4.82, "Tanda"), (9.14, "Berkesan"),
                                          (11.00, "Selera"), (15.48, "Bau")])
CTA = dict(start=17.24, button_at=18.68, button="Tekan *beg kuning*",
           items=["Atasi cacing, kutu, parasit", "Sangat berkesan", "Kucing berselera", "Bau saja terus datang"])
