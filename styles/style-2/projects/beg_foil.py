# Beg aluminium foil (Drive 1wjTEK14rdk21rqujBcX6OQn_XOH-L_S_)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (8.76, 9.30),     # "okay"
    (11.66, 12.22),   # "okay"
    (19.72, 20.33),   # "okay"
    (22.40, 23.45),   # "Tak terke-" (gagap, kekal "tak tercemar")
    (24.30, 24.64),   # "okay"
    (27.08, 27.50),   # "aa"
    (30.88, 32.88),   # "okay. Bag setiap" (ayat tak habis)
    (35.06, 36.14),   # "okay, aa"
    (40.15, 42.34),   # "okay, aa"
    (45.95, 47.24),   # "okay. Aa"
]
SRC_END = 50.4
TAIL = 1.2
AUDIO_END = 49.85

# --- overlay, masa ikut video SELEPAS dipotong
END = 37.14
CAPTION_Y = 655

CAPTIONS = [
    (1.78, [("Ada", 0.13, ""), ("saiz", 0.74, "")]),
    (2.59, [("L,", 1.78, "box")]),
    (4.61, [("ada", 2.59, ""), ("saiz", 4.22, "")]),
    (5.19, [("M,", 4.61, "box")]),
    (5.88, [("ada", 5.19, ""), ("saiz", 5.61, "")]),
    (6.55, [("S.", 5.88, "box")]),
    (7.74, [("Setiap", 6.55, ""), ("beg", 6.98, ""), ("ini,", 7.28, "")]),
    (8.16, [("10", 7.74, "box"), ("pieces.", 7.86, "serif")]),
    (9.00, [("Nak", 8.16, ""), ("simpan", 8.32, ""), ("ayam,", 8.67, "box")]),
    (10.00, [("nak", 9.00, ""), ("simpan", 9.30, ""), ("ikan,", 9.92, "box")]),
    (11.52, [("nak", 10.00, ""), ("simpan", 10.27, ""), ("udang,", 10.90, "box")]),
    (13.00, [("nak", 11.52, ""), ("simpan", 11.68, ""), ("daging,", 12.16, "box")]),
    (14.77, [("kita", 13.00, ""), ("asingkan", 13.40, ""), ("kepada", 14.18, "")]),
    (16.00, [("setiap", 14.77, ""), ("beg.", 15.37, "serif")]),
    (16.83, [("Bila", 16.00, ""), ("macam", 16.25, ""), ("ni,", 16.56, "")]),
    (18.12, [("makanan", 16.83, ""), ("lebih", 17.28, ""), ("bersih,", 17.69, "box")]),
    (19.01, [("tak", 18.12, ""), ("tercemar.", 18.31, "serif")]),
    (20.54, [("Ataupun", 19.01, ""), ("nak", 19.72, ""), ("simpan", 20.00, "")]),
    (21.37, [("sayur,", 20.54, "box")]),
    (22.09, [("kangkung,", 21.37, "")]),
    (23.22, [("cili,", 22.09, "")]),
    (23.91, [("carrot,", 23.22, "")]),
    (25.27, [("dalam", 23.91, ""), ("setiap", 24.61, ""), ("beg", 24.98, "")]),
    (27.00, [("yang", 25.27, ""), ("berlainan.", 25.66, "serif")]),
    (28.40, [("Seperti", 27.00, ""), ("sayur-sayur,", 27.49, "")]),
    (29.55, [("ia", 28.40, ""), ("akan", 28.54, ""), ("jadi", 28.87, ""), ("lebih", 29.23, "")]),
    (30.12, [("tahan", 29.55, ""), ("lama,", 29.69, "box")]),       # "tak lama" – SAHKAN "tahan lama"
    (31.00, [("tak", 30.12, ""), ("kecut.", 30.33, "serif")]),     # "kecuk" – SAHKAN "kecut"
    (32.00, [("Nak", 31.00, ""), ("buka,", 31.13, ""), ("nak", 31.40, ""), ("tutup", 31.54, "")]),
    (32.88, [("dia", 32.00, ""), ("macam", 32.26, ""), ("ni,", 32.69, "")]),
    (34.00, [("senang", 32.88, ""), ("saja.", 33.38, "serif")]),
    (35.00, [("Berminat,", 34.00, "")]),
    (35.78, [("dapatkan", 35.00, ""), ("di", 35.55, "")]),
    (37.14, [("beg kuning", 35.78, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **beg aluminium foil**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.13, end=6.55, kicker="PILIHAN", title="Tiga *saiz*",
         items=[("Saiz L", 1.78), ("Saiz M", 4.61), ("Saiz S", 5.88)]),
    dict(kind="icon", start=6.55, end=8.16, kicker="SETIAP BEG", title="10 *pieces*", icon="tag"),
    dict(kind="check", start=8.16, end=16.00, kicker="01 · SIMPAN", title="Asingkan *setiap beg*",
         items=[("Ayam", 8.67), ("Ikan", 9.92), ("Udang", 10.90), ("Daging", 12.16)]),
    dict(kind="check", start=16.00, end=19.01, kicker="02 · BERSIH", title="Lebih *bersih*",
         items=[("Makanan lebih bersih", 17.69), ("Tak tercemar", 18.31)]),
    dict(kind="check", start=19.01, end=27.00, kicker="03 · SAYUR", title="Simpan *sayur*",
         items=[("Kangkung", 21.37), ("Cili", 22.09), ("Carrot", 23.22)]),
    dict(kind="check", start=27.00, end=31.00, kicker="04 · TAHAN", title="Tahan *lama*",
         items=[("Tahan lama", 29.69), ("Tak kecut", 30.33)]),
    dict(kind="icon", start=31.00, end=34.00, kicker="05 · MUDAH", title="Senang *buka tutup*", icon="bolt"),
]
RAIL = dict(start=8.16, end=34.00, steps=[(8.16, "Simpan"), (16.00, "Bersih"), (19.01, "Sayur"),
                                          (27.00, "Tahan"), (31.00, "Mudah")])
CTA = dict(start=34.00, button_at=35.00, button="Tekan *beg kuning*",
           items=["Saiz L, M & S", "10 pieces setiap beg", "Makanan lebih bersih", "Sayur tahan lama"])
