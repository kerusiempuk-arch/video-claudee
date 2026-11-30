# Beg guni berzip (Drive 1t4fTbQwY8wMPUSx7kczEcUvL0gV6Om5E)
REMOVE = [
    (0.0, 1.97),    # "Haa,"
    (2.58, 4.56),   # "aa ini beg, aa beg ni," (ulangan) -> "Tengok, beg guni"
    (7.10, 9.06),   # "okay, aa ni zip dia, aa"
    (11.24, 11.66), # "aa"
    (19.55, 19.82), # "aa"
    (20.58, 21.37), # "okay. Okay,"
    (25.86, 26.50), # "aa"
    (27.57, 27.97), # "okay"
    (30.64, 32.86), # "aa, okay, aa"
    (36.12, 37.25), # "dapatkan di beg kuning" pertama (diulang)
]
SRC_END = 39.36
TAIL = 1.2
AUDIO_END = 38.78   # bunyi lain selepas "beg kuning"

END = 25.27
CAPTION_Y = 655

CAPTIONS = [
    (1.67, [("Tengok,", 0.38, ""), ("beg", 0.85, ""), ("guni,", 1.09, "box")]),
    (3.30, [("beg", 1.67, ""), ("dia", 2.02, ""), ("berzip,", 2.51, "serif")]),
    (4.60, [("nak", 3.30, ""), ("buka", 3.55, "box"), ("senang", 3.90, ""), ("saja", 4.30, "")]),
    (5.10, [("macam", 4.60, ""), ("tu.", 4.95, "")]),
    (6.30, [("Nak", 5.10, ""), ("simpan", 5.40, "box"), ("barang", 5.90, "")]),
    (7.81, [("banyak-banyak", 6.30, ""), ("kat", 7.10, ""), ("rumah,", 7.40, "")]),
    (8.97, [("nak", 7.81, ""), ("balik", 8.00, ""), ("kampung,", 8.32, "box")]),
    (9.98, [("nak", 8.97, ""), ("pindah", 9.08, "box"), ("rumah,", 9.54, "")]),
    (11.20, [("ataupun", 9.98, ""), ("nak", 10.55, ""), ("pergi", 10.80, "")]),
    (11.95, [("pasar raya,", 11.20, "box")]),
    (12.90, [("bawa", 11.95, ""), ("beg", 12.30, ""), ("ni,", 12.55, "")]),
    (13.62, [("lagi", 12.90, ""), ("senang,", 13.15, "serif")]),
    (14.72, [("lagi", 13.62, ""), ("memudahkan.", 13.95, "serif")]),
    (16.10, [("Hujan,", 14.72, ""), ("dia", 15.30, ""), ("tak", 15.50, ""), ("basah,", 15.75, "box")]),
    (16.90, [("waterproof.", 16.10, "serif")]),
    (18.10, [("Ni", 16.90, ""), ("pemegang", 17.15, "box"), ("dia,", 17.65, "")]),
    (18.60, [("dia", 18.10, ""), ("kuat,", 18.30, "serif")]),
    (19.80, [("tengok", 18.60, ""), ("tali", 18.90, "box"), ("dia,", 19.30, "")]),
    (20.85, [("sampai", 19.80, ""), ("ke", 20.20, ""), ("bawah", 20.40, ""), ("ni.", 20.65, "")]),
    (21.50, [("Susah", 20.85, ""), ("koyak.", 21.10, "box")]),
    (22.50, [("Berminat", 21.50, ""), ("dengan", 22.00, "")]),
    (23.48, [("beg guni", 22.50, "box"), ("ni,", 23.05, "")]),
    (25.27, [("dapatkan", 23.48, ""), ("di", 24.10, ""), ("beg kuning.", 24.25, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **beg guni**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.67, end=5.10, kicker="01 · ZIP", title="Ber*zip*",
         items=[("Ada zip", 2.51), ("Senang buka", 3.90)]),
    dict(kind="check", start=5.10, end=12.90, kicker="02 · KEGUNAAN", title="Pelbagai *guna*",
         items=[("Simpan barang", 5.40), ("Balik kampung", 8.32), ("Pindah rumah", 9.08), ("Pasar raya", 11.20)]),
    dict(kind="icon", start=12.90, end=14.72, kicker="03 · SENANG", title="Lagi *mudah*", icon="heart"),
    dict(kind="icon", start=14.72, end=16.90, kicker="04 · WATERPROOF", title="Water*proof*", icon="shield"),
    dict(kind="check", start=16.90, end=20.85, kicker="05 · PEMEGANG", title="Tali *kuat*",
         items=[("Pemegang kuat", 18.30), ("Tali sampai bawah", 20.40)]),
    dict(kind="icon", start=20.85, end=22.30, kicker="TAHAN", title="Susah *koyak*", icon="star"),
]
RAIL = dict(start=1.67, end=20.85, steps=[(1.67, "Zip"), (5.10, "Guna"), (12.90, "Mudah"), (14.72, "Kalis air"), (16.90, "Kuat")])
CTA = dict(start=22.30, button_at=23.48, button="Tekan *beg kuning*",
           items=["Berzip, senang buka", "Pelbagai kegunaan", "Waterproof", "Tali kuat, susah koyak"])
