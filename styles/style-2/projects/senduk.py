# Senduk 5 pieces (Drive 1KVwE65t4YaBBztfE9rFuY_7sNFlPg7N6)
REMOVE = [
    (0.00, 0.60),   # klik di awal
    (1.30, 2.45),   # "nak" gagap selepas "Senduk"
    (5.80, 11.20),  # "untuk apa ni? aa, untuk" (teragak-agak)
    (12.15, 16.38), # "untuk goreng-goreng" pertama (ulangan – simpan yang akhir)
    (17.85, 19.62), # bunyi kecil selepas "goreng"
    (20.40, 24.33), # "okay" + bunyi selepas "nasi"
    (26.72, 27.42), # "okay"
    (29.66, 30.42), # "okay"
]
SRC_END = 33.15
TAIL = 1.2
AUDIO_END = 32.20

END = 14.07
CAPTION_Y = 655

CAPTIONS = [
    (0.74, [("Senduk,", 0.03, "box")]),                                            # "Sudik" – SAHKAN "senduk"
    (2.40, [("untuk", 0.74, ""), ("nak", 1.13, ""), ("gulai,", 1.49, "serif")]),
    (3.71, [("untuk", 2.40, ""), ("nak", 2.88, ""), ("sayur,", 3.09, "box")]),
    (4.64, [("untuk", 3.71, ""), ("lauk,", 4.04, "serif")]),
    (6.05, [("untuk", 4.64, ""), ("goreng-goreng,", 5.03, "box")]),
    (6.79, [("untuk", 6.05, ""), ("nasi.", 6.20, "serif")]),
    (8.14, [("Pemegang", 6.79, "box"), ("dia", 7.70, ""), ("pun", 8.08, "")]),
    (9.16, [("sangat", 8.14, ""), ("selesa.", 8.62, "serif")]),
    (10.17, [("Lima", 9.16, ""), ("pieces", 9.56, "box"), ("ni", 9.95, "")]),
    (11.40, [("dengan", 10.17, ""), ("satu", 10.64, ""), ("harga.", 10.95, "serif")]),
    (12.27, [("Berminat,", 11.40, ""), ("dapatkan", 11.97, "")]),
    (14.07, [("di", 12.27, ""), ("beg kuning.", 12.60, "serif")]),
]

HOOK = dict(start=0.15, end=2.3, text="review **senduk**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.74, end=6.79, kicker="01 · KEGUNAAN", title="Pelbagai *guna*",
         items=[("Gulai", 1.49), ("Sayur", 3.09), ("Lauk", 4.04), ("Goreng", 5.03), ("Nasi", 6.20)]),
    dict(kind="icon", start=6.79, end=9.16, kicker="02 · PEMEGANG", title="Sangat *selesa*", icon="heart"),
    dict(kind="icon", start=9.16, end=11.40, kicker="03 · SET", title="5 pieces *satu harga*", icon="tag"),
]
RAIL = dict(start=0.74, end=11.40, steps=[(0.74, "Guna"), (6.79, "Pemegang"), (9.16, "Harga")])
CTA = dict(start=11.40, button_at=11.9, button="Tekan *beg kuning*",
           items=["Set senduk 5 pieces", "Gulai, sayur, lauk & nasi", "Pemegang selesa", "Satu harga"])
