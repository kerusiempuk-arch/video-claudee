# TOYO-G 4T Fuel System Cleaner motosikal (Drive 11i2ZxNEOBjcYbe_xAYavqjINtmNts2EH) — final + cover: make_cover.py raw 28.5 --style 2 --kicker "TOYO-G · 4T" --title "Fuel System *Cleaner*" --pills "Semua motor,Cuci sistem dalaman,Karbon tertanggal" --y 1250
REMOVE = [
    (0.00, 1.33),   # bunyi/nafas sebelum "4T Fuel"
    (3.30, 3.90),   # "ah"
    (6.86, 7.57),   # sisa "aa" + "okay, aa"
    (14.70, 15.76), # "okey, aa"
    (22.41, 22.69), # "okey" ("lancar" habis pada 22.38 – owner: sebut tak habis)
    (24.40, 25.20), # "aa"
]
SRC_END = 30.45
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 24.28
CAPTION_Y = 655

CAPTIONS = [
    (1.40, [("4T Fuel", 0.12, "box"), ("System", 0.60, "")]),
    (1.97, [("Cleaner.", 1.46, "serif")]),
    (2.53, [("Ini,", 2.00, "")]),
    (3.50, [("motor-motor,", 2.53, "box")]),
    (4.45, [("motosikal,", 3.50, "")]),
    (4.93, [("motor bot.", 4.45, "serif")]),
    (6.04, [("Mana-mana", 4.97, ""), ("motor", 5.59, "box")]),
    (6.62, [("ya dah,", 6.04, "")]),
    (7.44, [("yang", 6.62, ""), ("nampak", 6.99, "")]),
    (8.75, [("prestasi", 7.44, "box"), ("dah merosot tu.", 7.91, "")]),
    (10.29, [("Ini,", 8.75, ""), ("cuba", 9.25, ""), ("campur", 9.44, "box"), ("benda ni", 9.84, "")]),
    (11.71, [("ke dalam", 10.45, ""), ("tangki minyak.", 10.89, "serif")]),
    (12.74, [("Dia", 11.71, ""), ("akan", 11.89, ""), ("mencuci", 12.14, "box")]),
    (14.00, [("sistem dalaman", 12.74, "serif")]),
    (14.83, [("motor", 14.00, ""), ("kita,", 14.34, "")]),
    (15.88, [("supaya", 14.83, "")]),
    (16.74, [("motor", 15.88, ""), ("bahan api", 16.19, "box"), ("dia", 16.51, "")]),
    (17.32, [("lebih lancar.", 16.74, "serif")]),
    (19.03, [("Karbon-karbon", 17.34, "box"), ("dalam blok,", 18.37, "")]),
    (19.97, [("dalam", 19.07, ""), ("mana-mana", 19.32, "")]),
    (20.88, [("saluran", 19.97, "box"), ("tu", 20.52, "")]),
    (22.05, [("akan", 20.88, ""), ("tertanggal.", 21.17, "serif")]),
    (22.62, [("Berminat,", 22.05, "")]),
    (24.28, [("dapatkan", 22.62, ""), ("beg kuning.", 22.97, "serif")]),
]

HOOK = dict(start=0.15, end=2.50, text="review **TOYO-G 4T fuel cleaner**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.53, end=6.62, kicker="SESUAI", title="Semua *motor*",
         items=[("Motosikal", 3.50), ("Motor bot", 4.45), ("Mana-mana motor", 4.97)]),
    dict(kind="icon", start=6.62, end=8.75, kicker="01 · ATASI", title="Prestasi *merosot*", icon="bolt"),
    dict(kind="icon", start=8.75, end=11.71, kicker="02 · CARA", title="Campur *tangki minyak*", icon="tag"),
    dict(kind="check", start=11.71, end=17.32, kicker="03 · CUCI", title="Sistem *dalaman*",
         items=[("Cuci sistem dalaman", 12.74), ("Lebih lancar", 16.74)]),
    dict(kind="check", start=17.32, end=20.88, kicker="04 · KARBON", title="Karbon *tertanggal*",
         items=[("Dalam blok", 18.37), ("Mana-mana saluran", 19.97)]),
]
RAIL = dict(start=6.62, end=20.88, steps=[(6.62, "Prestasi"), (8.75, "Cara"), (11.71, "Cuci"), (17.32, "Karbon")])
CTA = dict(start=20.88, button_at=22.05, button="Tekan *beg kuning*",
           items=["Sesuai semua motor", "Cuci sistem dalaman", "Karbon tertanggal"])

IMAGES = [  # screenshot listing owner (scripts/crop-listing.py) → assets/products/toyo_4t_fuel_cleaner/; 3 daripada 8 — yang sepadan dengan apa disebut
    dict(src="assets/products/toyo_4t_fuel_cleaner/p5_semua_motor.jpg", start=5.00, end=6.40),     # "mana-mana motor"
    dict(src="assets/products/toyo_4t_fuel_cleaner/p3_restore_power.jpg", start=7.30, end=8.70),  # "prestasi dah merosot"
    dict(src="assets/products/toyo_4t_fuel_cleaner/p2_tuang.jpg", start=10.25, end=11.65),        # "ke dalam tangki minyak"
]
