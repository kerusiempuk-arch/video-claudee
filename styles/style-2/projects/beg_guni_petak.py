# Beg guni corak petak (Drive 1t4fTbQwY8wMPUSx7kczEcUvL0gV6Om5E)
REMOVE = [
    (0.0, 2.29),    # "Haa,"
    (2.58, 3.68),   # "ini bag. Haa," (ulangan)
    (7.00, 9.08),   # "okay. Aa ni zip dia, aa"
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
END = 26.46
CAPTION_Y = 655

CAPTIONS = [
    (1.27, [("Tengok", 0.06, ""), ("beg", 0.58, ""), ("ni,", 0.88, "")]),
    (2.22, [("beg guni.", 1.27, "box")]),
    (3.80, [("Beg", 2.22, ""), ("dia", 2.58, ""), ("berzip,", 3.07, "box")]),
    (4.50, [("nak", 3.80, ""), ("buka", 4.04, "")]),
    (5.96, [("senang", 4.50, "serif"), ("saja", 4.86, ""), ("macam tu.", 5.17, "")]),
    (7.00, [("Nak", 5.96, ""), ("simpan", 6.14, "box"), ("barang", 6.52, "")]),
    (7.86, [("banyak-banyak", 7.00, "")]),
    (8.55, [("kat", 7.86, ""), ("rumah,", 7.98, "")]),
    (9.75, [("nak", 8.55, ""), ("balik", 8.69, ""), ("kampung,", 9.06, "box")]),
    (10.71, [("nak", 9.75, ""), ("pindah", 9.95, "box"), ("rumah,", 10.33, "")]),
    (11.77, [("ataupun", 10.71, "")]),
    (13.12, [("nak", 11.77, ""), ("pergi", 11.97, ""), ("pasar raya,", 12.35, "box")]),
    (13.85, [("bawa", 13.12, ""), ("beg", 13.37, ""), ("ni.", 13.58, "")]),
    (14.80, [("Lagi", 13.85, ""), ("senang,", 14.23, "serif")]),
    (16.02, [("lagi", 14.80, ""), ("memudahkan.", 15.12, "")]),
    (16.52, [("Hujan,", 16.02, "")]),
    (17.58, [("dia", 16.52, ""), ("tak", 16.81, ""), ("basah,", 17.02, "box")]),
    (18.24, [("waterproof.", 17.58, "serif")]),
    (19.22, [("Ni", 18.24, ""), ("pemegang", 18.49, "box"), ("dia,", 19.02, "")]),
    (19.48, [("kuat,", 19.22, "serif")]),
    (20.56, [("tengok", 19.48, ""), ("tali", 19.98, ""), ("dia,", 20.14, "")]),
    (21.84, [("sampai", 20.56, ""), ("ke", 21.04, ""), ("bawah", 21.20, ""), ("ni.", 21.60, "")]),
    (22.64, [("Susah", 21.84, ""), ("koyak.", 22.20, "box")]),
    (23.72, [("Berminat", 22.64, ""), ("dengan", 23.16, "")]),
    (24.50, [("beg guni", 23.72, "box"), ("ni,", 24.12, "")]),
    (25.16, [("dapatkan", 24.50, ""), ("di", 25.01, "")]),
    (26.46, [("beg kuning.", 25.16, "serif")]),
]

HOOK = dict(start=0.15, end=2.2, text="review **beg guni**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.22, end=5.96, kicker="01 · ZIP", title="Ada *zip*",
         items=[("Beg berzip", 3.07), ("Senang buka", 4.50)]),
    dict(kind="check", start=5.96, end=16.02, kicker="02 · KEGUNAAN", title="Pelbagai *guna*",
         items=[("Simpan barang", 6.52), ("Balik kampung", 9.06), ("Pindah rumah", 9.95), ("Pasar raya", 12.35)]),
    dict(kind="icon", start=16.02, end=18.24, kicker="03 · WATERPROOF", title="Tak *basah*", icon="shield"),
    dict(kind="check", start=18.24, end=22.64, kicker="04 · PEMEGANG", title="Pemegang *kuat*",
         items=[("Pemegang kuat", 19.22), ("Tali sampai bawah", 20.56), ("Susah koyak", 21.84)]),
]
RAIL = dict(start=2.22, end=22.64, steps=[(2.22, "Zip"), (5.96, "Guna"), (16.02, "Kalis air"), (18.24, "Pemegang")])
CTA = dict(start=22.64, button_at=24.26, button="Tekan *beg kuning*",
           items=["Ada zip, senang buka", "Pelbagai kegunaan", "Waterproof, tak basah", "Pemegang kuat, susah koyak"])
