# Gris Sintetik + berus – pemegang pintu & bonet kereta (Drive 13QWxsjjJiRd6GmThuCYV043F9x3JXFbT)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.64),    # "haa"
    (2.44, 4.04),    # "haa ni, haa"
    (6.60, 7.09),    # "haa"
    (8.80, 10.26),   # "haa okey haa"
    (11.32, 15.90),  # "atau kat belakang, nanti dulu" + berjalan (plat kereta nampak)
    (18.30, 18.53),   # "haa" ("s" dalam "sapu" bermula 18.54)
    (19.75, 21.82),  # "haa, sapu, haa" (ulang)
    (23.25, 24.66),  # "haa"
    (25.65, 27.50),  # "haa kat sini, haa ni"
    (29.10, 33.86),  # gumam tak jelas
    (35.14, 35.42),  # jeda
    (37.78, 38.60),  # jeda
    (39.36, 39.96),  # jeda
    (44.36, 45.38),  # "haa"
    (47.84, 48.02),  # "haa"
    (50.70, 52.62),  # "sangat senang" (ulang)
    (54.05, 54.48),  # bunyi
]
SRC_END = 58.60
MIN_SILENCE = 0.6
PAD = 0.12
TAIL = 0.2
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 33.66
HEAD_Y = 165
CAPTION_Y = 1480
SHADE = True          # kaca / langit cerah di belakang tajuk
PHOTO = dict(at=55.8, crop=(250, 1020, 830, 640))
G = lambda *p: list(p)
CAPTIONS = [
    (1.00, [("Kat", 0.22, False), ("sini", 0.56, True), ("pun", 0.76, False)]),
    (1.80, [("boleh", 0.90, False), ("sapu", 1.26, True)]),
    (3.70, [("Tempat", 1.88, False), ("ada", 2.38, False), ("pergerakan", 2.74, True)]),
    (4.95, [("supaya", 3.76, False), ("senang", 4.40, True)]),
    (6.02, [("lebih", 5.10, False), ("lancar", 5.34, True)]),
    (7.10, [("Buat", 6.10, False), ("macam", 6.24, False), ("itu", 6.46, False), ("saja", 6.64, True)]),
    (7.88, [("Kat", 7.16, False), ("belakang", 7.24, True), ("ni", 7.64, False)]),
    (9.50, [("bonet", 7.90, True), ("kereta", 8.16, False), ("dah", 8.62, False), ("berbunyi", 8.76, True)]),
    (10.68, [("Sapu", 9.60, True), ("saja", 10.14, False), ("kat", 10.32, False), ("sini", 10.44, False)]),
    (12.05, [("supaya", 10.82, False), ("lebih", 11.28, False), ("licin", 11.50, True)]),
    (13.05, [("Sangat", 12.18, False), ("senang", 12.44, True)]),
    (14.62, [("Nampak", 13.14, False), ("macam", 13.50, False), ("dah", 13.70, False), ("berkarat", 13.86, True)]),
    (16.00, [("Tempat-tempat", 14.88, True), ("yang", 15.54, False)]),   # sambungan ayat tak jelas → suara kekal, tiada kapsyen
    (18.28, [("sapu", 17.60, True), ("saja", 17.92, False)]),
    (19.70, [("Nanti", 18.72, False), ("dia", 19.20, False), ("tak", 19.49, False), ("akan", 19.65, False)]),
    (20.74, [("berbunyi", 19.83, True), ("lagi", 20.30, False)]),
    (21.50, [("nak", 20.80, False), ("buka", 20.98, True)]),
    (22.42, [("nak", 21.48, False), ("tutup", 21.62, True), ("pintu", 21.82, False)]),
    (23.40, [("lebih", 22.42, False), ("lancar", 22.65, True)]),
    (24.72, [("Nampak", 23.51, False), ("dah", 23.87, False), ("berkarat", 24.00, True)]),
    (25.85, [("sapu", 25.00, True), ("saja", 25.48, False)]),
    (26.60, [("Warna", 25.95, False), ("jernih", 26.19, True)]),
    (28.08, [("Dia", 26.98, False), ("tak", 27.12, False), ("warna", 27.26, False), ("hitam", 27.52, True)]),
    (29.52, [("Sangat", 28.24, False), ("memudahkan", 28.55, True)]),
]
HOOK = dict(end=3.40, x=40, y=770, kicker="Pintu kereta tak lancar?", title="Sapu.", title_at=0.90,
            sub=[(G(("Tempat ada ", False), ("pergerakan", True), (".", False)), 1.88)])
LABELS = [
    (4.40, 7.08, "pemegang pintu"),
    (7.20, 13.00, "bonet kereta"),
    (23.50, 28.00, "tempat berkarat"),
]
HEADLINES = [
    (5.10, 6.05, G(("Lebih ", False), ("lancar.", True))),
    (6.10, 7.08, G(("Sapu ", False), ("saja.", True))),
    (7.90, 9.48, G(("Bonet ", False), ("berbunyi?", True))),
    (9.60, 10.70, G(("Sapu ", False), ("saja.", True))),
    (10.82, 12.05, G(("Lebih ", False), ("licin.", True))),
    (12.18, 13.02, G(("Sangat ", False), ("senang.", True))),
    (23.55, 24.90, G(("Dah ", False), ("berkarat?", True))),
    (25.00, 25.86, G(("Sapu ", False), ("saja.", True))),
    (25.95, 26.92, G(("Warna ", False), ("jernih.", True))),
    (26.98, 28.08, G(("Tak warna ", False), ("hitam", True), (" ✓", False))),
]
PANELS = [
    dict(start=18.35, end=23.38, label="lepas sapu", title=("Buka tutup", "lancar."),
         items=[(19.49, "01", G(("Tak ", False), ("berbunyi", True), (" lagi", False))),
                (20.80, "02", G(("Senang ", False), ("buka", True), (" pintu", False))),
                (21.48, "03", G(("Senang ", False), ("tutup", True), (" pintu", False)))]),
]
CTA = dict(at=29.60, y=1150, kicker="SAPU SAJA", name=[G(("Gris", False)), G(("Sintetik", True))],
           desc=G(("Warna jernih. ", False), ("Pintu & bonet lancar", True), (".", False)),
           button="Tekan beg kuning", button_at=30.40)
COVERS = [
    dict(at=55.75, label="pintu & bonet", kicker="Sapu saja", name=[G(("Gris", False)), G(("Sintetik", True))],
         points=[G(("Tak ", False), ("berbunyi", True), (" lagi", False))]),
    dict(at=0.10, y=740, label="kereta berbunyi?", kicker="Warna jernih", name=[G(("Gris", False)), G(("Sintetik", True))],
         points=[G(("Buka tutup ", False), ("lancar", True))]),
]
