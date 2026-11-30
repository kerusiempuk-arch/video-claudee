# Kain lap serat buluh (Drive 1oW1-fRS1CWP2M8JS_ZJRu8aYFGf_sScR)
REMOVE = [
    (10.95, 14.38),  # "Kain ni dibuat daripada serat buluh" pertama + "aa" – diulang
    (17.38, 17.96),  # "okey"
    (20.33, 24.20),  # "okey" + jeda / bunyi tepuk
    (29.40, 30.40),  # "okey, aa"
]
SRC_END = 36.95
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 25.44
CAPTION_Y = 545   # kain dipegang paras dada (~600–960) – kapsyen terus bawah dagu

CAPTIONS = [
    (1.11, [("Sebelum", 0.02, ""), ("ni", 0.60, ""), ("nak", 0.82, "")]),
    (2.16, [("lap", 1.11, ""), ("meja", 1.37, "box"), ("pakai", 1.71, "")]),
    (3.02, [("kain", 2.16, ""), ("buruk", 2.46, "serif")]),
    (4.70, [("ataupun", 3.04, ""), ("pakai", 3.67, ""), ("tisu.", 4.10, "box")]),
    (5.60, [("Sekarang", 4.70, ""), ("ni", 5.20, ""), ("dah", 5.32, ""), ("ada", 5.44, "")]),
    (6.53, [("kain", 5.62, ""), ("lap.", 5.92, "serif")]),
    (7.40, [("Ini", 6.56, ""), ("kain", 6.80, ""), ("lap", 7.18, "")]),
    (9.90, [("serat", 7.66, ""), ("buluh.", 8.17, "box")]),
    (10.95, [("Kain", 9.92, ""), ("ni", 10.25, ""), ("dibuat", 10.55, "")]),
    (12.26, [("daripada", 10.95, ""), ("serat", 11.40, ""), ("buluh,", 11.75, "serif")]),
    (13.40, [("nak", 12.29, ""), ("lap", 12.55, ""), ("meja", 12.86, "box")]),
    (14.40, [("lagi", 13.43, ""), ("senang.", 13.76, "serif")]),
    (15.40, [("Kita", 14.42, ""), ("boleh", 14.75, ""), ("guna", 15.05, "")]),
    (16.22, [("banyak", 15.40, ""), ("kali,", 15.80, "box")]),
    (17.33, [("lepas", 16.22, ""), ("lah", 16.55, ""), ("kita", 16.82, "")]),
    (18.38, [("cuci", 17.33, "serif"), ("saja,", 17.54, ""), ("kemudian", 17.75, "")]),
    (19.47, [("boleh", 18.38, ""), ("guna.", 18.92, "box")]),
    (20.65, [("Sangat", 19.50, ""), ("banyak", 19.85, ""), ("dia", 20.20, ""), ("bagi", 20.40, "")]),
    (21.95, [("dengan", 20.72, ""), ("satu", 21.10, ""), ("harga,", 21.40, "box")]),
    (22.99, [("dua", 21.95, ""), ("gulungan.", 22.20, "serif")]),
    (24.36, [("Berminat", 22.99, ""), ("dapatkan", 23.50, ""), ("di", 24.15, "")]),
    (25.44, [("beg kuning", 24.36, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **kain lap serat buluh**", x=350, y=1250)  # bawah kain

CARDS = [
    dict(kind="vs", start=3.02, end=6.53, kicker="SEBELUM NI", old="Kain buruk", new="Kain lap", new_at=5.62),
    dict(kind="check", start=6.53, end=12.26, kicker="01 · BAHAN", title="Serat *buluh*",
         items=[("Kain lap serat buluh", 8.17), ("Dibuat daripada buluh", 11.75)]),
    dict(kind="icon", start=12.26, end=14.27, kicker="02 · LAP MEJA", title="Lagi *senang*", icon="star"),
    dict(kind="check", start=14.27, end=19.47, kicker="03 · GUNA SEMULA", title="Guna *banyak kali*",
         items=[("Guna banyak kali", 15.80), ("Cuci saja", 17.33), ("Boleh guna semula", 18.92)]),
    dict(kind="check", start=19.47, end=22.70, kicker="04 · BERBALOI", title="Satu harga, *dua gulungan*",
         items=[("Sangat banyak", 19.85), ("2 gulungan satu harga", 22.20)]),
]
RAIL = dict(start=6.53, end=22.70, steps=[(6.53, "Serat buluh"), (12.26, "Lap meja"), (14.27, "Guna semula"), (19.47, "2 gulungan")])
CTA = dict(start=22.70, button_at=23.50, button="Tekan *beg kuning*",
           items=["Serat buluh", "Lap meja lagi senang", "Guna banyak kali", "2 gulungan satu harga"])
