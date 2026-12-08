# Stand beroda untuk peti sejuk (Drive 10bW2HF-DpsEZnVRv6FPUy4xkO68NZOx7)
REMOVE = [
    (1.45, 1.79),    # "okey"
    (4.62, 5.58),    # "haa ni"
    (6.27, 7.50),    # "nak panjang" (owner: buang saat 5)
    (11.90, 13.94),  # "bawah, apa ni" + "belak-belakang dia ada" (owner: buang saat 10)
    (18.84, 18.95),  # gagap "belak"
]
SRC_END = 24.75
TAIL = 1.2
END = 19.19
CAPTION_Y = 655

CAPTIONS = [
    (1.53, [("Stand", 0.03, "box"), ("untuk", 0.49, ""), ("peti sejuk,", 0.80, "serif")]),
    (2.78, [("dia", 1.53, ""), ("boleh", 1.68, ""), ("tampung", 1.95, ""), ("beban", 2.26, "")]),
    (4.24, [("sampai", 2.78, ""), ("500kg.", 3.17, "box")]),
    (5.21, [("Boleh", 4.24, ""), ("laras,", 4.63, "serif")]),
    (6.65, [("nak", 5.21, ""), ("besar,", 5.41, "box"), ("nak", 5.95, ""), ("kecil,", 6.19, "")]),
    (7.45, [("ikut", 6.65, ""), ("saiz.", 7.02, "serif")]),
    (9.08, [("Bagaimana", 7.50, ""), ("kita", 7.95, ""), ("nak", 8.40, ""), ("letak?", 8.80, "")]),
    (9.85, [("Roda", 9.08, "box"), ("dia", 9.38, ""), ("boleh", 9.63, "")]),
    (12.10, [("pusing", 9.85, ""), ("360°.", 10.16, "serif")]),
    (12.59, [("Senang.", 12.10, "")]),
    (13.43, [("Bila", 12.59, ""), ("ada", 12.96, ""), ("benda", 12.97, ""), ("ni,", 13.23, "")]),
    (14.41, [("nak", 13.43, ""), ("cuci", 13.59, "box"), ("bawah,", 13.84, "")]),
    (15.23, [("belakang-belakang.", 14.41, "serif")]),
    (16.42, [("Senang", 15.23, ""), ("kita", 15.79, ""), ("gerak", 16.07, "box")]),
    (17.11, [("sahaja.", 16.42, "")]),
    (17.97, [("Berminat,", 17.11, ""), ("klik", 17.70, "")]),
    (19.19, [("beg kuning", 17.97, "serif"), ("ni.", 18.71, "")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **stand peti sejuk**", x=350, y=860)
CARDS = [
    dict(kind="icon", start=1.53, end=4.24, kicker="01 · KUAT", title="Tampung *500kg*", icon="bolt"),
    dict(kind="check", start=4.24, end=7.45, kicker="02 · LARAS", title="Ikut *saiz*",
         items=[("Besar", 5.41), ("Kecil", 6.19)]),
    dict(kind="icon", start=7.45, end=12.59, kicker="03 · RODA", title="Pusing *360°*", icon="star"),
    dict(kind="check", start=12.59, end=15.23, kicker="04 · MUDAH", title="Senang *cuci*",
         items=[("Cuci bawah", 13.84), ("Belakang-belakang", 14.41)]),
]
RAIL = dict(start=1.53, end=15.23, steps=[(1.53, "500kg"), (4.24, "Laras"), (7.45, "Roda"), (12.59, "Cuci")])
CTA = dict(start=15.23, button_at=16.99,  # klip habis terus selepas "beg kuning" – CTA mula awal
           button="Tekan *beg kuning*",
           items=["Tampung sampai 500kg", "Boleh laras ikut saiz", "Roda pusing 360°", "Senang gerak & cuci"])
