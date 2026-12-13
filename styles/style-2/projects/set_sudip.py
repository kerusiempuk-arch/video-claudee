# Set sudip 5 pieces (Drive 1k8AzE_iSiszY2-CE_OiFJHEgxkZZITRA)
# Cover: python3 -I tools/cover/make_cover.py <raw> 25.5 cover.png --style 2 --kicker "5 pieces · satu set" --title "Set *sudip*" --pills "Tak berkarat,Pelbagai guna" --y 560
REMOVE = [
    (0.00, 0.58),    # "aaaa" pembuka (tengok mula 0.62)
    (7.95, 8.38),    # "aa"
    (11.54, 12.68),  # "okay? aa"
    (14.15, 15.02),  # "untuk nak," pertama – diulang
    (16.12, 18.48),  # "untuk nak kacau gulai" pertama – diulang (owner)
    (21.56, 22.17),  # "okay?"
]
SRC_END = 26.31   # klip habis terus selepas "beg kuning"
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 18.24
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
    (12.06, [("untuk", 11.08, ""), ("nak", 11.22, ""), ("gorengkan,", 11.42, "box")]),
    (13.63, [("untuk", 12.06, ""), ("nak", 12.36, ""), ("kacau", 12.56, ""), ("gulai,", 13.12, "box")]),
    (14.74, [("untuk", 13.63, ""), ("nasi,", 13.95, "box"), ("semua", 14.34, ""), ("ada.", 14.52, "")]),
    (16.06, [("Agak", 14.74, ""), ("sangat", 15.19, ""), ("murah.", 15.60, "serif")]),
    (17.22, [("Berminat,", 16.06, ""), ("dapatkan", 16.59, ""), ("di", 17.18, "")]),
    (18.24, [("beg kuning", 17.22, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **set sudip**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.15, end=6.96, kicker="DAPAT SET", title="5 pieces *satu set*",
         items=[("5 pieces semua", 4.54), ("Complete satu set", 6.50)]),
    dict(kind="check", start=6.96, end=11.08, kicker="01 · DAPUR", title="Dah *lengkap*",
         items=[("5 jenis", 9.12), ("Tak berkarat", 10.38)]),
    dict(kind="check", start=11.08, end=14.74, kicker="02 · SESUAI", title="Pelbagai *guna*",
         items=[("Gorengkan", 11.42), ("Kacau gulai", 13.12), ("Nasi", 13.95)]),
]
RAIL = dict(start=6.96, end=14.74, steps=[(6.96, "Lengkap"), (11.08, "Serba guna")])
CTA = dict(start=14.74, button_at=16.04, button="Tekan *beg kuning*",   # klip habis terus selepas "beg kuning" → CTA mula pada "agak sangat murah"
           items=["5 pieces satu set", "Tak berkarat", "Goreng, kacau gulai, nasi", "Agak sangat murah"])
