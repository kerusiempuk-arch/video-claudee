# Kain lap dapur (Drive 1C0GCokuKo_fHlW9VQ4JSlkkLY0WvSEvm)
REMOVE = [
    (0.0, 0.41),    # "Aa"
    (8.3, 10.15),   # "Okay, aa"
    (11.9, 12.11),  # "Ha"
    (14.2, 14.72),  # "Okay"
    (16.1, 25.2),   # bawa kain ke sinki + "Okey" x2
    (31.0, 47.55),  # bilas bawah paip (bunyi air, tiada suara) + "Okay"
    (49.9, 55.94),  # "Aa, okay, kita tengok meji dia" (tak jelas) + "Haa"
]
SRC_END = 65.6
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 25.50
CAPTION_Y = 655

CAPTIONS = [
    (1.40, [("Tengok,", 0.06, ""), ("lepas", 0.52, ""), ("masak", 0.95, "")]),
    (2.80, [("dapur", 1.40, "box"), ("berminyak,", 2.01, "serif")]),
    (3.52, [("aku", 2.80, ""), ("nak", 3.04, ""), ("lap", 3.28, "")]),
    (4.40, [("pakai", 3.52, ""), ("kain", 3.85, "box"), ("ni.", 4.14, "")]),
    (5.44, [("Aku", 4.40, ""), ("lap", 4.66, ""), ("saja,", 4.92, "")]),
    (6.28, [("senang.", 5.44, "serif")]),
    (7.25, [("Sekarang", 6.28, ""), ("kita", 6.71, ""), ("tengok", 6.95, "")]),
    (7.72, [("kain", 7.25, "box"), ("ni,", 7.45, "")]),
    (8.44, [("dah", 7.72, ""), ("nampak", 7.94, ""), ("dah", 8.29, "")]),
    (9.48, [("kotoran", 8.44, "box"), ("berminyak.", 9.05, "serif")]),
    (10.15, [("Sekarang", 9.48, ""), ("aku", 9.92, ""), ("nak", 9.99, "")]),
    (10.85, [("cuci", 10.15, "box"), ("balik.", 10.31, "")]),
    (11.49, [("Kita", 10.85, ""), ("tengok", 10.95, "")]),
    (13.40, [("tanpa", 11.49, ""), ("menggunakan", 11.68, ""), ("sabun.", 12.44, "serif")]),
    (15.78, [("Siap,", 15.44, "")]),
    (16.71, [("aku", 15.78, ""), ("perah", 15.84, "box"), ("dulu", 16.42, "")]),
    (17.22, [("sekejap.", 16.71, "")]),
    (18.20, [("Tengok,", 17.22, ""), ("tak", 17.58, ""), ("nampak", 17.78, "")]),
    (19.62, [("kotoran", 18.20, "box"), ("dah", 18.60, ""), ("hilang.", 18.95, "serif")]),
    (20.60, [("Nampak,", 19.62, ""), ("seperti", 20.15, ""), ("baru", 20.40, "box")]),
    (21.66, [("kembali.", 20.60, "serif")]),
    (22.58, [("Berminat", 21.68, ""), ("dengan", 22.20, "")]),
    (23.99, [("kain lap", 22.58, "box"), ("dapur", 23.00, ""), ("ni,", 23.39, "")]),
    (24.50, [("dapatkan", 23.99, ""), ("di", 24.40, "")]),
    (25.50, [("beg kuning", 24.50, "serif"), ("ni.", 24.82, "")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **kain lap dapur**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.40, end=9.48, kicker="01 · LAP DAPUR", title="Lap *senang*",
         items=[("Dapur berminyak", 2.01), ("Lap saja, senang", 5.44)]),
    dict(kind="icon", start=9.48, end=15.41, kicker="02 · CUCI", title="Tanpa *sabun*", icon="bolt"),
    dict(kind="check", start=17.22, end=21.66, kicker="03 · HASIL", title="Seperti *baru*",
         items=[("Kotoran hilang", 18.95), ("Seperti baru kembali", 20.60)]),
]
RAIL = dict(start=1.40, end=21.66, steps=[(1.40, "Lap"), (9.48, "Cuci"), (17.22, "Hasil")])
CTA = dict(start=21.66, button_at=23.99, button="Tekan *beg kuning*",
           items=["Lap dapur berminyak, senang", "Cuci tanpa sabun", "Kotoran hilang, seperti baru"])
