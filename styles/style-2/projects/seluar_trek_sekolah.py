# Seluar trek sekolah anak (Drive 1p-475rNlvmo7BZXrF5uCQl2gzakhCeR_)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
# Cover: tools/cover/make_cover.py raw.mp4 31.0 cover.png --style 2 --kicker "seluar sekolah · anak" --title "Seluar *trek*" --pills "Banyak poket,Poket berzip,Kain tebal" --y 1450
REMOVE = [
    (5.02, 5.44),    # "aa" selepas "sekolah"
    (6.98, 9.15),    # "poket pun dalam, okay, aa" (ulangan – kekal "poket dalam, kanan kiri…")
    (15.12, 15.45),  # "aa" selepas "duit" (klip dari 15.46 masih "dalam ni" penuh)
    (17.36, 18.30),  # "okey" selepas "tak jatuh"
    (20.40, 20.99),  # "aa" selepas "sangat selesa"
    (21.95, 23.20),  # jeda panjang selepas "kalau yang biasa"
]
SRC_END = 32.71
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 26.45
CAPTION_Y = 655

CAPTIONS = [
    (0.99, [("Seluar", 0.20, ""), ("trek", 0.49, "box"), ("aku", 0.74, "")]),
    (2.55, [("baru", 0.99, ""), ("beli", 1.32, ""), ("kat", 1.66, ""), ("anak aku,", 1.81, "serif")]),
    (3.96, [("untuk", 2.60, ""), ("bagi", 3.02, ""), ("kat", 3.35, ""), ("dia", 3.52, "")]),
    (4.84, [("pakai", 3.96, ""), ("nanti", 4.16, ""), ("sekolah.", 4.45, "box")]),
    (6.54, [("Tengok,", 4.90, ""), ("ada", 5.70, ""), ("poket,", 6.00, "serif")]),
    (7.52, [("poket", 6.54, ""), ("dalam,", 6.90, "box")]),
    (8.70, [("kanan", 7.52, ""), ("kiri,", 8.10, "serif")]),
    (9.80, [("belakang-belakang", 8.70, "box"), ("dia.", 9.60, "")]),
    (11.40, [("Poket", 9.80, ""), ("ada", 10.36, ""), ("zip", 10.69, "box"), ("lagi,", 11.05, "")]),
    (12.19, [("nak", 11.40, ""), ("letak", 11.62, ""), ("duit,", 11.90, "serif")]),
    (13.48, [("dalam", 12.19, ""), ("ni", 12.48, ""), ("lebih", 12.59, ""), ("selamat,", 12.88, "box")]),
    (14.01, [("tak", 13.48, ""), ("jatuh.", 13.75, "serif")]),
    (15.00, [("Kain", 14.01, ""), ("pun", 14.46, ""), ("tebal,", 14.60, "box")]),
    (16.12, [("sangat", 15.00, ""), ("selesa.", 15.41, "serif")]),
    (17.24, [("Kalau", 16.12, ""), ("yang", 16.47, ""), ("biasa,", 16.75, "box")]),
    (18.61, [("pakai", 17.24, ""), ("ni", 17.59, ""), ("terjatuh,", 17.78, "serif")]),
    (19.20, [("terus", 18.61, ""), ("terkoyak", 18.78, "box")]),
    (20.08, [("kepala", 19.20, ""), ("lutut.", 19.48, "serif")]),
    (21.60, [("Yang", 20.08, ""), ("ni", 20.40, ""), ("memang", 20.56, ""), ("tebal.", 21.06, "box")]),
    (22.72, [("Berminat", 21.60, "serif"), ("dengan", 22.24, "")]),
    (23.88, [("seluar", 22.72, ""), ("trek", 23.20, "box"), ("ni", 23.44, "")]),
    (25.12, [("untuk", 23.88, ""), ("bagi", 24.06, ""), ("kat", 24.26, ""), ("anak sekolah,", 24.36, "serif")]),
    (26.45, [("dapatkan", 25.12, ""), ("di", 25.53, ""), ("beg kuning.", 25.70, "box")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **seluar trek**", x=350, y=860)

CARDS = [
    dict(kind="check", start=4.84, end=9.80, kicker="01 · POKET", title="Banyak *poket*",
         items=[("Poket dalam", 6.54), ("Kanan kiri", 7.52), ("Belakang", 8.70)]),
    dict(kind="check", start=9.80, end=14.01, kicker="02 · ZIP", title="Poket *berzip*",
         items=[("Ada zip", 10.69), ("Letak duit", 11.90), ("Selamat, tak jatuh", 12.88)]),
    dict(kind="check", start=14.01, end=16.12, kicker="03 · SELESA", title="Kain *tebal*",
         items=[("Kain tebal", 14.60), ("Sangat selesa", 15.41)]),
    dict(kind="vs", start=16.12, end=21.60, kicker="04 · SELUAR BIASA", old="Lutut koyak", new="Tebal", new_at=20.56),
]
RAIL = dict(start=4.84, end=21.60, steps=[(4.84, "Poket"), (9.80, "Zip"), (14.01, "Selesa"), (16.12, "Tebal")])
CTA = dict(start=21.60, button_at=24.25, button="Tekan *beg kuning*",
           items=["Banyak poket", "Poket berzip", "Kain tebal, selesa"])
