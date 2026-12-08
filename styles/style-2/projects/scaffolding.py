# Scaffolding lipat boleh laras (Drive 1m5EotBm36i_TYUqMFFzxVG0KJEXFTa6Q)
REMOVE = [
    (3.14, 3.68),    # "okay"
    (7.03, 7.75),    # "okay, aa"
    (12.66, 12.95),  # "aa" sebelum "ini lubang" (klip dari 12.97 masih "ini")
    (17.30, 18.20),  # "aa ni" sebelum "dia ringan"
]
SRC_END = 33.40
TAIL = 1.2
END = 29.09
CAPTION_Y = 655

CAPTIONS = [
    (0.99, [("Scaffolding", 0.04, "box")]),
    (2.98, [("memang", 0.99, ""), ("sangat", 1.53, ""), ("membantu.", 2.07, "serif")]),
    (4.56, [("Aku", 2.98, ""), ("gunakan", 3.21, ""), ("benda", 4.11, ""), ("ini", 4.39, "")]),
    (5.50, [("untuk", 4.56, ""), ("nak", 4.88, ""), ("mengecat", 5.05, "box")]),
    (6.15, [("rumah", 5.50, ""), ("aku.", 5.86, "")]),
    (7.45, [("Ni", 6.15, ""), ("dia", 6.46, ""), ("punya", 6.70, ""), ("kaki", 7.07, "box")]),
    (8.03, [("dia", 7.45, ""), ("ni.", 7.60, "")]),
    (9.00, [("Kita", 8.03, ""), ("boleh", 8.28, ""), ("laras", 8.63, "serif")]),
    (10.05, [("nak", 9.00, ""), ("tinggi,", 9.33, "box")]),
    (10.60, [("nak", 10.05, ""), ("rendah.", 10.27, "box")]),
    (11.23, [("Ni", 10.60, ""), ("lubang", 10.75, ""), ("dia", 11.00, "")]),
    (12.05, [("untuk", 11.23, ""), ("step", 11.55, "serif"), ("dia.", 11.85, "")]),
    (13.06, [("Begitu", 12.05, ""), ("juga", 12.70, "")]),
    (14.40, [("sebelah", 13.06, ""), ("sana.", 13.77, "")]),
    (16.05, [("Dia", 14.40, ""), ("ringan", 14.70, "box"), ("saja.", 15.28, "")]),
    (16.77, [("Nak", 16.05, ""), ("angkat,", 16.21, "")]),
    (18.00, [("nak", 16.77, ""), ("pindah,", 16.98, ""), ("senang.", 17.54, "serif")]),
    (19.45, [("Dan", 18.00, ""), ("yang", 18.34, ""), ("spesial", 18.50, "box"), ("lagi,", 18.91, "")]),
    (20.65, [("kalau", 19.45, ""), ("tak", 19.77, ""), ("nak", 19.97, ""), ("guna,", 20.20, "")]),
    (22.23, [("kita", 20.65, ""), ("boleh", 20.98, ""), ("lipat", 21.33, "box"), ("dia.", 21.71, "")]),
    (23.16, [("Kita", 22.23, ""), ("simpan,", 22.53, "")]),
    (24.00, [("menjimatkan", 23.16, "serif"), ("ruang.", 23.70, "")]),
    (26.03, [("Harga", 24.00, ""), ("sangat-sangat", 24.34, ""), ("murah.", 25.45, "box")]),
    (27.13, [("Nak", 26.03, ""), ("tahu", 26.20, ""), ("berapa?", 26.55, "serif")]),
    (29.09, [("Klik", 27.13, ""), ("beg kuning.", 27.33, "box")]),
]

HOOK = dict(start=0.15, end=2.98, text="review **scaffolding**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.98, end=6.15, kicker="KEGUNAAN", title="Cat *rumah*",
         items=[("Sangat membantu", 3.21), ("Mengecat rumah", 5.05)]),
    dict(kind="check", start=6.15, end=14.40, kicker="01 · KAKI", title="Boleh *laras*",
         items=[("Nak tinggi", 9.33), ("Nak rendah", 10.27), ("Lubang untuk step", 10.75)]),
    dict(kind="check", start=14.40, end=18.00, kicker="02 · RINGAN", title="Ringan *saja*",
         items=[("Senang angkat", 16.21), ("Senang pindah", 16.98)]),
    dict(kind="check", start=18.00, end=24.00, kicker="03 · LIPAT", title="Jimat *ruang*",
         items=[("Boleh lipat", 21.33), ("Senang simpan", 22.53), ("Jimat ruang", 23.16)]),
    dict(kind="icon", start=24.00, end=26.03, kicker="04 · MURAH", title="Sangat *murah*", icon="tag"),
]
RAIL = dict(start=6.15, end=26.03, steps=[(6.15, "Laras"), (14.40, "Ringan"), (18.00, "Lipat"), (24.00, "Murah")])
CTA = dict(start=26.03, button_at=26.89, button="Tekan *beg kuning*",
           items=["Scaffolding boleh laras", "Ringan & boleh lipat", "Sangat murah"])
