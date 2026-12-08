# Tai Chi Wellness Patch (Drive 1EaLq174A_ATSPQoEie8XxcZxziwXMyrJ)
REMOVE = [
    (2.22, 2.94),   # "okey"
    (4.80, 5.31),   # "okey"
    (15.03, 18.30), # "okey, haa, semudah, okey"
    (19.15, 23.18), # "aa, nak tahu apa punya, apa" – ambil ulangan terakhir "nak tahu"
    (26.30, 27.11), # "okey"
]
SRC_END = 29.45
TAIL = 1.2

END = 18.73
CAPTION_Y = 655

CAPTIONS = [
    (2.00, [("Tai Chi", 0.31, ""), ("Wellness", 0.62, "serif"), ("Patch,", 1.55, "")]),
    (3.56, [("untuk", 2.00, ""), ("tenaga", 2.61, "box"), ("lelaki.", 2.99, "")]),
    (5.36, [("Yang", 3.56, ""), ("lemah-lemah", 3.76, "serif"), ("pakai", 4.63, ""), ("ini.", 5.10, "")]),
    (6.49, [("Cara", 5.36, ""), ("dia,", 5.68, ""), ("sebelum", 6.02, "")]),
    (7.75, [("tidur,", 6.49, "box"), ("tampal", 6.91, ""), ("ni", 7.29, ""), ("kat", 7.45, "")]),
    (9.13, [("pinggang.", 7.75, "serif"), ("Bangun", 8.32, ""), ("tidur,", 8.70, "")]),
    (10.30, [("baru", 9.13, ""), ("buka.", 9.39, "box"), ("Setiap", 9.88, "")]),
    (11.43, [("patch", 10.30, ""), ("ni,", 10.66, ""), ("kita", 10.96, "")]),
    (12.80, [("boleh", 11.43, ""), ("guna", 11.79, ""), ("banyak kali,", 11.98, "serif")]),
    (13.72, [("pakai", 12.80, ""), ("ni.", 13.45, "")]),
    (14.78, [("Nak", 13.72, ""), ("tahu", 14.04, ""), ("dia", 14.38, ""), ("punya", 14.42, "")]),
    (15.50, [("potensi", 14.78, "box"), ("dia", 15.27, "")]),
    (16.40, [("macam", 15.50, ""), ("mana,", 15.84, "")]),
    (17.52, [("cuba", 16.40, ""), ("dapatkan", 17.06, "")]),
    (18.73, [("dia", 17.52, ""), ("beg kuning.", 17.87, "serif")]),
]
HOOK = dict(start=0.15, end=2.0, text="review **Tai Chi Wellness Patch**", x=350, y=860)
CARDS = [
    dict(kind="icon", start=2.00, end=5.36, kicker="01 · LELAKI", title="Tenaga *lelaki*", icon="bolt"),
    dict(kind="check", start=5.36, end=9.88, kicker="02 · CARA", title="Cara *pakai*",
         items=[("Tampal sebelum tidur", 6.91), ("Buka bila bangun", 9.39)]),
    dict(kind="icon", start=9.88, end=13.72, kicker="03 · JIMAT", title="Guna *banyak kali*", icon="tag"),
]
RAIL = dict(start=2.00, end=13.72, steps=[(2.00, "Tenaga"), (5.36, "Cara"), (9.88, "Jimat")])
CTA = dict(start=13.72, button_at=16.40,  # mula awal: video asal habis sejurus selepas "beg kuning"
           button="Tekan *beg kuning*",
           items=["Tenaga lelaki", "Tampal sebelum tidur", "Guna banyak kali"])
