# 4T Fuel System Cleaner motosikal (Drive 11i2ZxNEOBjcYbe_xAYavqjINtmNts2EH)
REMOVE = [
    (0.00, 1.33),   # bunyi/nafas sebelum "4T Fuel"
    (3.30, 3.90),   # "ah"
    (7.20, 7.57),   # "okay, aa"
    (14.70, 15.76), # "okey, aa"
    (22.08, 22.69), # "okey"
    (24.40, 25.20), # "aa"
]
SRC_END = 30.45
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 24.06
CAPTION_Y = 655

CAPTIONS = [
    (1.40, [("4T Fuel", 0.12, "box"), ("System", 0.60, "")]),
    (1.97, [("Cleaner.", 1.46, "serif")]),
    (2.53, [("Ini,", 2.00, "")]),
    (3.50, [("motor-motor,", 2.53, "box")]),
    (4.45, [("motosikal,", 3.50, "")]),
    (5.04, [("motor bot.", 4.45, "serif")]),
    (6.15, [("Mana-mana", 5.08, ""), ("motor", 5.70, "box")]),
    (6.73, [("ya dah,", 6.15, "")]),
    (7.55, [("yang", 6.73, ""), ("nampak", 7.10, "")]),
    (8.86, [("prestasi", 7.55, "box"), ("dah merosot tu.", 8.02, "")]),
    (10.40, [("Ini,", 8.86, ""), ("cuba", 9.36, ""), ("campur", 9.55, "box"), ("benda ni", 9.95, "")]),
    (11.82, [("ke dalam", 10.56, ""), ("tangki minyak.", 11.00, "serif")]),
    (12.85, [("Dia", 11.82, ""), ("akan", 12.00, ""), ("mencuci", 12.25, "box")]),
    (14.11, [("sistem dalaman", 12.85, "serif")]),
    (14.94, [("motor", 14.11, ""), ("kita,", 14.45, "")]),
    (15.99, [("supaya", 14.94, "")]),
    (16.85, [("motor", 15.99, ""), ("bakar api", 16.30, "box"), ("dia", 16.62, "")]),
    (17.10, [("lebih lancar.", 16.85, "serif")]),
    (18.81, [("Karbon-karbon", 17.12, "box"), ("dalam blok,", 18.15, "")]),
    (19.75, [("dalam", 18.85, ""), ("mana-mana", 19.10, "")]),
    (20.66, [("saluran", 19.75, "box"), ("tu", 20.30, "")]),
    (21.83, [("akan", 20.66, ""), ("tertanggal.", 20.95, "serif")]),
    (22.40, [("Berminat,", 21.83, "")]),
    (24.06, [("dapatkan", 22.40, ""), ("beg kuning.", 22.75, "serif")]),
]

HOOK = dict(start=0.15, end=2.50, text="review **4T fuel cleaner**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.53, end=6.73, kicker="SESUAI", title="Semua *motor*",
         items=[("Motosikal", 3.50), ("Motor bot", 4.45), ("Mana-mana motor", 5.08)]),
    dict(kind="icon", start=6.73, end=8.86, kicker="01 · ATASI", title="Prestasi *merosot*", icon="bolt"),
    dict(kind="icon", start=8.86, end=11.82, kicker="02 · CARA", title="Campur *tangki minyak*", icon="tag"),
    dict(kind="check", start=11.82, end=17.10, kicker="03 · CUCI", title="Sistem *dalaman*",
         items=[("Cuci sistem dalaman", 12.85), ("Lebih lancar", 16.85)]),
    dict(kind="check", start=17.10, end=20.66, kicker="04 · KARBON", title="Karbon *tertanggal*",
         items=[("Dalam blok", 18.15), ("Mana-mana saluran", 19.75)]),
]
RAIL = dict(start=6.73, end=20.66, steps=[(6.73, "Prestasi"), (8.86, "Cara"), (11.82, "Cuci"), (17.10, "Karbon")])
CTA = dict(start=20.66, button_at=21.83, button="Tekan *beg kuning*",
           items=["Sesuai semua motor", "Cuci sistem dalaman", "Karbon tertanggal"])
