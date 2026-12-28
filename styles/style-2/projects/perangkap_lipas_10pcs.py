# Perangkap Lipas & Cicak 10 pieces (Drive 1pr6f3bHJazLz2ZQTmCVNa6klnQTLh2jb)
# Bina: python3 -I styles/style-2/build.py work/v1/raw.mp4 styles/style-2/projects/perangkap_lipas_10pcs.py work/v1/hf

REMOVE = [
    (0.00, 1.10),    # "aa" panjang pembuka
    (2.45, 2.56),    # "aa" sebelum "tengok"
    (5.42, 5.78),    # "aa" sebelum "ini"
    (8.42, 8.70),    # "aa" sebelum "ni umpan dia"
    (9.88, 10.34),   # "aa" sebelum "beli"
    (12.52, 14.44),  # "okey, aa"
    (16.74, 17.52),  # "aa" sebelum "ni dia ada seal"
    (25.66, 26.08),  # "aa" sebelum "letak"
    (30.42, 31.02),  # "okey, aa" sebelum "mana rumah"
    (32.28, 32.50),  # "yang" ulang
    (34.74, 35.34),  # "aa" sebelum "beli ini saja"
    (37.46, 40.34),  # "Berminat dengan pelekat lipas," – ulang, simpan take lengkap
]
SRC_END = 44.20
AUDIO_END = 43.95    # selepas "kuning" penuh
TAIL = 1.2

END = 34.0
CAPTION_Y = 1325      # kamera bergerak, produk 750–1300 → kapsyen bawah produk, atas kad

CAPTIONS = [
    (1.63, [("Boleh", 0.02, ""), ("buat", 0.27, ""), ("kipas", 0.66, "box"), ("lagi.", 1.03, "")]),
    (2.61, [("Tengok", 1.66, ""), ("sangat", 1.95, ""), ("banyak.", 2.15, "serif")]),
    (4.15, [("10 pieces", 2.64, "box"), ("sekali", 3.42, ""), ("aku", 3.73, ""), ("beli.", 3.89, "")]),
    (5.22, [("Ini", 4.18, ""), ("pelekat", 4.57, "box")]),
    (6.81, [("untuk", 5.25, ""), ("cicak", 5.62, "box"), ("dan", 6.07, ""), ("lipas.", 6.22, "box")]),
    (8.05, [("Ni", 6.84, ""), ("umpan", 7.28, "serif"), ("dia.", 7.7, "")]),
    (9.34, [("Beli", 8.08, ""), ("10 pieces", 8.43, "box"), ("ni,", 9.07, "")]),
    (10.31, [("dia", 9.37, ""), ("bagi", 9.5, ""), ("umpan.", 9.75, "serif")]),
    (11.38, [("Cara", 10.34, ""), ("nak", 10.59, ""), ("guna", 10.77, ""), ("dia,", 11.01, "")]),
    (12.39, [("ni", 11.41, ""), ("kita", 11.58, ""), ("buka", 11.94, "box"), ("ni.", 12.24, "")]),
    (13.28, [("Ni", 12.42, ""), ("dia", 12.64, ""), ("ada", 12.81, ""), ("seal,", 12.99, "box")]),
    (14.21, [("dia", 13.31, ""), ("ada", 13.48, ""), ("berpelekat", 13.65, "serif")]),
    (15.13, [("kat", 14.24, ""), ("dalam", 14.38, ""), ("ni.", 14.66, "")]),
    (16.57, [("Kita", 15.16, ""), ("koyak", 15.42, ""), ("seal", 15.85, "box"), ("ni,", 16.18, "")]),
    (17.36, [("dan", 16.6, ""), ("kita", 16.76, ""), ("letak", 17.09, "")]),
    (18.10, [("umpan", 17.39, "serif"), ("ni.", 17.83, "")]),
    (19.26, [("Nanti", 18.13, ""), ("cicak,", 18.57, "box"), ("lipas", 18.87, "box")]),
    (20.32, [("dia", 19.29, ""), ("akan", 19.52, ""), ("datang.", 19.72, "serif")]),
    (21.51, [("Letak", 20.35, ""), ("bawah", 20.69, ""), ("dapur,", 20.99, "box")]),
    (22.43, [("bawah", 21.54, ""), ("katil,", 21.76, "box")]),
    (23.54, [("belakang", 22.46, ""), ("almari,", 22.78, "box")]),
    (24.51, [("sangat", 23.57, ""), ("sesuai.", 23.97, "serif")]),
    (25.79, [("Mana", 24.54, ""), ("rumah", 24.72, ""), ("yang", 25.17, ""), ("selalu", 25.37, "")]),
    (26.62, [("banyak", 25.82, ""), ("sangat", 26.26, "")]),
    (27.99, [("cicak", 26.65, ""), ("tu,", 26.97, ""), ("lipas", 27.17, ""), ("ke,", 27.62, "")]),
    (28.98, [("beli", 28.04, ""), ("ini", 28.25, ""), ("saja.", 28.55, "serif")]),
    (30.12, [("Harga", 29.02, ""), ("sangat", 29.36, ""), ("murah.", 29.72, "serif")]),
    (31.00, [("Berminat", 30.16, ""), ("dengan", 30.62, "")]),
    (31.68, [("pelekat", 31.02, ""), ("cicak", 31.42, "box")]),
    (32.72, [("dan", 31.70, ""), ("lipas", 31.93, "box"), ("ni,", 32.40, "")]),
    (34.00, [("dapatkan", 32.75, ""), ("di", 33.08, ""), ("beg kuning.", 33.20, "serif")]),
]
HOOK = dict(start=0.15, end=4.10, text="review **pelekat cicak & lipas**", x=290, y=1225)
CARDS = [
    dict(kind="check", start=4.18, end=6.84, kicker="01 · PELEKAT", title="Cicak & *lipas*",
         items=[("Cicak", 5.62), ("Lipas", 6.22)]),
    dict(kind="check", start=6.84, end=10.34, kicker="02 · DAPAT SEKALI", title="Dia bagi *umpan*",
         items=[("Beli 10 pieces", 8.43), ("Umpan diberi sekali", 9.75)]),
    dict(kind="check", start=10.34, end=20.28, kicker="03 · CARA GUNA", title="Koyak & *letak*",
         items=[("Buka", 11.94), ("Koyak seal", 15.42), ("Letak umpan", 17.09)]),
    dict(kind="check", start=20.28, end=24.52, kicker="04 · TEMPAT", title="Sangat *sesuai*",
         items=[("Bawah dapur", 20.99), ("Bawah katil", 21.76), ("Belakang almari", 22.78)]),
    dict(kind="check", start=24.52, end=29.0, kicker="05 · MASALAH", title="Beli *ini saja*",
         items=[("Banyak sangat cicak", 26.65), ("Lipas", 27.17)]),
]
RAIL = dict(start=4.18, end=29.0, steps=[(4.18, "Pelekat"), (6.84, "Umpan"), (10.34, "Cara guna"), (20.28, "Tempat"), (24.52, "Masalah")])
CTA = dict(start=29.0, button_at=31.7, button="Tekan *beg kuning*",
           items=["Pelekat cicak & lipas", "Umpan diberi sekali", "10 pieces", "Harga sangat murah"])
