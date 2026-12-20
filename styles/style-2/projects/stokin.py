# Stokin murah (Drive 1MgWZZ8oDhKE3ixW4znSFrJ9-LJrd2jgm)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.00, 1.00),     # klik di awal
    (5.60, 6.42),     # "ni / haa" (pulau sendiri antara dua ayat)
    (14.13, 18.20),   # "Okey, mana nak dapat? Okey," (soalan berulang)
    (22.97, 23.72),   # "Haa"
]
SRC_END = 26.15
TAIL = 1.2

END = 18.04           # dari --plan
CAPTION_Y = 655

CAPTIONS = [
    (1.38, [("Stokin", 0.15, "box"), ("murah,", 0.84, "serif")]),
    (1.95, [("guys.", 1.38, "")]),
    (3.33, [("Mana", 1.95, ""), ("nak", 2.20, ""), ("dapat", 2.64, ""), ("dengan", 2.91, "")]),
    (4.14, [("harga", 3.33, "box"), ("yang", 3.81, ""), ("tak", 3.95, "")]),
    (4.55, [("masuk akal.", 4.14, "serif")]),
    (5.45, [("Saya", 4.55, ""), ("macam", 4.98, ""), ("nak", 5.13, ""), ("bagi", 5.27, "")]),   # perkataan selepas "saya" tak jelas ("lew") – SAHKAN
    (6.23, [("sedekah", 5.45, "serif"), ("pula.", 5.90, "")]),
    (7.52, [("Ada", 6.23, ""), ("pelbagai", 6.65, "box"), ("warna,", 7.22, "")]),
    (8.06, [("hitam,", 7.52, "box")]),
    (9.08, [("putih,", 8.06, "box")]),
    (9.75, [("krim,", 9.08, "box")]),
    (10.50, [("kelabu,", 9.75, "box")]),
    (11.24, [("coklat,", 10.50, "box")]),
    (11.64, [("warna", 11.24, ""), ("kopi.", 11.40, "serif")]),
    (12.42, [("Untuk", 11.64, ""), ("bagi", 11.80, ""), ("anak", 12.00, ""), ("sekolah,", 12.15, "box")]),
    (13.26, [("untuk", 12.42, ""), ("nak", 12.87, ""), ("pakai", 12.99, "")]),
    (14.36, [("jalan-jalan,", 13.26, "serif")]),
    (15.08, [("ataupun", 14.36, ""), ("nak", 14.66, ""), ("pakai", 14.84, "")]),
    (15.61, [("santai-santai.", 15.08, "serif")]),
    (16.43, [("Berminat,", 15.61, ""), ("klik", 15.95, "")]),
    (17.20, [("beg kuning", 16.43, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **stokin murah**", x=350, y=1330)  # stokin dipegang paras dada

CARDS = [
    dict(kind="icon", start=1.95, end=6.23, kicker="01 · HARGA", title="Tak masuk *akal*", icon="tag"),
    dict(kind="chips", start=6.23, end=11.64, kicker="02 · PILIHAN", title="Pelbagai *warna*",
         chips=["Hitam", "Putih", "Krim", "Kelabu", "Coklat", "Kopi"], chips_at=7.52,
         colors=["#1E1E1E", "#FFFFFF", "#EFE6CF", "#9A9A9A", "#5A3324", "#C8A27A"], colors_at=7.60),  # warna ikut stokin dalam video
    dict(kind="check", start=11.64, end=15.40, kicker="03 · SESUAI", title="Sangat *sesuai*",
         items=[("Anak sekolah", 12.15), ("Jalan-jalan", 13.26), ("Santai-santai", 15.08)]),
]
RAIL = dict(start=1.95, end=15.40, steps=[(1.95, "Harga"), (6.23, "Warna"), (11.64, "Sesuai")])
CTA = dict(start=15.40, button_at=15.62, button="Tekan *beg kuning*",
           items=["Harga tak masuk akal", "6 pilihan warna", "Sekolah & santai"])
