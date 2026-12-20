# Portable Toilet (Drive 1UC2rwulo0S6nxChuuG1qw6RRdsp-ZjO9)
# Cover: make_cover.py raw.mp4 41.0 --style 2 --kicker "tandas · mudah alih" --title "Portable *toilet*" --pills "Ada baldi,Bawa ke mana-mana" --y 430
REMOVE = [
    (12.78, 13.02),  # "okay"
    (15.32, 15.60),  # "aa"
    (16.98, 18.20),  # "okay. Aa,"
    (22.45, 23.58),  # "baldi dia, aa," – ulangan ("baldi dia, baldi dia ni")
    (24.62, 25.28),  # "okey"
    (32.33, 37.80),  # "Aa, kalau tak nak guna … lubang jamban" – ambil ulangan kedua
]
SRC_END = 44.27
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong (cut.wav)
END = 33.78
CAPTION_Y = 655

CAPTIONS = [
    (1.64, [("Portable", 0.32, ""), ("toilet,", 1.03, "serif")]),
    (3.15, [("untuk", 1.64, ""), ("orang", 1.96, ""), ("keuzuran,", 2.32, "box")]),
    (4.07, [("orang", 3.15, ""), ("tua,", 3.55, "box")]),
    (5.14, [("ibu", 4.07, ""), ("mengandung,", 4.22, "serif")]),
    (6.50, [("ibu", 5.14, ""), ("lepas", 5.35, ""), ("bersalin,", 5.93, "box")]),
    (7.67, [("orang", 6.50, ""), ("sakit", 6.81, ""), ("lutut,", 7.17, "box")]),
    (8.76, [("sangat", 7.67, ""), ("sesuai.", 8.18, "serif")]),
    (10.13, [("Boleh", 8.76, ""), ("dibawa", 9.01, ""), ("ke", 9.41, ""), ("mana-mana.", 9.46, "box")]),
    (11.38, [("Ini", 10.13, ""), ("kita", 10.56, ""), ("boleh", 10.73, ""), ("buka", 11.08, "")]),
    (12.18, [("satu-satu,", 11.38, "serif")]),
    (13.01, [("letak", 12.18, ""), ("dalam", 12.39, ""), ("kereta", 12.79, "box")]),
    (13.99, [("balik", 13.01, ""), ("kampung", 13.41, "box"), ("ke,", 13.70, "")]),
    (15.07, [("pergi", 13.99, ""), ("mana-mana", 14.28, ""), ("pun", 14.90, "")]),
    (15.41, [("senang.", 15.07, "serif")]),
    (16.27, [("Nak", 15.41, ""), ("guna,", 15.58, "")]),
    (17.34, [("kita", 16.27, ""), ("buka", 16.55, ""), ("ni,", 16.86, "")]),
    (18.52, [("terus", 17.34, ""), ("boleh", 17.60, ""), ("duduk", 18.00, "box")]),
    (19.09, [("dalam", 18.52, ""), ("ni.", 18.82, "")]),
    (20.02, [("Dia", 19.09, ""), ("ada", 19.24, ""), ("baldi", 19.42, "box"), ("dia.", 19.78, "")]),
    (21.09, [("Kita", 20.02, ""), ("nak", 20.32, ""), ("guna", 20.44, ""), ("boleh,", 20.68, "")]),
    (22.27, [("tak", 21.09, ""), ("nak", 21.30, ""), ("guna", 21.46, ""), ("boleh.", 21.70, "")]),
    (23.00, [("Kalau", 22.27, ""), ("nak", 22.49, ""), ("guna,", 22.69, "")]),
    (24.60, [("pastikan", 23.00, ""), ("sarung", 23.61, ""), ("plastik", 24.04, "box")]),
    (25.78, [("dulu", 24.60, ""), ("supaya", 24.72, ""), ("senang", 25.12, "")]),
    (27.14, [("kita", 25.78, ""), ("nak", 25.98, ""), ("cuci", 26.27, ""), ("kotoran.", 26.44, "serif")]),
    (27.88, [("Kalau", 27.14, ""), ("tak", 27.36, ""), ("nak", 27.47, ""), ("guna,", 27.61, "")]),
    (29.04, [("kita", 27.88, ""), ("angkat", 28.07, ""), ("betul-betul,", 28.35, "")]),
    (30.02, [("kita", 29.04, ""), ("letak", 29.36, "")]),
    (32.00, [("pada", 30.02, ""), ("atas", 30.32, ""), ("lubang", 30.62, ""), ("jamban.", 30.93, "box")]),
    (33.78, [("Berminat,", 32.00, ""), ("dapatkan", 32.32, ""), ("di", 32.69, ""), ("beg kuning", 32.80, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **portable toilet**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.64, end=8.76, kicker="01 · SESUAI", title="Sangat *sesuai*",
         items=[("Orang keuzuran & tua", 2.32), ("Ibu mengandung & bersalin", 4.22), ("Orang sakit lutut", 7.17)]),
    dict(kind="check", start=8.76, end=15.41, kicker="02 · MUDAH ALIH", title="Bawa *ke mana-mana*",
         items=[("Boleh buka satu-satu", 11.38), ("Letak dalam kereta", 12.79), ("Balik kampung", 13.41)]),
    dict(kind="check", start=15.41, end=22.27, kicker="03 · GUNA", title="Terus *duduk*",
         items=[("Buka & terus duduk", 18.00), ("Ada baldi", 19.42)]),
    dict(kind="check", start=22.27, end=27.14, kicker="04 · CUCI", title="Senang *cuci*",
         items=[("Sarung plastik dulu", 23.61), ("Senang cuci kotoran", 26.44)]),
]
RAIL = dict(start=1.64, end=27.14, steps=[(1.64, "Sesuai"), (8.76, "Mudah alih"), (15.41, "Guna"), (22.27, "Cuci")])
CTA = dict(start=27.14, button_at=31.58, button="Tekan *beg kuning*",
           items=["Sesuai orang tua & keuzuran", "Boleh buka, bawa ke mana-mana", "Ada baldi, senang cuci", "Boleh letak atas jamban"])
