# Guard Lutut – span bulat + tetulang tepi (Drive 1m7yDY3X0MUdqN4qOHgC9QB5nOGjJBnCS)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.05, 5.64),    # "okay"
    (6.95, 11.32),   # "okay … dekat belah dalam" (ulang "belah dalam kita tengok") + bunyi gerak kamera
    (18.32, 19.26),  # "aku lipat" ambilan pertama – simpan yang terus ke "dia akan lurus"
    (32.42, 33.58),  # gagap "getah," sebelum "getah dia pun"
]
SRC_END = 40.12      # bunyi klik 40.15
TAIL = 0.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 28.89
HEAD_Y = 740          # duduk, kepala di atas frame → tajuk di dada (atas produk)
LABEL_Y = 46
CAPTION_Y = 1640      # bawah produk
PHOTO = dict(at=35.0, crop=(20, 740, 960, 740))
G = lambda *p: list(p)
CAPTIONS = [
    (0.54, [("Guard", 0.00, True), ("ni", 0.36, False)]),
    (1.44, [("spesial", 0.56, True)]),
    (2.20, [("Bahagian", 1.48, False), ("lutut", 1.84, True)]),
    (2.90, [("tengok", 2.22, False), ("dia", 2.56, False), ("ada", 2.74, False)]),
    (3.85, [("span", 2.92, True), ("tambahan", 3.20, True)]),
    (5.25, [("Dia", 4.02, False), ("bulat", 4.08, True), ("macam", 4.46, False), ("tu", 4.80, False)]),
    (6.45, [("Belah", 5.30, False), ("dalam", 5.56, True), ("kita", 5.84, False), ("tengok", 6.06, False)]),
    (7.38, [("Kanan,", 6.50, False), ("kiri,", 6.92, False)]),
    (8.25, [("depan", 7.44, True)]),
    (9.52, [("Dia", 8.36, False), ("ada", 8.48, False), ("macam", 8.94, False)]),
    (10.50, [("tetulang", 9.54, True), ("keras", 10.16, True)]),
    (11.85, [("macam", 10.52, False), ("tu", 10.82, False), ("yang", 11.00, False), ("tepi", 11.10, False), ("ni", 11.42, False)]),
    (12.40, [("Tengok", 11.98, False)]),
    (13.40, [("aku", 12.46, False), ("lipat,", 12.80, True)]),
    (14.42, [("dia", 13.48, False), ("akan", 13.66, False), ("lurus", 13.86, True)]),
    (15.18, [("dengan", 14.22, False), ("sendiri", 14.44, True)]),
    (16.10, [("Jadinya", 15.30, False), ("lebih", 15.66, False)]),
    (17.62, [("meyakinkan", 16.12, True), ("bila", 16.90, False), ("pakai", 17.10, False)]),
    (18.90, [("Yang", 17.70, False), ("selalu", 17.88, False), ("jalan,", 18.18, True)]),
    (20.12, [("tracking", 18.98, True), ("apa", 19.34, False), ("semua", 19.56, False), ("tu,", 19.86, False)]),
    (21.22, [("naik", 20.18, False), ("motor", 20.30, True), ("ke,", 20.72, False)]),
    (21.88, [("naik", 21.28, False), ("tangga,", 21.44, True)]),
    (22.90, [("turun", 21.94, False), ("tangga", 22.14, True), ("tu", 22.56, False)]),
    (23.87, [("sangat", 22.96, False), ("sesuai", 23.18, True)]),
    (24.77, [("Getah", 23.91, True), ("dia", 24.17, False), ("pun", 24.41, False)]),
    (25.91, [("elastik,", 24.83, True), ("tebal", 25.39, True)]),
]
HOOK = dict(end=3.92, x=40, y=1290, kicker="Guard lutut ni", title="spesial.", title_at=0.30,
            sub=[(G(("Ada ", False), ("span tambahan", True), (".", False)), 2.74)])
LABELS = [
    (4.02, 5.25, "span"),
    (5.30, 8.30, "belah dalam"),
    (8.94, 11.88, "di tepi"),
]
HEADLINES = [
    (4.02, 5.25, G(("Span ", False), ("bulat.", True))),
    (5.30, 6.46, G(("Belah ", False), ("dalam.", True))),
    (6.50, 7.40, G(("Kanan, ", False), ("kiri.", True))),
    (7.44, 8.30, G(("Depan.", True))),
    (9.54, 11.88, G(("Tetulang ", False), ("keras.", True))),
    (12.46, 13.44, G(("Aku ", False), ("lipat…", True))),
    (13.86, 15.20, G(("Lurus ", False), ("sendiri.", True))),
    (18.98, 20.14, G(("Tracking", True), (" ✓", False))),
    (20.18, 21.24, G(("Naik ", False), ("motor", True), (" ✓", False))),
    (21.28, 21.90, G(("Naik ", False), ("tangga", True), (" ✓", False))),
    (21.94, 22.92, G(("Turun ", False), ("tangga", True), (" ✓", False))),
    (22.96, 23.87, G(("Sangat ", False), ("sesuai.", True))),
    (23.91, 25.35, G(("Getah ", False), ("elastik.", True))),
    (25.39, 25.91, G(("Getah ", False), ("tebal.", True))),
]
PANELS = [
    dict(start=15.24, end=18.94, label="bila pakai", title=("Lebih", "meyakinkan."),
         items=[(15.80, "01", "Span tambahan"), (16.40, "02", "Tetulang di tepi"),
                (17.10, "03", G(("Lurus ", False), ("dengan sendiri", True)))]),
]
CTA = dict(at=25.95, y=1150, photo_y=330, kicker="SPAN TAMBAHAN", name=[G(("Guard", False)), G(("Lutut", True))],
           desc=G(("Getah elastik. ", False), ("Tebal", True), (".", False)),
           button="Tekan beg kuning", button_at=26.52)
COVERS = [
    dict(at=38.0, y=1140, label="lebih meyakinkan", kicker="Span tambahan", name=[G(("Guard", False)), G(("Lutut", True))],
         points=[G(("Getah ", False), ("elastik & tebal", True))]),
    dict(at=35.0, y=1140, label="sangat sesuai", kicker="Naik turun tangga", name=[G(("Guard", False)), G(("Lutut", True))],
         points=[G(("Tracking · ", False), ("naik motor", True))]),
]
