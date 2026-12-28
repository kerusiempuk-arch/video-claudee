# Balang 3 beradik (Drive 1ZTbm4du0EhwhZbWPVxNa_mkimZr1UnXG)
REMOVE = [
    (6.95, 7.32),    # "aa" sebelum "sangat senang"
    (8.45, 9.12),    # "aa, ni"
    (15.12, 16.30),  # "okey, aa"
    (18.80, 19.24),  # "aa"
]
SRC_END = 29.55
TAIL = 1.2
AUDIO_END = 29.12    # bunyi klik balang selepas "beg kuning"
END = 24.41
CAPTION_Y = 1330      # balang dipegang bawah dagu (~650-1300) hampir sepanjang video -> kapsyen bawah produk
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.69, [("Balang", 0.23, ""), ("tiga beradik,", 0.69, "box")]),
    (2.90, [("nak", 1.85, ""), ("letak", 2.14, ""), ("gula,", 2.45, "box")]),
    (4.15, [("nak", 2.96, ""), ("letak", 3.20, ""), ("kekacang,", 3.46, "box")]),
    (5.65, [("nak", 4.26, ""), ("letak", 4.50, ""), ("keropok goreng", 4.75, "box")]),
    (6.71, [("ataupun", 5.70, ""), ("kerepik,", 6.08, "box")]),
    (7.70, [("sangat", 6.77, ""), ("senang.", 7.17, "serif")]),
    (8.85, [("Kedap", 7.82, ""), ("udara,", 8.14, "box")]),
    (9.68, [("letak", 8.97, ""), ("gula,", 9.25, "")]),
    (10.75, [("semut", 9.74, "box"), ("tak", 10.04, ""), ("masuk.", 10.20, "")]),
    (12.22, [("Ni,", 10.87, ""), ("letak", 11.40, ""), ("kerepik,", 11.58, "box")]),
    (13.67, [("dia", 12.32, ""), ("tak", 12.85, ""), ("meliut,", 13.16, "serif")]),
    (14.66, [("tak", 13.83, ""), ("masuk", 14.00, ""), ("angin.", 14.30, "box")]),
    (16.45, [("Warna dia", 14.75, ""), ("jernih", 15.39, "box"), ("macam ni,", 15.89, "")]),
    (17.50, [("senang", 16.52, ""), ("kita nak", 16.91, ""), ("tengok", 17.25, "")]),
    (18.25, [("belah", 17.57, ""), ("dalam.", 17.80, "serif")]),
    (20.00, [("Pemegang pun", 18.32, ""), ("sangat", 18.95, ""), ("selesa.", 19.31, "box")]),
    (21.45, [("Berminat", 20.07, ""), ("dengan", 20.70, "")]),
    (22.80, [("balang", 21.55, ""), ("tiga beradik", 21.90, "box"), ("ni,", 22.50, "")]),
    (24.41, [("dapatkan", 22.85, ""), ("di", 23.15, ""), ("beg kuning.", 23.25, "serif")]),
]
HOOK = dict(start=0.15, end=1.72, text="review **balang 3 beradik**", x=350, y=1470)

CARDS = [
    dict(kind="check", start=1.76, end=7.70, kicker="01 · SIMPAN", title="Sangat *senang*",
         items=[("Gula", 2.45), ("Kekacang", 3.46), ("Keropok & kerepik", 4.75)]),
    dict(kind="check", start=7.70, end=10.74, kicker="02 · KEDAP", title="Kedap *udara*",
         items=[("Letak gula", 8.97), ("Semut tak masuk", 9.74)]),
    dict(kind="check", start=10.74, end=14.66, kicker="03 · KEREPIK", title="Tak *masuk angin*",
         items=[("Letak kerepik", 11.40), ("Tak masuk angin", 13.83)]),
    dict(kind="check", start=14.66, end=18.25, kicker="04 · JERNIH", title="Nampak *belah dalam*",
         items=[("Warna jernih", 15.39), ("Senang tengok dalam", 17.25)]),
    dict(kind="icon", start=18.25, end=20.02, kicker="05 · PEMEGANG", title="Sangat *selesa*", icon="heart"),
]
RAIL = dict(start=1.76, end=20.02, side="right",
            steps=[(1.76, "Simpan"), (7.70, "Kedap udara"), (10.74, "Kerepik"), (14.66, "Jernih"), (18.25, "Pemegang")])
CTA = dict(start=20.02, button_at=22.15, button="Tekan *beg kuning*",
           items=["Balang 3 beradik", "Kedap udara", "Semut tak masuk", "Pemegang selesa"])
