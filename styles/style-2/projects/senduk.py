# Set 5 senduk satu harga (Drive 199R23voMBJ7o1Lbm9UKDw3fhNu-cEIL8)
REMOVE = [
    (3.05, 3.55),   # "okay" selepas "satu harga"
    (7.70, 8.57),   # "okay, aa" selepas "semua ada"
    (13.16, 14.30), # "okay, aa" selepas "selesa"
]
SRC_END = 21.8
TAIL = 1.2
AUDIO_END = 20.64   # bunyi senduk berlaga selepas "beg kuning"

END = 16.11
CAPTION_Y = 655

CAPTIONS = [
    (0.95, [("Lima", 0.29, "box"), ("senduk", 0.55, "")]),
    (2.43, [("dengan", 0.95, ""), ("satu", 1.26, ""), ("harga.", 1.68, "serif")]),
    (3.33, [("Untuk", 2.43, ""), ("nak", 2.79, ""), ("senduk", 3.02, "box")]),
    (4.57, [("nasi,", 3.33, ""), ("untuk", 3.65, ""), ("goreng,", 3.90, "box")]),
    (5.63, [("untuk", 4.57, ""), ("gulai,", 4.78, "serif")]),
    (6.28, [("semua", 5.63, ""), ("ada.", 5.88, "box")]),
    (7.38, [("Dia", 6.28, ""), ("tak", 6.36, ""), ("berkarat.", 6.50, "serif")]),
    (8.83, [("Pemegang", 7.38, "box"), ("pun", 7.95, ""), ("selesa.", 8.17, "serif")]),
    (9.99, [("Dengan", 8.83, ""), ("satu", 9.30, ""), ("set", 9.62, "box")]),
    (11.01, [("macam", 9.99, ""), ("ni,", 10.50, "")]),
    (12.09, [("sudah", 11.01, ""), ("lengkap", 11.20, "box"), ("kat", 11.49, ""), ("dapur.", 11.65, "")]),
    (13.40, [("Semua", 12.09, ""), ("boleh", 12.40, ""), ("buat.", 12.70, "serif")]),
    (14.40, [("Berminat,", 13.40, ""), ("dapatkan", 13.90, "")]),
    (16.11, [("di", 14.40, ""), ("beg kuning", 14.61, "serif")]),
]
HOOK = dict(start=0.15, end=2.4, text="review **set senduk**", x=350, y=860)
CARDS = [
    dict(kind="icon", start=0.55, end=2.43, kicker="DAPAT 5 SENDUK", title="Satu *harga*", icon="tag"),
    dict(kind="check", start=2.43, end=6.28, kicker="01 · SESUAI", title="Semua *ada*",
         items=[("Senduk nasi", 3.33), ("Untuk goreng", 3.90), ("Untuk gulai", 4.78)]),
    dict(kind="icon", start=6.28, end=7.38, kicker="02 · TAHAN", title="Tak *berkarat*", icon="shield"),
    dict(kind="icon", start=7.38, end=8.83, kicker="03 · PEMEGANG", title="Pemegang *selesa*", icon="heart"),
    dict(kind="icon", start=8.83, end=13.40, kicker="LENGKAP", title="Lengkap *kat dapur*", icon="star"),
]
RAIL = dict(start=2.43, end=8.83, steps=[(2.43, "Guna"), (6.28, "Karat"), (7.38, "Pemegang")])
CTA = dict(start=13.40, button_at=13.90, button="Tekan *beg kuning*",
           items=["5 senduk, satu harga", "Tak berkarat", "Pemegang selesa", "Lengkap kat dapur"])
