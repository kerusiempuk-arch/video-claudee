# TOYO-G 4T Fuel System Cleaner motosikal – video ke-2 (Drive 1-PSJGvgrAWAbEQW8t28-5npDMOQHdlWE); video pertama: projects/fuel_cleaner.py
# Cover: make_cover.py raw 40.8 --style 2 --kicker "TOYO-G · 4T" --title "Fuel System *Cleaner*" --pills "Cuci dalaman,Kelodak & karbon,Satu botol" --y 1300
REMOVE = [
    (0.00, 0.33),   # "aa" sebelum "mana-mana"
    (4.05, 4.29),   # "aa" sebelum "masalahnya"
    (7.52, 7.88),   # "aa"
    (10.84, 11.045),# "okey"
    (11.74, 12.78), # "aa, ni" (ulang "ni")
    (14.36, 15.68), # "aa … aa"
    (19.10, 35.98), # "benda ni", "okey cara dia…", "cara nak guna…" (ulang – simpan yang terakhir)
    (41.26, 42.12), # "okey, aa"
    (45.76, 46.09), # "okey" ("dia" mula 46.10)
]
SRC_END = 49.02
AUDIO_END = 48.95
TAIL = 1.2
VOICE_BOOST = [(35.98, 36.27, 6)]  # "cara" disebut perlahan

# --- overlay, masa ikut video SELEPAS dipotong
END = 27.02
CAPTION_YS = [(0, 680), (1.17, 742), (2.45, 635), (3.72, 830), (9.46, 635), (11.0, 655), (15.33, 760), (17.0, 710), (18.0, 635), (19.52, 700), (22.88, 640)]
#   kamera naik turun: bawah dagu; 635 = atas gambar produk (IMAGES)

CAPTIONS = [
    (1.17, [("Mana-mana", 0.02, ""), ("moto", 0.62, "box")]),
    (2.45, [("yang", 1.17, ""), ("prestasi", 1.35, ""), ("dah merosot,", 1.75, "serif")]),
    (3.72, [("dah", 2.67, ""), ("kurang", 2.85, ""), ("pickup", 3.30, "box"), ("tu.", 3.58, "")]),
    (4.76, [("Masalahnya", 3.72, "serif")]),
    (6.45, [("dalaman", 4.92, "box"), ("dia", 5.38, ""), ("dah", 5.55, ""), ("kotor dah.", 5.91, "serif")]),
    (7.70, [("Kelodak-kelodak,", 6.57, "box")]),
    (8.35, [("karbon-karbon", 7.72, "box")]),
    (9.46, [("dah", 8.37, ""), ("banyak", 8.50, ""), ("melekat dah.", 8.76, "serif")]),
    (10.33, [("Cuba", 9.51, ""), ("benda", 9.68, ""), ("ini,", 9.95, "box")]),
    (11.00, [("dia", 10.35, ""), ("nak", 10.50, ""), ("mencuci", 10.70, "box")]),
    (11.80, [("dalaman", 11.01, "serif")]),
    (12.82, [("kat", 11.82, ""), ("bahagian", 11.97, ""), ("blok ke,", 12.45, "box")]),
    (13.50, [("piston ke,", 12.87, "box")]),
    (14.05, [("apa", 13.50, ""), ("semua,", 13.65, "")]),
    (15.33, [("yang", 14.07, ""), ("dah", 14.30, ""), ("berkelodak tu.", 14.52, "serif")]),
    (16.25, [("Cara", 15.33, ""), ("dia,", 15.70, "")]),
    (17.00, [("satu", 16.29, "box"), ("botol", 16.53, "box"), ("ni", 16.86, "")]),
    (18.00, [("kita", 17.04, ""), ("masukkan", 17.36, "")]),
    (19.52, [("ke dalam", 18.02, ""), ("tangki", 18.66, "box"), ("minyak", 19.02, "box")]),
    (20.46, [("moto", 19.54, ""), ("kita.", 19.89, "")]),
    (21.68, [("Kemudian", 20.48, ""), ("kita", 20.90, ""), ("start", 21.10, "box"), ("motor,", 21.36, "box")]),
    (22.88, [("kita", 21.70, ""), ("biarkan", 21.92, ""), ("lebih", 22.30, ""), ("kurang", 22.60, "")]),
    (24.05, [("dalam", 22.90, ""), ("5 ke 10", 23.17, "box"), ("minit.", 23.75, "serif")]),
    (24.63, [("Dia", 24.09, ""), ("akan", 24.24, ""), ("cuci", 24.45, "box")]),
    (25.56, [("dengan", 24.65, ""), ("sendiri.", 25.00, "serif")]),
    (26.40, [("Berminat,", 25.59, ""), ("dapatkan", 25.95, "")]),
    (27.02, [("di", 26.40, ""), ("beg kuning.", 26.48, "serif")]),
]

HOOK = dict(start=0.15, end=2.40, text="review **TOYO-G 4T fuel cleaner**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.45, end=4.76, kicker="MASALAH", title="Prestasi *merosot*",
         items=[("Prestasi dah merosot", 2.67), ("Kurang pickup", 3.30)]),
    dict(kind="check", start=4.76, end=9.46, kicker="01 · PUNCA", title="Dalaman *kotor*",
         items=[("Dalaman dah kotor", 5.91), ("Kelodak-kelodak", 6.57), ("Karbon banyak melekat", 7.72)]),
    dict(kind="check", start=9.46, end=15.33, kicker="02 · CUCI", title="Cuci *dalaman*",
         items=[("Bahagian blok", 12.45), ("Piston", 12.87), ("Semua yang berkelodak", 14.52)]),
    dict(kind="check", start=15.33, end=20.46, kicker="03 · CARA GUNA", title="Satu *botol*",
         items=[("Satu botol", 16.29), ("Masuk tangki minyak", 18.66)]),
    dict(kind="check", start=20.46, end=23.40, kicker="04 · TUNGGU", title="Start & *biarkan*",
         items=[("Start motor", 21.10), ("Biarkan 5–10 minit", 21.92)]),
]
RAIL = dict(start=4.76, end=23.40, steps=[(4.76, "Punca"), (9.46, "Cuci"), (15.33, "Cara guna"), (20.46, "Tunggu")],
            label_x=[600, 124, 124, 780])
CTA = dict(start=23.40, button_at=24.45, button="Tekan *beg kuning*",
           items=["Cuci dengan sendiri", "Cuci kelodak & karbon", "Satu botol masuk tangki"])
IMAGES = [  # gambar listing owner (disimpan dari projects/fuel_cleaner.py)
    dict(src="assets/products/toyo_4t_fuel_cleaner/p3_restore_power.jpg", start=2.45, end=3.72),  # "kurang pickup"
    dict(src="assets/products/toyo_4t_fuel_cleaner/p1_hero.jpg", start=9.50, end=10.90),          # "cuba benda ini"
    dict(src="assets/products/toyo_4t_fuel_cleaner/p2_tuang.jpg", start=18.02, end=19.50),        # "ke dalam tangki minyak"
]
