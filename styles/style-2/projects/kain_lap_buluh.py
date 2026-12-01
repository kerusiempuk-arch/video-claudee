# Kain lap dapur (serat buluh) (Drive 1oW1-fRS1CWP2M8JS_ZJRu8aYFGf_sScR)
REMOVE = [
    (8.86, 17.96),   # owner: buang saat 8–12 (preview) – "buluh" panjang + "kain ni dibuat daripada serat buluh" (2x) + "aa", "okey"
    (20.33, 24.20),  # "okey" + jeda / bunyi tepuk
    (29.40, 30.40),  # "okey, aa"
]
SRC_END = 36.95
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 21.26
CAPTION_Y = 545   # kain dipegang paras dada (~600–960) – kapsyen terus bawah dagu

CAPTIONS = [
    (1.11, [("Sebelum", 0.02, ""), ("ni", 0.60, ""), ("nak", 0.82, "")]),
    (2.16, [("lap", 1.11, ""), ("meja", 1.37, "box"), ("pakai", 1.71, "")]),
    (3.02, [("kain", 2.16, ""), ("buruk", 2.46, "serif")]),
    (4.70, [("ataupun", 3.04, ""), ("pakai", 3.67, ""), ("tisu.", 4.10, "box")]),
    (5.60, [("Sekarang", 4.70, ""), ("ni", 5.20, ""), ("dah", 5.32, ""), ("ada", 5.44, "")]),
    (6.53, [("kain", 5.62, ""), ("lap.", 5.92, "serif")]),
    (7.42, [("Ini", 6.53, ""), ("kain", 6.93, ""), ("lap", 7.18, "")]),
    (8.08, [("serat", 7.42, ""), ("buluh,", 7.72, "box")]),
    (9.22, [("nak", 8.11, ""), ("lap", 8.37, ""), ("meja", 8.68, "box")]),
    (10.22, [("lagi", 9.25, ""), ("senang.", 9.58, "serif")]),
    (11.22, [("Kita", 10.24, ""), ("boleh", 10.57, ""), ("guna", 10.87, "")]),
    (12.04, [("banyak", 11.22, ""), ("kali,", 11.62, "box")]),
    (13.15, [("lepas", 12.04, ""), ("lah", 12.37, ""), ("kita", 12.64, "")]),
    (14.20, [("cuci", 13.15, "serif"), ("saja,", 13.36, ""), ("kemudian", 13.57, "")]),
    (15.29, [("boleh", 14.20, ""), ("guna.", 14.74, "box")]),
    (16.47, [("Sangat", 15.32, ""), ("banyak", 15.67, ""), ("dia", 16.02, ""), ("bagi", 16.22, "")]),
    (17.77, [("dengan", 16.54, ""), ("satu", 16.92, ""), ("harga,", 17.22, "box")]),
    (18.81, [("dua", 17.77, ""), ("gulungan.", 18.02, "serif")]),
    (20.18, [("Berminat", 18.81, ""), ("dapatkan", 19.32, ""), ("di", 19.97, "")]),
    (21.26, [("beg kuning", 20.18, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **kain lap dapur**", x=350, y=1250)  # bawah kain

CARDS = [
    dict(kind="vs", start=3.02, end=6.53, kicker="SEBELUM NI", old="Kain buruk", new="Kain lap", new_at=5.62),
    dict(kind="check", start=6.53, end=10.09, kicker="01 · SERAT BULUH", title="Lap meja *senang*",
         items=[("Kain lap serat buluh", 7.72), ("Lap meja lagi senang", 9.58)]),
    dict(kind="check", start=10.09, end=15.29, kicker="02 · GUNA SEMULA", title="Guna *banyak kali*",
         items=[("Guna banyak kali", 11.62), ("Cuci saja", 13.15), ("Boleh guna semula", 14.74)]),
    dict(kind="check", start=15.29, end=18.52, kicker="03 · BERBALOI", title="Satu harga, *dua gulungan*",
         items=[("Sangat banyak", 15.67), ("2 gulungan satu harga", 18.02)]),
]
RAIL = dict(start=6.53, end=18.52, steps=[(6.53, "Serat buluh"), (10.09, "Guna semula"), (15.29, "2 gulungan")])
CTA = dict(start=18.52, button_at=19.32, button="Tekan *beg kuning*",
           items=["Serat buluh", "Lap meja lagi senang", "Guna banyak kali", "2 gulungan satu harga"])
