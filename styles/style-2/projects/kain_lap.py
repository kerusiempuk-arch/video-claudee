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
PAD = 0.15           # jeda tinggal ~0.3 s supaya "Nampak" tak terputus (owner)
VOICE_BOOST = [(59.27, 59.50, 10)]  # "-pak" dalam "Nampak" disebut perlahan – owner: sebutan terputus

# --- overlay, masa ikut video SELEPAS dipotong
END = 27.74
CAPTION_Y = 655

CAPTIONS = [
    (1.58, [("Tengok,", 0.06, ""), ("lepas", 0.70, ""), ("masak", 1.13, "")]),
    (2.98, [("dapur", 1.58, "box"), ("berminyak,", 2.19, "serif")]),
    (3.70, [("aku", 2.98, ""), ("nak", 3.22, ""), ("lap", 3.46, "")]),
    (4.58, [("pakai", 3.70, ""), ("kain", 4.03, "box"), ("ni.", 4.32, "")]),
    (5.80, [("Aku", 4.58, ""), ("lap", 5.02, ""), ("saja,", 5.28, "")]),
    (6.82, [("senang.", 5.80, "serif")]),
    (7.88, [("Sekarang", 6.82, ""), ("kita", 7.34, ""), ("tengok", 7.58, "")]),
    (8.44, [("kain", 7.88, "box"), ("ni,", 8.08, "")]),
    (9.34, [("dah", 8.44, ""), ("nampak", 8.66, ""), ("dah", 9.01, "")]),
    (10.38, [("kotoran", 9.34, "box"), ("berminyak.", 9.95, "serif")]),
    (11.13, [("Sekarang", 10.38, ""), ("aku", 10.90, ""), ("nak", 10.97, "")]),
    (11.92, [("cuci", 11.13, "box"), ("balik.", 11.29, "")]),
    (12.56, [("Kita", 11.92, ""), ("tengok", 12.02, "")]),
    (14.65, [("tanpa", 12.56, ""), ("menggunakan", 12.75, ""), ("sabun.", 13.51, "serif")]),
    (17.03, [("Siap,", 16.69, "")]),
    (18.14, [("aku", 17.03, ""), ("perah", 17.27, "box"), ("dulu", 17.85, "")]),
    (18.74, [("sekejap.", 18.14, "")]),
    (19.90, [("Tengok,", 18.74, ""), ("tak", 19.28, ""), ("nampak", 19.48, "")]),
    (21.50, [("kotoran", 19.90, "box"), ("dah", 20.30, ""), ("hilang.", 20.65, "serif")]),
    (22.66, [("Nampak,", 21.50, ""), ("seperti", 22.21, ""), ("baru", 22.46, "box")]),
    (23.72, [("kembali.", 22.66, "serif")]),
    (24.82, [("Berminat", 23.74, ""), ("dengan", 24.26, "")]),
    (26.23, [("kain lap", 24.82, "box"), ("dapur", 25.24, ""), ("ni,", 25.63, "")]),
    (26.74, [("dapatkan", 26.23, ""), ("di", 26.64, "")]),
    (27.74, [("beg kuning", 26.74, "serif"), ("ni.", 27.06, "")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **kain lap dapur**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.58, end=10.38, kicker="01 · LAP DAPUR", title="Lap *senang*",
         items=[("Dapur berminyak", 2.19), ("Lap saja, senang", 5.80)]),
    dict(kind="icon", start=10.38, end=16.66, kicker="02 · CUCI", title="Tanpa *sabun*", icon="bolt"),
    dict(kind="check", start=18.74, end=23.72, kicker="03 · HASIL", title="Seperti *baru*",
         items=[("Kotoran hilang", 20.65), ("Seperti baru kembali", 22.66)]),
]
RAIL = dict(start=1.58, end=23.72, steps=[(1.58, "Lap"), (10.38, "Cuci"), (18.74, "Hasil")])
CTA = dict(start=23.72, button_at=26.23, button="Tekan *beg kuning*",
           items=["Lap dapur berminyak, senang", "Cuci tanpa sabun", "Kotoran hilang, seperti baru"])
