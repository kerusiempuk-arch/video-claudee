# Penutup lubang air / floor drain (Drive 1wZ6TtH-HZJpF03FTukrKQYqisDzWtgrz)
REMOVE = [
    (3.30, 3.55),    # "aa" (hembus nafas)
    (6.40, 8.36),    # "dia lubang dia pangui" (tak jelas) + "aa"
    (9.92, 10.17),   # "aa"
    (16.93, 17.22),  # jeda selepas "atas ni" (owner: "atas" tak habis)
    (24.40, 26.61),  # "kecaga dia" (tak jelas), "aa ni, aa"
    (27.42, 28.65),  # "aku belum buat lagi" (owner: buang)
    (32.13, 32.63),  # "aa"
]
SRC_END = 42.0
TAIL = 1.2
AUDIO_END = 41.45
# --- overlay, masa ikut video SELEPAS dipotong
END = 32.52
CAPTION_Y = 655
CAPTIONS = [
    (1.80, [("Penutup", 0.02, ""), ("lubang", 0.78, "box"), ("air.", 1.30, "serif")]),
    (3.10, [("Tengok.", 2.20, "")]),
    (4.55, [("Ni", 3.20, ""), ("filter", 3.44, "box"), ("dia,", 3.90, "")]),
    (5.57, [("belah", 4.60, ""), ("bawah", 4.96, "box"), ("ni,", 5.32, "")]),
    (6.19, [("dia", 5.60, ""), ("ada", 5.76, ""), ("spring", 6.01, "serif")]),
    (7.00, [("macam", 6.19, ""), ("tu.", 6.36, "")]),
    (8.40, [("Air", 7.00, ""), ("daripada", 7.41, ""), ("luar,", 7.98, "box")]),
    (9.86, [("melimpah", 8.40, "box"), ("ke atas", 8.96, ""), ("semua,", 9.24, "")]),
    (11.08, [("dia", 9.86, ""), ("takkan", 9.94, ""), ("masuk.", 10.45, "serif")]),
    (11.62, [("Dia", 11.08, ""), ("kalau", 11.30, "")]),
    (13.00, [("air", 11.62, ""), ("daripada", 11.80, ""), ("atas", 12.32, "box"), ("ni,", 12.78, "")]),
    (14.14, [("dia akan", 13.00, ""), ("keluar.", 13.39, "serif")]),
    (15.75, [("Begitu", 14.14, ""), ("juga", 14.60, ""), ("binatang", 15.07, "box")]),
    (17.18, [("berbisa", 15.75, "box"), ("ke,", 16.23, ""), ("bau", 16.54, "serif"), ("ke,", 16.77, "")]),
    (18.62, [("dia", 17.18, ""), ("takkan", 17.58, ""), ("masuk", 17.86, "box"), ("ke", 18.20, "")]),
    (19.98, [("dalam", 18.62, ""), ("ruangan", 18.70, ""), ("rumah", 19.06, "box"), ("kita.", 19.42, "")]),
    (20.84, [("Tengok", 19.98, ""), ("lubang", 20.34, "box"), ("ni,", 20.76, "")]),
    (22.05, [("aku", 20.84, ""), ("belum", 21.01, ""), ("pasang", 21.32, "box"), ("lagi,", 21.68, "")]),
    (23.70, [("nanti", 22.05, ""), ("aku", 22.46, ""), ("nak letak", 22.54, ""), ("kat sini,", 23.20, "box")]),
    (24.59, [("macam", 23.70, ""), ("tu", 24.09, ""), ("saja.", 24.32, "")]),
    (25.38, [("Senang.", 24.59, "serif")]),
    (26.47, [("Dia", 25.38, ""), ("pun", 25.65, ""), ("nampak", 25.91, "box")]),
    (27.53, [("lebih", 26.47, ""), ("kemas.", 26.95, "serif")]),
    (29.51, [("Berminat", 27.53, ""), ("dengan", 28.64, "")]),
    (31.03, [("penutup", 29.51, "box"), ("lubang", 30.08, ""), ("air", 30.58, ""), ("ni,", 30.94, "")]),
    (31.51, [("dapatkan", 31.03, ""), ("di", 31.47, "")]),
    (32.14, [("beg kuning.", 31.51, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **penutup lubang air**", x=350, y=860)
CARDS = [
    dict(kind="icon", start=3.20, end=7.00, kicker="01 · SPRING", title="Ada *spring*", icon="bolt"),
    dict(kind="check", start=7.00, end=14.14, kicker="02 · AIR", title="Air *tak masuk*",
         items=[("Air luar tak masuk", 10.45), ("Air atas keluar", 13.39)]),
    dict(kind="check", start=14.14, end=19.98, kicker="03 · HALANG", title="Tak masuk *rumah*",
         items=[("Binatang berbisa", 15.07), ("Bau", 16.54)]),
    dict(kind="icon", start=19.98, end=25.38, kicker="04 · PASANG", title="Senang *pasang*", icon="star"),
    dict(kind="icon", start=25.38, end=27.53, kicker="KEMAS", title="Nampak *kemas*", icon="shield"),
]
RAIL = dict(start=3.20, end=25.38, steps=[(3.20, "Spring"), (7.00, "Air"), (14.14, "Halang"), (19.98, "Pasang")])
CTA = dict(start=27.53, button_at=30.32, button="Tekan *beg kuning*",
           items=["Ada spring di bawah", "Air luar tak masuk", "Halang binatang & bau", "Senang pasang, kemas"])
