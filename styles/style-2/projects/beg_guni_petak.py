# Beg guni corak petak (Drive 1t4fTbQwY8wMPUSx7kczEcUvL0gV6Om5E)
REMOVE = [
    (0.0, 2.29),    # "Haa,"
    (2.58, 3.91),   # "ini bag. Haa," (ulangan)
    (7.00, 9.19),   # "okay. Aa ni zip dia, aa"
    (11.26, 11.69), # "aa"
    (19.33, 19.82), # "aa"
    (20.60, 21.36), # "okay."
    (25.90, 26.49), # "aa"
    (27.62, 28.22), # "okay, dia"
    (30.68, 32.88), # "aa, okay, aa"
    (36.12, 37.27), # "dapatkan di beg…" (take pertama, diulang)
]
SRC_END = 39.35
TAIL = 1.2
AUDIO_END = 38.85
# --- overlay, masa ikut video SELEPAS dipotong
END = 26.12
CAPTION_Y = 655

CAPTIONS = [
    (1.04, [("Tengok", 0.06, ""), ("beg", 0.35, ""), ("ni,", 0.65, "")]),
    (1.99, [("beg guni.", 1.04, "box")]),
    (3.46, [("Beg", 1.99, ""), ("dia", 2.35, ""), ("berzip,", 2.84, "box")]),
    (4.16, [("nak", 3.46, ""), ("buka", 3.70, "")]),
    (5.62, [("senang", 4.16, "serif"), ("saja", 4.52, ""), ("macam tu.", 4.83, "")]),
    (6.66, [("Nak", 5.62, ""), ("simpan", 5.80, "box"), ("barang", 6.18, "")]),
    (7.52, [("banyak-banyak", 6.66, "")]),
    (8.21, [("kat", 7.52, ""), ("rumah,", 7.64, "")]),
    (9.41, [("nak", 8.21, ""), ("balik", 8.35, ""), ("kampung,", 8.72, "box")]),
    (10.37, [("nak", 9.41, ""), ("pindah", 9.61, "box"), ("rumah,", 9.99, "")]),
    (11.43, [("ataupun", 10.37, "")]),
    (12.78, [("nak", 11.43, ""), ("pergi", 11.63, ""), ("pasar raya,", 12.01, "box")]),
    (13.51, [("bawa", 12.78, ""), ("beg", 13.03, ""), ("ni.", 13.24, "")]),
    (14.46, [("Lagi", 13.51, ""), ("senang,", 13.89, "serif")]),
    (15.68, [("lagi", 14.46, ""), ("memudahkan.", 14.78, "")]),
    (16.18, [("Hujan,", 15.68, "")]),
    (17.24, [("dia", 16.18, ""), ("tak", 16.47, ""), ("basah,", 16.68, "box")]),
    (17.90, [("waterproof.", 17.24, "serif")]),
    (18.88, [("Ni", 17.90, ""), ("pemegang", 18.15, "box"), ("dia,", 18.68, "")]),
    (19.14, [("kuat,", 18.88, "serif")]),
    (20.22, [("tengok", 19.14, ""), ("tali", 19.64, ""), ("dia,", 19.80, "")]),
    (21.50, [("sampai", 20.22, ""), ("ke", 20.70, ""), ("bawah", 20.86, ""), ("ni.", 21.26, "")]),
    (22.30, [("Susah", 21.50, ""), ("koyak.", 21.86, "box")]),
    (23.38, [("Berminat", 22.30, ""), ("dengan", 22.82, "")]),
    (24.16, [("beg guni", 23.38, "box"), ("ni,", 23.78, "")]),
    (24.82, [("dapatkan", 24.16, ""), ("di", 24.67, "")]),
    (26.12, [("beg kuning.", 24.82, "serif")]),
]

HOOK = dict(start=0.15, end=1.95, text="review **beg guni**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.99, end=5.62, kicker="01 · ZIP", title="Ada *zip*",
         items=[("Beg berzip", 2.84), ("Senang buka", 4.16)]),
    dict(kind="check", start=5.62, end=15.68, kicker="02 · KEGUNAAN", title="Pelbagai *guna*",
         items=[("Simpan barang", 6.18), ("Balik kampung", 8.72), ("Pindah rumah", 9.61), ("Pasar raya", 12.01)]),
    dict(kind="icon", start=15.68, end=17.90, kicker="03 · WATERPROOF", title="Tak *basah*", icon="shield"),
    dict(kind="check", start=17.90, end=22.30, kicker="04 · PEMEGANG", title="Pemegang *kuat*",
         items=[("Pemegang kuat", 18.88), ("Tali sampai bawah", 20.22), ("Susah koyak", 21.50)]),
]
RAIL = dict(start=1.99, end=22.30, steps=[(1.99, "Zip"), (5.62, "Guna"), (15.68, "Kalis air"), (17.90, "Pemegang")])
CTA = dict(start=22.30, button_at=23.92, button="Tekan *beg kuning*",
           items=["Ada zip, senang buka", "Pelbagai kegunaan", "Waterproof, tak basah", "Pemegang kuat, susah koyak"])
