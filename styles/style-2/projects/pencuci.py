# Cecair pencuci pinggan / Dishwashing liquid (Drive 1hM6yFcmqUJRttHOmXkOjspYVqq_9At8j)
REMOVE = [
    (5.05, 9.57),    # bunyi kecil + "Sekarang" pertama (diulang)
    (11.70, 13.10),  # "Dishwashing" pertama (ulangan)
    (16.75, 17.03),  # "Haa"
    (18.90, 19.97),  # "Okay, aa"
    (22.92, 27.08),  # "Cepat bro" + bunyi
    (28.98, 30.40),  # "kita picit" kedua (ulangan)
    (32.28, 35.02),  # "Haa tengok. Aku tekan saja" (ulangan)
    (39.00, 39.80),  # "Okay,"
    (43.00, 43.46),  # "Okay,"
    (44.64, 45.08),  # "Haa"
    (45.90, 48.90),  # "Kesan minyak. Sangat senang." (diulang lepas ni)
    (50.97, 59.95),  # "okay. Haa nak menggunakan. Haa tengok kesan minyak terus hilang okay" (ulangan)
    (59.95, 60.15),  # "Haa"
    (61.75, 63.05),  # "Jadinya jimat." (ayat penuh lepas ni)
    (69.20, 69.62),  # "Okay,"
    (72.05, 76.08),  # "Haa kita tengok" (ulangan)
    (77.65, 79.84),  # "Haa haa"
    (81.36, 90.57),  # "Okay kita tengok. Haa tengok kesan minyak. Haa" (ulangan)
    (93.75, 95.85),  # "okay" + senyap
]
SRC_END = 101.85
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 49.84
CAPTION_Y = 655

CAPTIONS = [
    (1.68, [("Menggunakan", 0.01, ""), ("sabun", 0.88, "box"), ("biasa", 1.28, "")]),
    (3.61, [("dengan", 1.68, ""), ("kekotoran", 2.16, "serif"), ("macam ni,", 2.88, "")]),
    (4.85, [("dia", 3.61, ""), ("susah", 3.78, "box"), ("nak", 4.06, ""), ("tanggal.", 4.23, "")]),
    (5.84, [("Sekarang", 4.91, ""), ("aku", 5.28, ""), ("dah", 5.63, "")]),
    (6.80, [("miliki", 5.84, ""), ("benda ni.", 6.31, "")]),
    (8.17, [("Dishwashing", 6.80, "box"), ("liquid.", 7.54, "serif")]),
    (9.14, [("Aku", 8.17, ""), ("nak", 8.36, ""), ("cuci", 8.59, ""), ("kuali", 8.82, "box")]),
    (10.00, [("di", 9.14, ""), ("rumah", 9.31, ""), ("aku,", 9.61, "")]),
    (11.26, [("isteri", 10.00, ""), ("aku", 10.32, ""), ("baru", 10.55, ""), ("lepas", 10.87, "")]),
    (12.13, [("masak", 11.26, "serif"), ("tadi.", 11.71, "")]),
    (12.64, [("Kita", 12.13, ""), ("tengok,", 12.31, "")]),
    (14.20, [("berkesan", 12.64, "box"), ("ke,", 13.26, ""), ("berkesan.", 13.44, "serif")]),
    (15.99, [("Nak", 14.20, ""), ("guna", 14.45, ""), ("senang", 14.92, "box"), ("saja.", 15.40, "")]),
    (17.40, [("Ini", 15.99, ""), ("kita", 16.20, ""), ("tekan", 16.54, "serif"), ("saja.", 16.92, "")]),
    (18.93, [("Tengok,", 17.40, ""), ("masukkan", 17.92, ""), ("cecair", 18.53, "box")]),
    (19.83, [("pencuci", 18.93, ""), ("ni", 19.49, ""), ("ke", 19.66, "")]),
    (21.22, [("dalam", 19.83, ""), ("kuali", 20.22, "serif"), ("ni.", 20.62, "")]),
    (22.99, [("Tengok,", 21.22, ""), ("aku", 21.84, ""), ("menggunakan", 22.09, "")]),
    (23.71, [("span.", 22.99, "box")]),
    (24.92, [("Tengok", 23.71, ""), ("aku", 24.19, ""), ("cuci.", 24.35, "")]),
    (26.13, [("Sangat", 24.92, ""), ("senang.", 25.41, "serif")]),
    (28.25, [("Kesan minyak", 26.13, "box"), ("terus", 26.87, ""), ("hilang.", 27.28, "serif")]),
    (29.14, [("Sangat", 28.25, ""), ("cepat", 28.52, "box"), ("nak", 28.84, ""), ("buat", 28.93, "")]),
    (29.61, [("kerja.", 29.14, "")]),
    (32.00, [("Jadinya", 29.61, ""), ("masa", 30.68, ""), ("lebih", 31.23, "")]),
    (33.20, [("jimat.", 32.00, "serif")]),
    (34.76, [("Cuci", 33.20, ""), ("bahagian", 33.76, ""), ("belakang", 34.23, "box")]),
    (35.72, [("kuali,", 34.76, ""), ("aku", 34.99, ""), ("cuci.", 35.20, "")]),
    (36.53, [("Sekarang", 35.72, ""), ("aku", 36.31, "")]),
    (37.57, [("bilas", 36.53, "box"), ("dengan", 36.92, ""), ("air,", 37.42, "")]),
    (38.32, [("kita", 37.57, ""), ("tengok", 37.92, "")]),
    (39.20, [("hasil", 38.32, "serif"), ("dia.", 38.66, "")]),
    (40.49, [("Senang", 39.20, "box"), ("saja", 39.77, ""), ("nak", 39.96, ""), ("buat.", 40.23, "")]),
    (41.90, [("Tengok,", 40.49, ""), ("kotoran", 41.20, "box")]),
    (42.82, [("kesan minyak", 41.90, "")]),
    (44.20, [("sudah", 42.82, ""), ("tak ada.", 43.42, "serif")]),
    (45.41, [("Memang", 44.20, ""), ("puas", 44.66, "box"), ("hati", 44.88, ""), ("aku", 45.18, "")]),
    (47.20, [("menggunakan", 45.41, ""), ("pencuci", 46.26, "serif"), ("ni.", 46.85, "")]),
    (48.44, [("Berminat", 47.20, ""), ("dapatkan", 47.83, "")]),
    (48.60, [("di", 48.44, "")]),
    (49.84, [("beg kuning", 48.60, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **dishwashing liquid**", x=350, y=860)

CARDS = [
    dict(kind="vs", start=0.88, end=8.17, kicker="KESAN MINYAK", old="Sabun", new="Dishwashing", new_at=6.80),
    dict(kind="check", start=14.20, end=21.22, kicker="01 · MUDAH", title="Senang *guna*",
         items=[("Tekan saja", 16.54), ("Terus ke kuali", 19.83)]),
    dict(kind="check", start=21.22, end=28.25, kicker="02 · BERKESAN", title="Minyak *hilang*",
         items=[("Cuci dengan span", 22.99), ("Sangat senang", 24.92), ("Kesan minyak hilang", 27.28)]),
    dict(kind="icon", start=28.25, end=33.20, kicker="03 · CEPAT", title="Masa lebih *jimat*", icon="bolt"),
    dict(kind="check", start=33.20, end=44.20, kicker="04 · HASIL", title="Kotoran *tak ada*",
         items=[("Belakang kuali", 34.23), ("Bilas dengan air", 36.53), ("Kesan minyak hilang", 42.82)]),
    dict(kind="icon", start=44.20, end=47.20, kicker="PUAS HATI", title="Memang *puas hati*", icon="heart"),
]
RAIL = dict(start=14.20, end=44.20, steps=[(14.20, "Mudah"), (21.22, "Berkesan"), (28.25, "Jimat"), (33.20, "Hasil")])
CTA = dict(start=46.95, button_at=47.83, button="Tekan *beg kuning*",
           items=["Kesan minyak terus hilang", "Senang guna – tekan saja", "Jimat masa", "Memang puas hati"])
