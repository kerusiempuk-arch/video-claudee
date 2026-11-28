# Set senduk 5 pieces pemegang kayu (Drive 1mrNK69OvxbjLKEzEoQfOZf0pJUncXQ-_)
REMOVE = [
    (5.80, 6.84),    # "Sudu, s-" – diulang ("Ini sudu. Sudu untuk nasi")
    (15.60, 16.48),  # "Okay, aa"
    (19.30, 19.95),  # "okay"
    (23.05, 24.50),  # "okay, dengan," – ulangan pertama
]
SRC_END = 30.55
TAIL = 0.7
# --- overlay, masa ikut video SELEPAS dipotong
END = 23.49
CAPTION_Y = 655

CAPTIONS = [
    (1.32, [("5", 0.08, "box"), ("pieces", 0.26, ""), ("dengan", 0.78, "")]),
    (2.15, [("satu", 1.32, ""), ("harga,", 1.68, "serif")]),
    (3.36, [("setiap", 2.15, ""), ("pieces", 2.61, ""), ("ini", 3.25, "")]),
    (4.28, [("jenis", 3.36, ""), ("berlainan.", 3.61, "serif")]),
    (5.58, [("Ini", 4.28, ""), ("sudu", 4.58, "box"), ("untuk", 5.08, "")]),
    (6.70, [("nasi,", 5.58, "serif"), ("untuk", 6.20, "")]),
    (7.53, [("goreng ikan,", 6.70, "box")]),
    (8.80, [("untuk", 7.53, ""), ("nak", 7.84, ""), ("kacau", 8.03, ""), ("sayur.", 8.38, "serif")]),
    (10.49, [("Ini", 8.80, ""), ("untuk", 9.21, ""), ("gulai,", 9.78, "box")]),
    (12.05, [("ini", 10.49, ""), ("untuk", 10.81, ""), ("kuah.", 11.34, "serif")]),
    (13.19, [("Tak", 12.05, ""), ("panjang,", 12.24, "")]),
    (13.66, [("tak", 12.96, ""), ("pendek,", 13.19, "")]),
    (14.72, [("sederhana", 13.66, "box"), ("saja.", 14.33, "")]),
    (15.87, [("Dia", 14.72, ""), ("tak", 14.94, ""), ("berkarat,", 15.16, "serif")]),
    (16.87, [("pemegang", 15.87, "box"), ("dia", 16.44, ""), ("pun", 16.66, "")]),
    (18.36, [("sangat", 16.87, ""), ("selesa.", 17.31, "serif")]),
    (19.79, [("Dengan", 18.36, ""), ("beli", 18.44, ""), ("set", 18.84, "box")]),
    (20.56, [("macam", 19.34, ""), ("ni,", 19.79, "")]),
    (21.61, [("lebih", 20.20, ""), ("menjimatkan.", 20.56, "serif")]),
    (22.54, [("Berminat,", 21.61, ""), ("dapatkan", 21.94, ""), ("di", 22.42, "")]),
    (23.49, [("beg kuning", 22.54, "serif"), ("ni.", 22.84, "")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **set senduk**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.26, end=4.28, kicker="DAPAT 5 PIECES", title="Satu *harga*",
         items=[("5 pieces", 0.26), ("Satu harga", 1.68), ("Jenis berlainan", 3.61)]),
    dict(kind="check", start=4.28, end=8.80, kicker="01 · NASI & LAUK", title="Untuk *masak*",
         items=[("Sudu nasi", 4.58), ("Goreng ikan", 6.70), ("Kacau sayur", 8.03)]),
    dict(kind="check", start=8.80, end=12.05, kicker="02 · KUAH", title="Gulai & *kuah*",
         items=[("Gulai", 9.78), ("Kuah", 11.34)]),
    dict(kind="icon", start=12.05, end=14.72, kicker="03 · SAIZ", title="Saiz *sederhana*", icon="star"),
    dict(kind="check", start=14.72, end=18.36, kicker="04 · KUALITI", title="Tak *berkarat*",
         items=[("Tak berkarat", 15.16), ("Pemegang selesa", 17.31)]),
    dict(kind="icon", start=18.36, end=20.56, kicker="JIMAT", title="Lebih *jimat*", icon="tag"),
]
RAIL = dict(start=4.28, end=18.36, steps=[(4.28, "Masak"), (8.80, "Kuah"), (12.05, "Saiz"), (14.72, "Kualiti")])
CTA = dict(start=20.56, button_at=21.94, button="Tekan *beg kuning*",
           items=["5 pieces, satu harga", "Tak berkarat", "Pemegang selesa", "Lebih jimat"])
