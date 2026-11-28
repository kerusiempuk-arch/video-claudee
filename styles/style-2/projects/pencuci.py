# Cecair pencuci pinggan / Dishwashing liquid (Drive 1hM6yFcmqUJRttHOmXkOjspYVqq_9At8j)
REMOVE = [
    (5.05, 9.57),    # bunyi kecil + "Sekarang" pertama (diulang)
    (18.90, 19.76),  # "Okay, aa"
    (22.92, 27.08),  # "Cepat bro" + bunyi
    (28.98, 30.40),  # "kita picit" kedua (ulangan)
    (32.28, 35.02),  # "Haa tengok. Aku tekan saja" (ulangan)
    (39.00, 39.80),  # "Okay,"
    (45.90, 48.90),  # "Kesan minyak. Sangat senang." (diulang lepas ni)
    (50.97, 59.95),  # "okay. Haa nak menggunakan. Haa tengok kesan minyak terus hilang okay" (ulangan)
    (59.95, 60.15),  # "Haa"
    (61.75, 63.05),  # "Jadinya jimat." (ayat penuh lepas ni)
    (72.05, 76.08),  # "Haa kita tengok" (ulangan)
    (77.65, 79.84),  # "Haa haa"
    (81.36, 90.57),  # "Okay kita tengok. Haa tengok kesan minyak. Haa" (ulangan)
    (93.75, 95.85),  # "okay" + senyap
]
SRC_END = 101.4
TAIL = 0.7
# --- overlay, masa ikut video SELEPAS dipotong
END = 52.35
CAPTION_Y = 655

CAPTIONS = [
    (1.68, [("Menggunakan", 0.01, ""), ("sabun", 0.88, "box"), ("biasa", 1.28, "")]),
    (3.61, [("dengan", 1.68, ""), ("kekotoran", 2.16, "serif"), ("macam ni,", 2.88, "")]),
    (4.85, [("dia", 3.61, ""), ("susah", 3.78, "box"), ("nak", 4.06, ""), ("tanggal.", 4.23, "")]),
    (6.98, [("Sekarang", 4.91, ""), ("aku", 5.28, ""), ("dah", 5.63, ""), ("miliki", 5.78, "")]),
    (7.34, [("benda ni,", 6.24, "")]),
    (9.40, [("dishwashing", 6.98, "box"), ("liquid.", 8.07, "serif")]),
    (10.60, [("Aku", 9.40, ""), ("nak", 9.65, ""), ("cuci", 9.96, ""), ("kuali", 10.16, "box")]),
    (11.43, [("di", 10.60, ""), ("rumah", 10.68, ""), ("aku,", 11.06, "")]),
    (12.92, [("isteri", 11.43, ""), ("aku", 11.91, ""), ("baru", 12.13, ""), ("lepas", 12.50, "")]),
    (13.75, [("masak", 12.92, "serif"), ("tadi.", 13.19, "")]),
    (14.54, [("Kita", 13.75, ""), ("tengok,", 14.12, "")]),
    (16.00, [("berkesan", 14.54, "box"), ("ke,", 15.16, ""), ("berkesan.", 15.32, "serif")]),
    (17.64, [("Nak", 16.00, ""), ("guna", 16.52, ""), ("senang", 16.63, "box"), ("saja.", 17.20, "")]),
    (19.20, [("Ini", 17.64, ""), ("kita", 17.90, ""), ("tekan", 18.25, "serif"), ("saja.", 18.68, "")]),
    (20.91, [("Tengok,", 19.20, ""), ("masukkan", 19.72, ""), ("cecair", 20.42, "box")]),
    (21.78, [("pencuci", 20.91, ""), ("ni", 21.46, ""), ("ke", 21.63, "")]),
    (23.02, [("dalam", 21.78, ""), ("kuali", 22.21, "serif"), ("ni.", 22.64, "")]),
    (24.88, [("Tengok", 23.02, ""), ("aku", 23.57, ""), ("menggunakan", 23.84, "")]),
    (25.67, [("span,", 24.88, "box")]),
    (26.96, [("tengok", 25.67, ""), ("aku", 25.95, ""), ("cuci.", 26.20, "")]),
    (28.46, [("Sangat", 26.96, ""), ("senang.", 27.53, "serif")]),
    (30.60, [("Kesan minyak", 28.46, "box"), ("terus", 29.21, ""), ("hilang.", 29.85, "serif")]),
    (31.88, [("Sangat", 30.60, ""), ("cepat", 31.07, "box"), ("nak", 31.34, ""), ("buat", 31.56, "")]),
    (32.48, [("kerja.", 31.88, "")]),
    (34.43, [("Jadinya", 32.48, ""), ("masa", 33.30, ""), ("lebih", 33.76, "")]),
    (35.00, [("jimat.", 34.43, "serif")]),
    (36.68, [("Cuci", 35.00, ""), ("bahagian", 35.57, ""), ("belakang", 36.04, "box")]),
    (37.88, [("kuali,", 36.68, ""), ("aku", 37.08, ""), ("cuci.", 37.34, "")]),
    (38.76, [("Sekarang", 37.88, ""), ("aku", 38.52, "")]),
    (39.96, [("bilas", 38.76, "box"), ("dengan", 39.08, ""), ("air,", 39.72, "")]),
    (41.00, [("kita", 39.96, ""), ("tengok", 40.28, "")]),
    (42.00, [("hasil", 41.00, "serif"), ("dia.", 41.66, "")]),
    (43.29, [("Senang", 42.00, "box"), ("saja", 42.52, ""), ("nak", 42.76, ""), ("buat.", 43.07, "")]),
    (44.63, [("Tengok,", 43.29, ""), ("kotoran", 44.00, "box")]),
    (45.81, [("kesan minyak", 44.63, ""), ("sudah", 45.37, "")]),
    (46.75, [("tak", 45.81, ""), ("ada.", 46.07, "serif")]),
    (47.86, [("Memang", 46.75, ""), ("puas", 47.01, "box"), ("hati", 47.26, ""), ("aku", 47.60, "")]),
    (49.67, [("menggunakan", 47.86, ""), ("pencuci", 48.90, "serif"), ("ni.", 49.33, "")]),
    (50.98, [("Berminat", 49.67, ""), ("dapatkan", 50.28, "")]),
    (51.31, [("di", 50.98, "")]),
    (52.35, [("beg kuning", 51.31, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **dishwashing liquid**", x=350, y=860)

CARDS = [
    dict(kind="vs", start=0.88, end=9.40, kicker="KESAN MINYAK", old="Sabun", new="Dishwashing", new_at=6.98),
    dict(kind="check", start=16.00, end=23.02, kicker="01 · MUDAH", title="Senang *guna*",
         items=[("Tekan saja", 18.25), ("Terus ke kuali", 21.78)]),
    dict(kind="check", start=23.02, end=30.60, kicker="02 · BERKESAN", title="Minyak *hilang*",
         items=[("Cuci dengan span", 24.88), ("Sangat senang", 26.96), ("Kesan minyak hilang", 29.85)]),
    dict(kind="icon", start=30.60, end=35.00, kicker="03 · CEPAT", title="Masa lebih *jimat*", icon="bolt"),
    dict(kind="check", start=35.00, end=46.75, kicker="04 · HASIL", title="Kotoran *tak ada*",
         items=[("Belakang kuali", 36.04), ("Bilas dengan air", 38.76), ("Kesan minyak hilang", 45.37)]),
    dict(kind="icon", start=46.75, end=49.67, kicker="PUAS HATI", title="Memang *puas hati*", icon="heart"),
]
RAIL = dict(start=16.00, end=46.75, steps=[(16.00, "Mudah"), (23.02, "Berkesan"), (30.60, "Jimat"), (35.00, "Hasil")])
CTA = dict(start=49.67, button_at=50.28, button="Tekan *beg kuning*",
           items=["Kesan minyak terus hilang", "Senang guna – tekan saja", "Jimat masa", "Memang puas hati"])
