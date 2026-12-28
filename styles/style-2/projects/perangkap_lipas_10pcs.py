# Perangkap Lipas & Cicak 10 pieces (Drive 1pr6f3bHJazLz2ZQTmCVNa6klnQTLh2jb)
# Bina: python3 -I styles/style-2/build.py work/v1/raw.mp4 styles/style-2/projects/perangkap_lipas_10pcs.py work/v1/hf
# Cover: python3 -I tools/cover/make_cover.py <raw> 41.6 cover.png --style 2 --kicker "cicak · lipas" --title "Pelekat cicak & *lipas*" --pills "10 pieces,Umpan diberi sekali,Harga murah" --y 1350

REMOVE = [
    (0.00, 1.10),    # "aa" panjang pembuka
    (2.24, 2.42),    # "aa" sebelum "tengok"
    (5.42, 5.78),    # "aa" sebelum "ini"
    (8.42, 8.70),    # "aa" sebelum "ni umpan dia"
    (9.88, 10.34),   # "aa" sebelum "beli"
    (12.52, 14.44),  # "okey, aa"
    (16.74, 17.52),  # "aa" sebelum "ni dia ada seal"
    (25.66, 26.12),  # "aa" sebelum "letak"
    (30.42, 31.02),  # "okey, aa" sebelum "mana rumah"
    (32.28, 32.50),  # "yang" ulang
    (34.74, 35.34),  # "aa" sebelum "beli ini saja"
    (37.46, 40.34),  # "Berminat dengan pelekat lipas," – ulang, simpan take lengkap
]
SRC_END = 44.20
AUDIO_END = 43.95    # selepas "kuning" penuh
TAIL = 1.2

END = 33.89
CAPTION_Y = 1325      # kamera bergerak, produk 750–1300 → kapsyen bawah produk, atas kad

CAPTIONS = [
    (1.56, [("Boleh", 0.02, ""), ("buat", 0.27, ""), ("kipas", 0.66, "box"), ("lagi.", 1.03, "")]),
    (2.54, [("Tengok", 1.59, ""), ("sangat", 1.88, ""), ("banyak.", 2.08, "serif")]),
    (4.08, [("10 pieces", 2.57, "box"), ("sekali", 3.35, ""), ("aku", 3.66, ""), ("beli.", 3.82, "")]),
    (5.15, [("Ini", 4.11, ""), ("pelekat", 4.50, "box")]),
    (6.74, [("untuk", 5.18, ""), ("cicak", 5.55, "box"), ("dan", 6.00, ""), ("lipas.", 6.15, "box")]),
    (7.98, [("Ni", 6.77, ""), ("umpan", 7.21, "serif"), ("dia.", 7.63, "")]),
    (9.27, [("Beli", 8.01, ""), ("10 pieces", 8.36, "box"), ("ni,", 9.00, "")]),
    (10.24, [("dia", 9.30, ""), ("bagi", 9.43, ""), ("umpan.", 9.68, "serif")]),
    (11.31, [("Cara", 10.27, ""), ("nak", 10.52, ""), ("guna", 10.70, ""), ("dia,", 10.94, "")]),
    (12.32, [("ni", 11.34, ""), ("kita", 11.51, ""), ("buka", 11.87, "box"), ("ni.", 12.17, "")]),
    (13.21, [("Ni", 12.35, ""), ("dia", 12.57, ""), ("ada", 12.74, ""), ("seal,", 12.92, "box")]),
    (14.14, [("dia", 13.24, ""), ("ada", 13.41, ""), ("berpelekat", 13.58, "serif")]),
    (15.06, [("kat", 14.17, ""), ("dalam", 14.31, ""), ("ni.", 14.59, "")]),
    (16.50, [("Kita", 15.09, ""), ("koyak", 15.35, ""), ("seal", 15.78, "box"), ("ni,", 16.11, "")]),
    (17.29, [("dan", 16.53, ""), ("kita", 16.69, ""), ("letak", 17.02, "")]),
    (18.03, [("umpan", 17.32, "serif"), ("ni.", 17.76, "")]),
    (19.19, [("Nanti", 18.06, ""), ("cicak,", 18.50, "box"), ("lipas", 18.80, "box")]),
    (20.21, [("dia", 19.22, ""), ("akan", 19.45, ""), ("datang.", 19.65, "serif")]),
    (21.40, [("Letak", 20.24, ""), ("bawah", 20.58, ""), ("dapur,", 20.88, "box")]),
    (22.32, [("bawah", 21.43, ""), ("katil,", 21.65, "box")]),
    (23.43, [("belakang", 22.35, ""), ("almari,", 22.67, "box")]),
    (24.40, [("sangat", 23.46, ""), ("sesuai.", 23.86, "serif")]),
    (25.68, [("Mana", 24.43, ""), ("rumah", 24.61, ""), ("yang", 25.06, ""), ("selalu", 25.26, "")]),
    (26.51, [("banyak", 25.71, ""), ("sangat", 26.15, "")]),
    (27.88, [("cicak", 26.54, ""), ("tu,", 26.86, ""), ("lipas", 27.06, ""), ("ke,", 27.51, "")]),
    (28.87, [("beli", 27.93, ""), ("ini", 28.14, ""), ("saja.", 28.44, "serif")]),
    (30.01, [("Harga", 28.91, ""), ("sangat", 29.25, ""), ("murah.", 29.61, "serif")]),
    (30.89, [("Berminat", 30.05, ""), ("dengan", 30.51, "")]),
    (31.57, [("pelekat", 30.91, ""), ("cicak", 31.31, "box")]),
    (32.61, [("dan", 31.59, ""), ("lipas", 31.82, "box"), ("ni,", 32.29, "")]),
    (33.89, [("dapatkan", 32.64, ""), ("di", 32.97, ""), ("beg kuning.", 33.09, "serif")]),
]
HOOK = dict(start=0.15, end=4.03, text="review **pelekat cicak & lipas**", x=290, y=1225)
CARDS = [
    dict(kind="check", start=4.11, end=6.77, kicker="01 · PELEKAT", title="Cicak & *lipas*",
         items=[("Cicak", 5.55), ("Lipas", 6.15)]),
    dict(kind="check", start=6.77, end=10.27, kicker="02 · DAPAT SEKALI", title="Dia bagi *umpan*",
         items=[("Beli 10 pieces", 8.36), ("Umpan diberi sekali", 9.68)]),
    dict(kind="check", start=10.27, end=20.17, kicker="03 · CARA GUNA", title="Koyak & *letak*",
         items=[("Buka", 11.87), ("Koyak seal", 15.35), ("Letak umpan", 17.02)]),
    dict(kind="check", start=20.17, end=24.41, kicker="04 · TEMPAT", title="Sangat *sesuai*",
         items=[("Bawah dapur", 20.88), ("Bawah katil", 21.65), ("Belakang almari", 22.67)]),
    dict(kind="check", start=24.41, end=28.89, kicker="05 · MASALAH", title="Beli *ini saja*",
         items=[("Banyak sangat cicak", 26.54), ("Lipas", 27.06)]),
]
RAIL = dict(start=4.11, end=28.89, steps=[(4.11, "Pelekat"), (6.77, "Umpan"), (10.27, "Cara guna"), (20.17, "Tempat"), (24.41, "Masalah")])
CTA = dict(start=28.89, button_at=31.59, button="Tekan *beg kuning*",
           items=["Pelekat cicak & lipas", "Umpan diberi sekali", "10 pieces", "Harga sangat murah"])
