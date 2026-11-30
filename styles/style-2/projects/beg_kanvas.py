# Beg kanvas tebal / beg alat (Drive 1AyTak4sNN0HgMBL35TI2W-UzXsUPEft7)
REMOVE = [
    (5.9, 6.95),    # "Zip." – permulaan yang diulang ("Tengok. Zip pun lancar…")
    (11.45, 12.85), # "Kanvas." – diulang dalam ayat penuh
]
SRC_END = 28.88
TAIL = 0.7
# --- overlay, masa ikut video SELEPAS dipotong (sama potongan dengan versi Style 1)
END = 22.78
CAPTION_Y = 655

CAPTIONS = [
    (1.52, [("Tengok,", 0.00, ""), ("tali", 0.76, "box"), ("dia", 1.10, ""), ("pun", 1.26, "")]),
    (2.20, [("kuat.", 1.52, "serif")]),
    (3.72, [("Memang", 2.20, ""), ("takkan", 2.54, ""), ("putus", 2.82, "box"), ("punya.", 3.26, "")]),
    (5.28, [("Susah", 3.72, ""), ("nak", 4.10, ""), ("putus.", 4.26, "serif")]),
    (6.42, [("Tengok,", 5.28, ""), ("zip", 5.90, "box"), ("pun", 6.04, "")]),
    (7.50, [("lancar", 6.42, "serif"), ("saja.", 6.94, "")]),
    (8.86, [("Tengok", 7.50, ""), ("bahagian", 7.74, ""), ("dalam.", 8.02, "box")]),
    (10.20, [("Dia", 8.86, ""), ("kain", 9.06, ""), ("kanvas", 9.30, "box"), ("yang", 9.70, "")]),
    (11.22, [("tebal.", 10.20, "serif")]),
    (12.70, [("Letak", 11.22, ""), ("spanar,", 11.60, "box")]),
    (14.36, [("alat-alat", 12.70, ""), ("membaiki,", 13.40, "serif")]),
    (15.86, [("ataupun", 14.36, ""), ("alat", 14.70, ""), ("pertukangan,", 15.08, "box")]),
    (17.36, [("sangat", 15.86, ""), ("sesuai.", 16.36, "serif")]),
    (18.30, [("Lasak", 17.36, "box"), ("beg", 17.80, ""), ("ni.", 17.90, "")]),
    (19.38, [("Dia", 18.30, ""), ("heavy duty.", 18.46, "serif")]),
    (20.36, [("Berminat", 19.38, ""), ("dengan", 19.72, ""), ("beg", 20.12, "")]),
    (21.70, [("kanvas", 20.36, "box"), ("yang", 20.82, ""), ("tebal", 21.08, ""), ("ni,", 21.42, "")]),
    (22.18, [("dapatkan", 21.70, ""), ("di", 22.06, "")]),
    (22.78, [("beg kuning", 22.18, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **beg kanvas**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.76, end=5.28, kicker="01 · TALI", title="Tali *kuat*",
         items=[("Tali kuat", 1.52), ("Takkan putus", 3.26)]),
    dict(kind="icon", start=5.28, end=8.86, kicker="02 · ZIP", title="Zip *lancar*", icon="bolt"),
    dict(kind="icon", start=8.86, end=11.22, kicker="03 · KAIN", title="Kanvas *tebal*", icon="shield"),
    dict(kind="check", start=11.22, end=17.36, kicker="04 · SESUAI", title="Untuk *alat*",
         items=[("Spanar", 11.60), ("Alat membaiki", 13.40), ("Alat pertukangan", 15.08)]),
    dict(kind="icon", start=17.36, end=19.38, kicker="LASAK", title="Heavy *duty*", icon="star"),
]
RAIL = dict(start=0.76, end=17.36, steps=[(0.76, "Tali"), (5.28, "Zip"), (8.86, "Kanvas"), (11.22, "Alat")])
CTA = dict(start=19.38, button_at=21.70, button="Tekan *beg kuning*",
           items=["Tali kuat, takkan putus", "Zip lancar", "Kain kanvas tebal", "Lasak – heavy duty"])
