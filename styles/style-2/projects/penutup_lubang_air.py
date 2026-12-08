# Penutup lubang air / floor drain (Drive 1wZ6TtH-HZJpF03FTukrKQYqisDzWtgrz)
REMOVE = [
    (3.30, 3.55),    # "aa" (hembus nafas)
    (6.40, 8.36),    # "dia lubang dia pangui" (tak jelas) + "aa"
    (9.92, 10.17),   # "aa"
    (16.55, 17.22),  # "okay"
    (24.40, 26.61),  # "kecaga dia" (tak jelas), "aa ni, aa"
    (27.42, 28.65),  # "aku belum buat lagi" (owner: buang)
    (32.13, 32.63),  # "aa"
]
SRC_END = 42.0
TAIL = 1.2
AUDIO_END = 41.45
# --- overlay, masa ikut video SELEPAS dipotong
END = 32.14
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
    (12.62, [("air", 11.62, ""), ("daripada", 11.80, ""), ("atas,", 12.32, "box")]),
    (13.76, [("dia akan", 12.62, ""), ("keluar.", 13.01, "serif")]),
    (15.37, [("Begitu", 13.76, ""), ("juga", 14.22, ""), ("binatang", 14.69, "box")]),
    (16.80, [("berbisa", 15.37, "box"), ("ke,", 15.85, ""), ("bau", 16.16, "serif"), ("ke,", 16.39, "")]),
    (18.24, [("dia", 16.80, ""), ("takkan", 17.20, ""), ("masuk", 17.48, "box"), ("ke", 17.82, "")]),
    (19.60, [("dalam", 18.24, ""), ("ruangan", 18.32, ""), ("rumah", 18.68, "box"), ("kita.", 19.04, "")]),
    (20.46, [("Tengok", 19.60, ""), ("lubang", 19.96, "box"), ("ni,", 20.38, "")]),
    (21.67, [("aku", 20.46, ""), ("belum", 20.63, ""), ("pasang", 20.94, "box"), ("lagi,", 21.30, "")]),
    (23.32, [("nanti", 21.67, ""), ("aku", 22.08, ""), ("nak letak", 22.16, ""), ("kat sini,", 22.82, "box")]),
    (24.21, [("macam", 23.32, ""), ("tu", 23.71, ""), ("saja.", 23.94, "")]),
    (25.00, [("Senang.", 24.21, "serif")]),
    (26.09, [("Dia", 25.00, ""), ("pun", 25.27, ""), ("nampak", 25.53, "box")]),
    (27.15, [("lebih", 26.09, ""), ("kemas.", 26.57, "serif")]),
    (29.13, [("Berminat", 27.15, ""), ("dengan", 28.26, "")]),
    (30.65, [("penutup", 29.13, "box"), ("lubang", 29.70, ""), ("air", 30.20, ""), ("ni,", 30.56, "")]),
    (31.13, [("dapatkan", 30.65, ""), ("di", 31.09, "")]),
    (32.14, [("beg kuning.", 31.13, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **penutup lubang air**", x=350, y=860)
CARDS = [
    dict(kind="icon", start=3.20, end=7.00, kicker="01 · SPRING", title="Ada *spring*", icon="bolt"),
    dict(kind="check", start=7.00, end=13.76, kicker="02 · AIR", title="Air *tak masuk*",
         items=[("Air luar tak masuk", 10.45), ("Air atas keluar", 13.01)]),
    dict(kind="check", start=13.76, end=19.60, kicker="03 · HALANG", title="Tak masuk *rumah*",
         items=[("Binatang berbisa", 14.69), ("Bau", 16.16)]),
    dict(kind="icon", start=19.60, end=25.00, kicker="04 · PASANG", title="Senang *pasang*", icon="star"),
    dict(kind="icon", start=25.00, end=27.15, kicker="KEMAS", title="Nampak *kemas*", icon="shield"),
]
RAIL = dict(start=3.20, end=25.00, steps=[(3.20, "Spring"), (7.00, "Air"), (13.76, "Halang"), (19.60, "Pasang")])
CTA = dict(start=27.15, button_at=29.94, button="Tekan *beg kuning*",
           items=["Ada spring di bawah", "Air luar tak masuk", "Halang binatang & bau", "Senang pasang, kemas"])
