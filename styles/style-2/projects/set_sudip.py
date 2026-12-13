# Set sudip 5 pieces (Drive 1k8AzE_iSiszY2-CE_OiFJHEgxkZZITRA)
REMOVE = [
    (0.00, 0.58),    # "aaaa" pembuka (tengok mula 0.62)
    (7.95, 8.38),    # "aa"
    (11.54, 12.68),  # "okay? aa"
    (14.15, 15.02),  # "untuk nak," pertama – diulang
    (21.56, 22.17),  # "okay?"
]
SRC_END = 26.31   # klip habis terus selepas "beg kuning"
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 20.26
CAPTION_Y = 655   # bawah dagu (~580); produk dipegang paras pinggang

CAPTIONS = [
    (1.15, [("Tengok", 0.01, ""), ("sudip.", 0.61, "serif")]),
    (3.87, [("Satu,", 1.15, ""), ("dua,", 1.82, ""), ("tiga,", 2.24, ""), ("empat,", 2.85, "")]),
    (5.70, [("lima,", 3.87, ""), ("lima", 4.18, ""), ("pieces", 4.54, "box"), ("semua.", 4.99, "")]),
    (6.96, [("Complete", 5.70, ""), ("satu", 6.23, ""), ("set,", 6.50, "serif")]),
    (8.00, [("kat", 6.96, ""), ("dapur", 7.02, ""), ("dah", 7.80, "")]),
    (8.56, [("lengkap", 8.00, "box"), ("dah", 8.30, "")]),
    (9.39, [("dengan", 8.56, ""), ("lima", 9.07, ""), ("jenis", 9.12, "box")]),
    (9.97, [("macam", 9.39, ""), ("ni.", 9.68, "")]),
    (11.08, [("Dia", 9.97, ""), ("tak", 10.13, ""), ("berkarat,", 10.38, "serif")]),
    (12.43, [("untuk", 11.08, ""), ("nak", 11.22, ""), ("gorengkan,", 11.42, "box")]),
    (14.27, [("untuk", 12.43, ""), ("nak", 12.63, ""), ("kacau", 12.99, ""), ("gula,", 13.57, "box")]),
    (15.65, [("untuk", 14.27, ""), ("nak", 14.58, ""), ("kacau", 14.77, ""), ("gulai,", 15.14, "box")]),
    (16.76, [("untuk", 15.65, ""), ("nasi,", 15.97, "box"), ("semua", 16.36, ""), ("ada.", 16.54, "")]),
    (18.08, [("Agak", 16.76, ""), ("sangat", 17.21, ""), ("murah.", 17.62, "serif")]),
    (19.24, [("Berminat,", 18.08, ""), ("dapatkan", 18.61, ""), ("di", 19.20, "")]),
    (20.26, [("beg kuning", 19.24, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **set sudip**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.15, end=6.96, kicker="DAPAT SET", title="5 pieces *satu set*",
         items=[("5 pieces semua", 4.54), ("Complete satu set", 6.50)]),
    dict(kind="check", start=6.96, end=11.08, kicker="01 · DAPUR", title="Dah *lengkap*",
         items=[("5 jenis", 9.12), ("Tak berkarat", 10.38)]),
    dict(kind="check", start=11.08, end=16.76, kicker="02 · SESUAI", title="Pelbagai *guna*",
         items=[("Gorengkan", 11.42), ("Kacau gula & gulai", 15.14), ("Nasi", 15.97)]),
]
RAIL = dict(start=6.96, end=16.76, steps=[(6.96, "Lengkap"), (11.08, "Serba guna")])
CTA = dict(start=16.76, button_at=18.06, button="Tekan *beg kuning*",   # klip habis terus selepas "beg kuning" → CTA mula pada "agak sangat murah"
           items=["5 pieces satu set", "Tak berkarat", "Goreng, kacau gulai, nasi", "Agak sangat murah"])
