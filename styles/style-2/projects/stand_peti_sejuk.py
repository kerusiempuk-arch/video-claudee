# Stand beroda untuk peti sejuk (Drive 10bW2HF-DpsEZnVRv6FPUy4xkO68NZOx7)
REMOVE = [
    (1.45, 1.79),    # "okey"
    (4.62, 5.58),    # "haa ni"
    (6.27, 7.50),    # "nak panjang" (owner: buang saat 5)
    (11.90, 13.85),  # "bawah, apa ni" + "belak-belakang dia ada" (owner: buang saat 10)
    (18.84, 18.95),  # gagap "belak"
]
SRC_END = 24.75
TAIL = 1.2
END = 19.28
CAPTION_Y = 655

CAPTIONS = [
    (1.53, [("Stand", 0.03, "box"), ("untuk", 0.49, ""), ("peti sejuk,", 0.80, "serif")]),
    (2.78, [("dia", 1.53, ""), ("boleh", 1.68, ""), ("tampung", 1.95, ""), ("beban", 2.26, "")]),
    (4.24, [("sampai", 2.78, ""), ("500kg.", 3.17, "box")]),
    (5.21, [("Boleh", 4.24, ""), ("laras,", 4.63, "serif")]),
    (6.65, [("nak", 5.21, ""), ("besar,", 5.41, "box"), ("nak", 5.95, ""), ("kecil,", 6.19, "")]),
    (7.45, [("ikut", 6.65, ""), ("saiz.", 7.02, "serif")]),
    (9.17, [("Bagaimana", 7.50, ""), ("kita", 7.95, ""), ("nak", 8.40, ""), ("letak?", 8.80, "")]),
    (9.94, [("Roda", 9.17, "box"), ("dia", 9.47, ""), ("boleh", 9.72, "")]),
    (12.19, [("pusing", 9.94, ""), ("360°.", 10.25, "serif")]),
    (12.68, [("Senang.", 12.19, "")]),
    (13.52, [("Bila", 12.68, ""), ("ada", 13.05, ""), ("benda", 13.06, ""), ("ni,", 13.32, "")]),
    (14.50, [("nak", 13.52, ""), ("cuci", 13.68, "box"), ("bawah,", 13.93, "")]),
    (15.32, [("belakang-belakang.", 14.50, "serif")]),
    (16.51, [("Senang", 15.32, ""), ("kita", 15.88, ""), ("gerak", 16.16, "box")]),
    (17.20, [("sahaja.", 16.51, "")]),
    (18.06, [("Berminat,", 17.20, ""), ("klik", 17.79, "")]),
    (19.28, [("beg kuning", 18.06, "serif"), ("ni.", 18.80, "")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **stand peti sejuk**", x=350, y=860)
CARDS = [
    dict(kind="icon", start=1.53, end=4.24, kicker="01 · KUAT", title="Tampung *500kg*", icon="bolt"),
    dict(kind="check", start=4.24, end=7.45, kicker="02 · LARAS", title="Ikut *saiz*",
         items=[("Besar", 5.41), ("Kecil", 6.19)]),
    dict(kind="icon", start=7.45, end=12.68, kicker="03 · RODA", title="Pusing *360°*", icon="star"),
    dict(kind="check", start=12.68, end=15.32, kicker="04 · MUDAH", title="Senang *cuci*",
         items=[("Cuci bawah", 13.93), ("Belakang-belakang", 14.50)]),
]
RAIL = dict(start=1.53, end=15.32, steps=[(1.53, "500kg"), (4.24, "Laras"), (7.45, "Roda"), (12.68, "Cuci")])
CTA = dict(start=15.32, button_at=17.08,  # klip habis terus selepas "beg kuning" – CTA mula awal
           button="Tekan *beg kuning*",
           items=["Tampung sampai 500kg", "Boleh laras ikut saiz", "Roda pusing 360°", "Senang gerak & cuci"])
