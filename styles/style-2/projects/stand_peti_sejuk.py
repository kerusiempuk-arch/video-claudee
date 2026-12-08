# Stand beroda untuk peti sejuk (Drive 10bW2HF-DpsEZnVRv6FPUy4xkO68NZOx7)
REMOVE = [
    (1.45, 1.79),    # "okey"
    (4.62, 5.58),    # "haa ni"
    (11.90, 13.08),  # "bawah, apa ni"
    (18.84, 18.95),  # gagap "belak"
]
SRC_END = 24.75
TAIL = 1.2
END = 21.28
CAPTION_Y = 655

CAPTIONS = [
    (1.53, [("Stand", 0.03, "box"), ("untuk", 0.49, ""), ("peti sejuk,", 0.80, "serif")]),
    (2.78, [("dia", 1.53, ""), ("boleh", 1.68, ""), ("tampung", 1.95, ""), ("beban", 2.26, "")]),
    (4.24, [("sampai", 2.78, ""), ("500kg.", 3.17, "box")]),
    (5.50, [("Boleh", 4.24, ""), ("laras,", 4.62, "serif"), ("senang", 5.08, "")]),
    (7.02, [("panjang,", 5.50, "box"), ("senang", 6.17, ""), ("besar,", 6.45, "")]),
    (8.60, [("senang", 7.02, ""), ("kecil,", 7.26, ""), ("ikut", 7.75, ""), ("saiz.", 8.14, "serif")]),
    (9.96, [("Bagaimana", 8.60, ""), ("kita", 9.09, ""), ("nak", 9.31, ""), ("letak?", 9.48, "")]),
    (12.00, [("Belakang", 9.96, ""), ("dia", 11.02, ""), ("ada", 11.25, ""), ("roda,", 11.49, "box")]),
    (14.21, [("dia", 12.00, ""), ("boleh", 12.26, ""), ("pusing", 12.69, ""), ("360°.", 13.12, "serif")]),
    (14.72, [("Senang.", 14.21, "")]),
    (15.52, [("Bila", 14.72, ""), ("ada", 15.07, ""), ("benda", 15.10, ""), ("ni,", 15.32, "")]),
    (16.52, [("nak", 15.52, ""), ("cuci", 15.69, "box"), ("bawah,", 15.87, "")]),
    (17.32, [("belakang-belakang.", 16.52, "serif")]),
    (18.62, [("Senang", 17.32, ""), ("kita", 17.93, ""), ("gerak", 18.24, "box")]),
    (19.20, [("sahaja.", 18.62, "")]),
    (20.26, [("Berminat,", 19.20, ""), ("klik", 19.94, "")]),
    (21.28, [("beg kuning", 20.26, "serif"), ("ni.", 20.90, "")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **stand peti sejuk**", x=350, y=860)
CARDS = [
    dict(kind="icon", start=1.53, end=4.24, kicker="01 · KUAT", title="Tampung *500kg*", icon="bolt"),
    dict(kind="check", start=4.24, end=8.60, kicker="02 · LARAS", title="Ikut *saiz*",
         items=[("Panjang", 5.50), ("Besar", 6.45), ("Kecil", 7.26)]),
    dict(kind="icon", start=8.60, end=14.72, kicker="03 · RODA", title="Pusing *360°*", icon="star"),
    dict(kind="check", start=14.72, end=17.32, kicker="04 · MUDAH", title="Senang *cuci*",
         items=[("Cuci bawah", 15.87), ("Belakang-belakang", 16.52)]),
]
RAIL = dict(start=1.53, end=17.32, steps=[(1.53, "500kg"), (4.24, "Laras"), (8.60, "Roda"), (14.72, "Cuci")])
CTA = dict(start=17.32, button_at=19.08,  # klip habis terus selepas "beg kuning" – CTA mula awal
           button="Tekan *beg kuning*",
           items=["Tampung sampai 500kg", "Boleh laras ikut saiz", "Roda pusing 360°", "Senang gerak & cuci"])
