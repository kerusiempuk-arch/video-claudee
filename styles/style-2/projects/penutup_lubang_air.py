# Penutup lubang air / floor drain (Drive 1wZ6TtH-HZJpF03FTukrKQYqisDzWtgrz)
REMOVE = [
    (3.30, 3.55),    # "aa" (hembus nafas)
    (6.40, 8.36),    # "dia lubang dia pangui" (tak jelas) + "aa"
    (9.92, 10.17),   # "aa"
    (16.55, 17.22),  # "okay"
    (24.40, 26.61),  # "kecaga dia" (tak jelas), "aa ni, aa"
    (32.13, 32.63),  # "aa"
]
SRC_END = 42.0
TAIL = 1.2
AUDIO_END = 41.45
# --- overlay, masa ikut video SELEPAS dipotong
END = 33.37
CAPTION_Y = 655
CAPTIONS = [
    (1.80, [("Penutup", 0.02, ""), ("lubang", 0.78, "box"), ("air.", 1.30, "serif")]),
    (3.10, [("Tengok.", 2.20, "")]),
    (4.55, [("Ni", 3.20, ""), ("feature", 3.44, "box"), ("dia,", 3.90, "")]),
    (5.57, [("belah", 4.60, ""), ("bawah", 4.96, "box"), ("ni,", 5.32, "")]),
    (6.19, [("dia", 5.60, ""), ("ada", 5.76, ""), ("spring", 6.01, "serif")]),
    (7.00, [("macam", 6.19, ""), ("tu.", 6.36, "")]),
    (8.40, [("Air", 7.00, ""), ("daripada", 7.41, ""), ("luar,", 7.98, "box")]),
    (9.86, [("melimpah", 8.40, "box"), ("ke atas", 8.96, ""), ("semua,", 9.24, "")]),
    (11.08, [("dia", 9.86, ""), ("takkan", 9.94, ""), ("masuk.", 10.45, "serif")]),
    (12.32, [("Dia", 11.08, ""), ("kalau", 11.30, ""), ("air", 11.62, ""), ("daripada", 11.80, "")]),
    (13.76, [("atas", 12.32, "box"), ("ni,", 12.55, ""), ("dia akan", 12.62, ""), ("keluar.", 13.01, "serif")]),
    (15.37, [("Begitu", 13.76, ""), ("juga", 14.22, ""), ("binatang", 14.69, "box")]),
    (16.80, [("berbisa", 15.37, "box"), ("ke,", 15.85, ""), ("bau", 16.16, "serif"), ("ke,", 16.39, "")]),
    (18.24, [("dia", 16.80, ""), ("takkan", 17.20, ""), ("masuk", 17.48, "box"), ("ke", 17.82, "")]),
    (19.60, [("dalam", 18.24, ""), ("ruangan", 18.32, ""), ("rumah", 18.68, "box"), ("kita.", 19.04, "")]),
    (20.56, [("Tengok", 19.60, ""), ("lubang", 19.96, "box"), ("ni,", 20.38, "")]),
    (21.69, [("aku", 20.56, ""), ("belum", 20.74, ""), ("buat", 21.04, ""), ("lagi,", 21.28, "")]),
    (22.90, [("aku", 21.69, ""), ("belum", 21.86, ""), ("pasang", 22.17, "box"), ("lagi,", 22.53, "")]),
    (24.55, [("nanti", 22.90, ""), ("aku", 23.31, ""), ("nak letak", 23.39, ""), ("kat sini,", 24.05, "box")]),
    (25.44, [("macam", 24.55, ""), ("tu", 24.94, ""), ("saja.", 25.17, "")]),
    (26.23, [("Senang.", 25.44, "serif")]),
    (27.32, [("Dia", 26.23, ""), ("pun", 26.50, ""), ("nampak", 26.76, "box")]),
    (28.38, [("lebih", 27.32, ""), ("kemas.", 27.80, "serif")]),
    (30.36, [("Berminat", 28.38, ""), ("dengan", 29.49, "")]),
    (31.88, [("penutup", 30.36, "box"), ("lubang", 30.93, ""), ("air", 31.43, ""), ("ni,", 31.79, "")]),
    (32.36, [("dapatkan", 31.88, ""), ("di", 32.32, "")]),
    (33.37, [("beg kuning.", 32.36, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **penutup lubang air**", x=350, y=860)
CARDS = [
    dict(kind="icon", start=3.20, end=7.00, kicker="01 · SPRING", title="Ada *spring*", icon="bolt"),
    dict(kind="check", start=7.00, end=13.76, kicker="02 · AIR", title="Air *tak masuk*",
         items=[("Air luar tak masuk", 10.45), ("Air atas keluar", 13.01)]),
    dict(kind="check", start=13.76, end=19.60, kicker="03 · HALANG", title="Tak masuk *rumah*",
         items=[("Binatang berbisa", 14.69), ("Bau", 16.16)]),
    dict(kind="icon", start=19.60, end=26.23, kicker="04 · PASANG", title="Senang *pasang*", icon="star"),
    dict(kind="icon", start=26.23, end=28.38, kicker="KEMAS", title="Nampak *kemas*", icon="shield"),
]
RAIL = dict(start=3.20, end=26.23, steps=[(3.20, "Spring"), (7.00, "Air"), (13.76, "Halang"), (19.60, "Pasang")])
CTA = dict(start=28.38, button_at=31.17, button="Tekan *beg kuning*",
           items=["Ada spring di bawah", "Air luar tak masuk", "Halang binatang & bau", "Senang pasang, kemas"])
