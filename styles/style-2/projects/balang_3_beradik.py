# Balang 3 beradik (Drive 1ZTbm4du0EhwhZbWPVxNa_mkimZr1UnXG)
REMOVE = [
    (6.95, 9.12),    # "aa, sangat senang" (owner: buang) + "aa, ni"
    (15.12, 16.30),  # "okey, aa"
    (18.80, 19.24),  # "aa"
    (24.60, 25.14),  # bunyi "a" pendek sebelum "berminat"
]
SRC_END = 29.55
TAIL = 1.2
AUDIO_END = 29.12    # bunyi klik balang selepas "beg kuning"
END = 23.21
CAPTION_Y = 1330      # balang dipegang bawah dagu (~650-1300) hampir sepanjang video -> kapsyen bawah produk
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.69, [("Balang", 0.23, ""), ("tiga beradik,", 0.69, "box")]),
    (2.90, [("nak", 1.85, ""), ("letak", 2.14, ""), ("gula,", 2.45, "box")]),
    (4.15, [("nak", 2.96, ""), ("letak", 3.20, ""), ("kekacang,", 3.46, "box")]),
    (5.65, [("nak", 4.26, ""), ("letak", 4.50, ""), ("keropok goreng", 4.75, "box")]),
    (6.71, [("ataupun", 5.70, ""), ("kerepik,", 6.08, "box")]),
    (7.90, [("Kedap", 6.87, ""), ("udara,", 7.19, "box")]),
    (8.73, [("letak", 8.02, ""), ("gula,", 8.30, "")]),
    (9.80, [("semut", 8.79, "box"), ("tak", 9.09, ""), ("masuk.", 9.25, "")]),
    (11.27, [("Ni,", 9.92, ""), ("letak", 10.45, ""), ("kerepik,", 10.63, "box")]),
    (12.72, [("dia", 11.37, ""), ("tak", 11.90, ""), ("meliut,", 12.21, "serif")]),
    (13.71, [("tak", 12.88, ""), ("masuk", 13.05, ""), ("angin.", 13.35, "box")]),
    (15.50, [("Warna dia", 13.80, ""), ("jernih", 14.44, "box"), ("macam ni,", 14.94, "")]),
    (16.55, [("senang", 15.57, ""), ("kita nak", 15.96, ""), ("tengok", 16.30, "")]),
    (17.30, [("belah", 16.62, ""), ("dalam.", 16.85, "serif")]),
    (18.80, [("Pemegang pun", 17.37, ""), ("sangat", 18.00, ""), ("selesa.", 18.36, "box")]),
    (20.25, [("Berminat", 18.87, ""), ("dengan", 19.50, "")]),
    (21.60, [("balang", 20.35, ""), ("tiga beradik", 20.70, "box"), ("ni,", 21.30, "")]),
    (23.21, [("dapatkan", 21.65, ""), ("di", 21.95, ""), ("beg kuning.", 22.05, "serif")]),
]
HOOK = dict(start=0.15, end=1.72, text="review **balang 3 beradik**", x=350, y=1470)

CARDS = [
    dict(kind="check", start=1.76, end=6.75, kicker="01 · SIMPAN", title="Boleh *letak*",
         items=[("Gula", 2.45), ("Kekacang", 3.46), ("Keropok & kerepik", 4.75)]),
    dict(kind="check", start=6.75, end=9.79, kicker="02 · KEDAP", title="Kedap *udara*",
         items=[("Letak gula", 8.02), ("Semut tak masuk", 8.79)]),
    dict(kind="check", start=9.79, end=13.71, kicker="03 · KEREPIK", title="Tak *masuk angin*",
         items=[("Letak kerepik", 10.45), ("Tak masuk angin", 12.88)]),
    dict(kind="check", start=13.71, end=17.30, kicker="04 · JERNIH", title="Nampak *belah dalam*",
         items=[("Warna jernih", 14.44), ("Senang tengok dalam", 16.30)]),
    dict(kind="icon", start=17.30, end=18.82, kicker="05 · PEMEGANG", title="Sangat *selesa*", icon="heart"),
]
RAIL = dict(start=1.76, end=18.82, side="right",
            steps=[(1.76, "Simpan"), (6.75, "Kedap udara"), (9.79, "Kerepik"), (13.71, "Jernih"), (17.30, "Pemegang")])
CTA = dict(start=18.82, button_at=20.95, button="Tekan *beg kuning*",
           items=["Balang 3 beradik", "Kedap udara", "Semut tak masuk", "Pemegang selesa"])
