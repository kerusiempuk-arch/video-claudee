# Stand roller boleh laras untuk peti sejuk & mesin basuh (Drive 1YwHf2Cksnb9nGEyyBQrdxRyQGRcQdRAa)
# Produk serupa pernah diedit: styles/style-2/projects/stand_peti.py & styles/style-3/projects/stand_peti.py (video lain)
REMOVE = [
    (0.0, 0.26),     # senyap sebelum "Stand"
    (1.38, 1.66),    # "aa" selepas "roller" (melekat pada "nak")
    (5.06, 5.62),    # "okey"
    (9.56, 11.24),   # "okey, aa"
    (16.36, 16.97),  # "okey" (melekat selepas "beroda")
    (18.10, 19.47),  # "okey, aa"
    (21.23, 22.42),  # "okey, aa"
]
SRC_END = 38.50
TAIL = 1.2
AUDIO_END = 37.72    # "ni" selepas "beg kuning"
END = 31.67
CAPTION_Y = 655

CAPTIONS = [
    (1.12, [("Stand", 0.07, ""), ("roller,", 0.33, "box")]),
    (2.46, [("nak", 1.12, ""), ("letak", 1.42, ""), ("peti sejuk,", 1.72, "serif")]),
    (3.60, [("nak", 2.50, ""), ("letak", 2.66, ""), ("mesin basuh.", 2.95, "serif")]),
    (4.55, [("Sangat", 3.64, ""), ("sesuai.", 3.98, "box")]),
    (5.08, [("Size", 4.62, ""), ("dia,", 4.88, "")]),
    (6.28, [("kita boleh", 5.10, ""), ("nak", 5.65, ""), ("adjust,", 5.90, "box")]),
    (7.50, [("nak", 6.30, ""), ("laras,", 6.50, ""), ("nak", 6.90, ""), ("panjang,", 7.05, "serif")]),
    (8.50, [("nak", 7.53, ""), ("pendek.", 7.75, "serif")]),
    (9.43, [("Ini", 8.58, ""), ("jarak", 8.92, ""), ("dia,", 9.25, "")]),
    (10.90, [("kita boleh", 9.45, ""), ("juga", 9.89, ""), ("nak", 10.15, ""), ("adjust", 10.40, "box")]),
    (11.74, [("tapak", 10.96, "serif"), ("dia,", 11.35, "")]),
    (12.60, [("dia", 11.78, ""), ("berkaki,", 12.03, "box")]),
    (13.54, [("dia", 12.63, ""), ("beroda.", 12.98, "box")]),
    (14.65, [("Ini", 13.56, ""), ("pun", 14.00, ""), ("sama.", 14.20, "")]),
    (16.43, [("Sangat", 14.68, ""), ("kuat", 15.35, "box"), ("stand ni.", 15.87, "")]),
    (18.12, [("Nak", 16.53, ""), ("cuci", 16.86, ""), ("bahagian", 17.10, ""), ("bawah", 17.60, "box")]),
    (19.15, [("peti sejuk", 18.16, "serif"), ("ataupun", 18.78, "")]),
    (20.66, [("mesin basuh", 19.20, "serif"), ("yang", 20.02, ""), ("kotor.", 20.30, "")]),
    (22.50, [("Bila", 20.70, ""), ("pakai", 20.92, ""), ("benda", 21.50, ""), ("ni,", 21.87, "")]),
    (24.22, [("senang", 22.63, "box"), ("kita nak", 23.04, ""), ("gerakkan.", 23.40, "")]),
    (25.14, [("Nak", 24.26, ""), ("cuci", 24.55, ""), ("bawah,", 24.80, "serif")]),
    (26.32, [("nak", 25.18, ""), ("cuci", 25.32, ""), ("belakang.", 25.50, "serif")]),
    (27.12, [("Sangat", 26.38, ""), ("mudah.", 26.70, "box")]),
    (28.28, [("Berminat", 27.25, ""), ("dengan", 27.75, "")]),
    (29.82, [("stand", 28.32, ""), ("yang", 28.63, ""), ("beroda", 28.92, "box"), ("ni,", 29.45, "")]),
    (31.67, [("dapatkan", 29.86, ""), ("di", 30.08, ""), ("beg kuning", 30.22, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **stand roller**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.12, end=4.55, kicker="01 · SESUAI", title="Sangat *sesuai*",
         items=[("Peti sejuk", 1.75), ("Mesin basuh", 2.95)]),
    dict(kind="check", start=4.55, end=8.46, kicker="02 · LARAS", title="Boleh *adjust*",
         items=[("Nak laras", 6.50), ("Nak panjang", 7.05), ("Nak pendek", 7.75)]),
    dict(kind="check", start=8.46, end=14.65, kicker="03 · TAPAK", title="Berkaki & *beroda*",
         items=[("Adjust tapak", 10.96), ("Berkaki", 12.03), ("Beroda", 12.98)]),
    dict(kind="icon", start=14.65, end=16.43, kicker="04 · KUAT", title="Sangat *kuat*", icon="shield"),
    dict(kind="check", start=16.43, end=20.66, kicker="05 · CUCI", title="Bahagian *bawah*",
         items=[("Bawah peti sejuk", 18.16), ("Bawah mesin basuh", 19.20)]),
    dict(kind="check", start=20.66, end=27.10, kicker="06 · GERAK", title="Sangat *mudah*",
         items=[("Senang gerakkan", 23.40), ("Cuci bawah", 24.80), ("Cuci belakang", 25.50)]),
]
RAIL = dict(start=1.12, end=27.10, steps=[(1.12, "Sesuai"), (4.55, "Laras"), (8.46, "Beroda"),
                                          (14.65, "Kuat"), (16.43, "Cuci"), (20.66, "Gerak")])
CTA = dict(start=27.10, button_at=29.47, button="Tekan *beg kuning*",
           items=["Peti sejuk & mesin basuh", "Boleh laras", "Beroda, sangat kuat", "Senang gerak & cuci"])
# Cover: python3 -I tools/cover/make_cover.py work/stand_roller/raw.mp4 37.0 work/stand_roller/cover.png --style 2 \
#   --kicker "Peti sejuk · Mesin basuh" --title "Stand *roller*" --pills "Boleh laras,Beroda,Sangat kuat" --y 1340
