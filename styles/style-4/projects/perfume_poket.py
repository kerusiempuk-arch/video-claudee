# Perfume Poket 6 perisa (Drive 1PlvObEaBcN5N3hnPxiw7qaCOhpG66QOa)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.16, 4.52),    # "haa"
    (5.28, 5.62),    # "okey" sebelum "boleh pilih"
    (15.70, 16.08),  # jeda "letak … atas meja"
    (17.18, 17.78),  # "okey" sebelum "sangat harum"
    (19.58, 19.76),  # jeda berangin
    (23.08, 23.28),  # jeda "berminat dengan … perfume"
]
PAD = 0.12
MIN_SILENCE = 0.36
SRC_END = 25.70      # selepas "beg kuning", sebelum tangan turun
TAIL = 0.35
BRIGHTEN = dict(shadows=0.25, blacks=0.06)   # langit + baju dah cerah → angkat bahagian gelap sahaja
PUNCH_Y = 0.25
PHOTO = dict(file="styles/style-1/projects/pewangi_poket_assets/6_perisa.jpg")   # gambar listing owner

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.10
HEAD_Y = 1400         # kepala dekat atas + pek di kedua-dua tangan paras dada/perut → tajuk bawah produk
LABEL_Y = 46
CAPTION_Y = 1640
SHADE = True          # latar rumput cerah
G = lambda *p: list(p)
CAPTIONS = [
    (1.02, [("Perfume", 0.10, True), ("poket", 0.58, True)]),
    (2.18, [("ada", 1.06, False), ("6", 1.80, True)]),
    (3.34, [("perisa", 2.20, True), ("semua", 2.80, False)]),
    (4.08, [("Sangat", 3.42, False), ("banyak", 3.58, True)]),
    (5.44, [("Boleh", 4.14, False), ("pilih", 4.34, True), ("mana satu", 4.68, False)]),
    (6.84, [("Letak", 5.54, False), ("dalam", 5.78, False), ("poket", 6.02, True), ("boleh", 6.38, False)]),
    (8.16, [("Letak", 6.90, False), ("dalam", 7.04, False), ("kereta", 7.28, True), ("boleh", 7.64, False)]),
    (9.12, [("Bilik", 8.24, True), ("tidur", 8.48, True), ("boleh", 8.84, False)]),
    (10.12, [("Bilik", 9.16, True), ("air", 9.48, True), ("boleh", 9.66, False)]),
    (11.12, [("Ruang", 10.22, True), ("tamu", 10.42, True), ("boleh", 10.66, False)]),
    (12.02, [("Atau", 11.22, False), ("bawa", 11.62, False)]),
    (13.18, [("ke", 12.04, False), ("tempat", 12.20, True), ("kerja", 12.36, True)]),
    (14.80, [("letak", 13.24, False), ("atas", 13.66, False), ("meja", 14.00, True)]),
    (16.45, [("Sangat", 14.92, False), ("harum", 15.40, True), ("baunya", 15.78, False)]),
    (17.60, [("Senang", 16.58, False), ("dibawa", 16.84, True)]),
    (18.76, [("Harga", 17.72, False), ("sangat", 17.94, False), ("murah", 18.24, True)]),
]
HOOK = dict(end=3.34, x=40, y=1220, kicker="Boleh pilih mana satu", title="Perfume.", title_at=0.10,
            sub=[(G(("Ada ", False), ("6 perisa", True), (" semua.", False)), 1.80)])
LABELS = [
    (3.40, 5.44, "6 perisa"),
    (5.54, 13.20, "letak di mana"),  # tamat sebelum kepala naik
]
HEADLINES = [
    (3.40, 4.10, G(("Sangat ", False), ("banyak.", True))),
    (4.14, 5.48, G(("Pilih ", False), ("mana satu.", True))),
    (5.54, 6.86, G(("Dalam ", False), ("poket", True), (" ✓", False))),
    (6.90, 8.18, G(("Dalam ", False), ("kereta", True), (" ✓", False))),
    (8.24, 9.12, G(("Bilik ", False), ("tidur", True), (" ✓", False))),
    (9.16, 10.16, G(("Bilik ", False), ("air", True), (" ✓", False))),
    (10.22, 11.20, G(("Ruang ", False), ("tamu", True), (" ✓", False))),
    (12.04, 13.20, G(("Tempat ", False), ("kerja", True), (" ✓", False))),
    (13.24, 14.78, G(("Atas ", False), ("meja", True), (" ✓", False))),
]
PANELS = [
    dict(start=14.84, end=18.74, label="perfume poket", title=("Sangat", "harum."),
         items=[(15.40, "01", G(("Ada ", False), ("6 perisa", True))),
                (16.58, "02", G(("Senang ", False), ("dibawa", True))),
                (17.72, "03", G(("Harga ", False), ("murah", True)))]),
]
CTA = dict(at=18.80, y=1230, kicker="SANGAT HARUM", name=[G(("Perfume", False)), G(("Poket", True))],
           desc=G(("6 perisa. ", False), ("Harga murah", True), (".", False)),
           button="Tekan beg kuning", button_at=19.40, photo_y=1130)
COVERS = [  # at = masa video ASAL
    dict(at=23.6, y=1180, label="6 perisa", kicker="Sangat harum", name=[G(("Perfume", False)), G(("Poket", True))],
         points=[G(("Senang ", False), ("dibawa", True)), G(("Harga ", False), ("murah", True))]),
    dict(at=1.0, y=1180, label="letak di mana", kicker="6 perisa", name=[G(("Perfume", False)), G(("Poket", True))],
         points=[G(("Poket · ", False), ("kereta", True)), G(("Bilik · ", False), ("ruang tamu", True))]),
]
