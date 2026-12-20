# Stokin murah (Drive 1MgWZZ8oDhKE3ixW4znSFrJ9-LJrd2jgm)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.00, 1.50),     # klik + "Sto…" tersalah sebut sebelum "Stokin" (owner: buang saat pertama)
    (14.50, 18.14),   # "Okey, mana nak dapat? Okey," (soalan berulang) – "-pi" kopi 14.28–14.45 dikekalkan (owner)
    (23.30, 23.64),   # sebelum "Berminat" – "-tai" santai 23.13–23.25 dikekalkan (owner)
]
SRC_END = 26.15
TAIL = 1.2
# owner: "terlalu banyak sebutan terpotong" – hujung perkataan perlahan (-35..-44 dB) terpotong oleh potongan jeda auto
SILENCE_DB = -44
MIN_SILENCE = 0.40
PAD = 0.22

END = 20.41           # dari --plan
CAPTION_Y = 655

CAPTIONS = [
    (0.93, [("Stokin", 0.03, "box"), ("murah,", 0.39, "serif")]),
    (1.50, [("guys.", 0.93, "")]),
    (2.88, [("Mana", 1.50, ""), ("nak", 1.75, ""), ("dapat", 2.19, ""), ("dengan", 2.46, "")]),
    (3.69, [("harga", 2.88, "box"), ("yang", 3.36, ""), ("tak", 3.50, "")]),
    (4.89, [("masuk akal", 3.69, "serif"), ("ni.", 4.40, "")]),
    (5.85, [("Saya", 4.89, ""), ("macam", 5.35, ""), ("nak", 5.50, ""), ("bagi", 5.64, "")]),   # perkataan selepas "saya" tak jelas ("lew") – SAHKAN
    (6.60, [("sedekah", 5.85, "serif"), ("pula.", 6.27, "")]),
    (7.95, [("Ada", 6.60, ""), ("pelbagai", 7.08, "box"), ("warna,", 7.65, "")]),
    (8.49, [("hitam,", 7.95, "box")]),
    (9.67, [("putih,", 8.49, "box")]),
    (10.54, [("krim,", 9.67, "box")]),
    (11.29, [("kelabu,", 10.54, "box")]),
    (12.19, [("coklat,", 11.29, "box")]),
    (13.02, [("warna", 12.19, ""), ("kopi.", 12.42, "serif")]),
    (13.80, [("Untuk", 13.02, ""), ("bagi", 13.18, ""), ("anak", 13.38, ""), ("sekolah,", 13.53, "box")]),
    (14.64, [("untuk", 13.80, ""), ("nak", 14.25, ""), ("pakai", 14.37, "")]),
    (16.32, [("jalan-jalan,", 14.64, "serif")]),
    (17.04, [("ataupun", 16.32, ""), ("nak", 16.62, ""), ("pakai", 16.80, "")]),
    (17.95, [("santai-santai.", 17.04, "serif")]),
    (18.80, [("Berminat,", 17.95, ""), ("klik", 18.32, "")]),
    (19.70, [("beg kuning", 18.80, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **stokin murah**", x=350, y=1330)  # stokin dipegang paras dada

CARDS = [
    dict(kind="icon", start=1.50, end=6.60, kicker="01 · HARGA", title="Tak masuk *akal*", icon="tag"),
    dict(kind="chips", start=6.60, end=13.02, kicker="02 · PILIHAN", title="Pelbagai *warna*",
         chips=["Hitam", "Putih", "Krim", "Kelabu", "Coklat", "Kopi"], chips_at=7.95,
         colors=["#1E1E1E", "#FFFFFF", "#EFE6CF", "#9A9A9A", "#5A3324", "#C8A27A"], colors_at=8.03),  # warna ikut stokin dalam video
    dict(kind="check", start=13.02, end=17.70, kicker="03 · SESUAI", title="Sangat *sesuai*",
         items=[("Anak sekolah", 13.53), ("Jalan-jalan", 14.64), ("Santai-santai", 17.04)]),
]
RAIL = dict(start=1.50, end=17.70, steps=[(1.50, "Harga"), (6.60, "Warna"), (13.02, "Sesuai")])
CTA = dict(start=17.70, button_at=17.95, button="Tekan *beg kuning*",
           items=["Harga tak masuk akal", "6 pilihan warna", "Sekolah & santai"])
# Cover: python3 -I tools/cover/make_cover.py <raw> 24.6 cover.png --style 2 --kicker "stokin · harga murah" --title "Stokin *murah*" --pills "Pelbagai warna,Anak sekolah,Santai" --y 1350
