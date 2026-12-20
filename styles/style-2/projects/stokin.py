# Stokin murah (Drive 1MgWZZ8oDhKE3ixW4znSFrJ9-LJrd2jgm)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.00, 1.50),     # klik + "Sto…" tersalah sebut sebelum "Stokin" (owner: buang saat pertama)
    (5.60, 6.36),     # "ni / haa" (pulau sendiri antara dua ayat)
    (14.13, 18.14),   # "Okey, mana nak dapat? Okey," (soalan berulang)
    (23.02, 23.64),   # "Haa"
]
SRC_END = 26.15
TAIL = 1.2
# owner: "terlalu banyak sebutan terpotong" – hujung perkataan perlahan (-35..-44 dB) terpotong oleh potongan jeda auto
SILENCE_DB = -46
MIN_SILENCE = 0.40
PAD = 0.22

END = 19.10           # dari --plan
CAPTION_Y = 655

CAPTIONS = [
    (0.93, [("Stokin", 0.03, "box"), ("murah,", 0.39, "serif")]),
    (1.50, [("guys.", 0.93, "")]),
    (2.88, [("Mana", 1.50, ""), ("nak", 1.75, ""), ("dapat", 2.19, ""), ("dengan", 2.46, "")]),
    (3.69, [("harga", 2.88, "box"), ("yang", 3.36, ""), ("tak", 3.50, "")]),
    (4.13, [("masuk akal.", 3.69, "serif")]),
    (5.09, [("Saya", 4.13, ""), ("macam", 4.59, ""), ("nak", 4.74, ""), ("bagi", 4.88, "")]),   # perkataan selepas "saya" tak jelas ("lew") – SAHKAN
    (5.84, [("sedekah", 5.09, "serif"), ("pula.", 5.51, "")]),
    (7.19, [("Ada", 5.84, ""), ("pelbagai", 6.32, "box"), ("warna,", 6.89, "")]),
    (7.73, [("hitam,", 7.19, "box")]),
    (8.99, [("putih,", 7.73, "box")]),
    (9.86, [("krim,", 8.99, "box")]),
    (10.61, [("kelabu,", 9.86, "box")]),
    (11.51, [("coklat,", 10.61, "box")]),
    (11.97, [("warna", 11.51, ""), ("kopi.", 11.67, "serif")]),
    (12.75, [("Untuk", 11.97, ""), ("bagi", 12.13, ""), ("anak", 12.33, ""), ("sekolah,", 12.48, "box")]),
    (13.59, [("untuk", 12.75, ""), ("nak", 13.20, ""), ("pakai", 13.32, "")]),
    (15.29, [("jalan-jalan,", 13.59, "serif")]),
    (16.01, [("ataupun", 15.29, ""), ("nak", 15.59, ""), ("pakai", 15.77, "")]),
    (16.64, [("santai-santai.", 16.01, "serif")]),
    (17.49, [("Berminat,", 16.64, ""), ("klik", 17.01, "")]),
    (18.40, [("beg kuning", 17.49, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **stokin murah**", x=350, y=1330)  # stokin dipegang paras dada

CARDS = [
    dict(kind="icon", start=1.50, end=5.84, kicker="01 · HARGA", title="Tak masuk *akal*", icon="tag"),
    dict(kind="chips", start=5.84, end=11.97, kicker="02 · PILIHAN", title="Pelbagai *warna*",
         chips=["Hitam", "Putih", "Krim", "Kelabu", "Coklat", "Kopi"], chips_at=7.19,
         colors=["#1E1E1E", "#FFFFFF", "#EFE6CF", "#9A9A9A", "#5A3324", "#C8A27A"], colors_at=7.27),  # warna ikut stokin dalam video
    dict(kind="check", start=11.97, end=16.40, kicker="03 · SESUAI", title="Sangat *sesuai*",
         items=[("Anak sekolah", 12.48), ("Jalan-jalan", 13.59), ("Santai-santai", 16.01)]),
]
RAIL = dict(start=1.50, end=16.40, steps=[(1.50, "Harga"), (5.84, "Warna"), (11.97, "Sesuai")])
CTA = dict(start=16.40, button_at=16.64, button="Tekan *beg kuning*",
           items=["Harga tak masuk akal", "6 pilihan warna", "Sekolah & santai"])
