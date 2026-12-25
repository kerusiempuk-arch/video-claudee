# Backpack Waterproof (Drive 1DTvPXq1kUFIPxOHvaf6JV-qT469MLVYw)
# label botol di rak latar dikaburkan dahulu:
#   .venv-style1/bin/python -I styles/style-4/projects/backpack_assets/blur_botol.py raw.mp4 raw_blur.mp4 check.jpg
# → guna raw_blur.mp4 sebagai RAW untuk build.py & cover.py
REMOVE = [
    (7.55, 8.68),    # "belah dalam kita tengok" (diulang terus "belah dalam pun ada lagi")
    (9.98, 10.20),   # "haa"
    (13.55, 14.50),  # "haa, nak letak" (diulang)
    (17.60, 19.45),  # "okey", "haa"
    (22.30, 23.38),  # "okey", "haa"
]
SRC_END = 31.9        # beg diturunkan keluar frame selepas "beg kuning"
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.4
PUNCH_Y = 0.25
BRIGHTEN = dict(shadows=0.30, blacks=0.08)   # dinding kuning dah cerah – cerahkan bahagian gelap sahaja

END = 24.27
HEAD_Y = 885          # dada (baju hitam) – kata hijau hilang atas dinding kuning
LABEL_Y = 46
CAPTION_Y = 1690
PHOTO = dict(at=29.3, crop=(0, 850, 1080, 860))
G = lambda *p: list(p)
CAPTIONS = [
    (1.04, [("Tengok", 0.0, False), ("backpack", 0.24, True), ("ni,", 0.62, False)]),
    (2.09, [("sangat", 1.06, False), ("banyak", 1.36, True), ("poket", 1.66, True)]),
    (3.40, [("kanan", 2.10, False), ("dan", 2.62, False), ("kiri,", 2.78, False)]),
    (4.35, [("daripada", 3.50, False), ("atas", 3.82, True)]),
    (5.55, [("sampai", 4.36, False), ("ke", 4.70, False), ("bawah,", 4.92, True)]),
    (6.50, [("depan", 5.62, False), ("pun", 5.94, False), ("ada,", 6.06, False)]),
    (7.17, [("belah", 6.56, False), ("dalam", 6.78, True), ("pun", 7.04, False)]),
    (7.85, [("ada", 7.18, False), ("lagi.", 7.42, False)]),
    (9.30, [("Ini", 7.92, False), ("satu", 8.28, False), ("ruangan,", 8.66, True)]),
    (10.35, [("ini", 9.36, False), ("pun", 9.56, False), ("ada", 9.70, False), ("lagi.", 9.90, False)]),
    (11.80, [("Nak letak", 10.42, False), ("laptop", 10.86, True), ("ke,", 11.24, False)]),
    (12.85, [("buku-buku", 11.88, True), ("ke,", 12.38, False)]),
    (13.55, [("semua", 12.88, False), ("boleh.", 12.98, True)]),
    (14.73, [("Dia", 13.80, False), ("hujan", 13.92, True), ("apa", 14.28, False), ("semua", 14.46, False)]),
    (15.48, [("tak", 14.74, False), ("basah,", 14.92, True)]),
    (16.26, [("dia", 15.52, False), ("waterproof.", 15.66, True)]),
    (16.95, [("Naik", 16.28, False), ("motor", 16.38, True), ("ke,", 16.74, False)]),
    (18.40, [("bagi ke", 16.98, False), ("anak", 17.30, True), ("sekolah", 17.44, True), ("ke,", 17.98, False)]),
    (19.38, [("sangat", 18.48, False), ("sesuai.", 18.64, True)]),
]
HOOK = dict(end=3.4, x=36, y=16, kicker="Tengok ni", title="Backpack.", title_at=0.3,
            sub=[(G(("Sangat ", False), ("banyak poket", True), (".", False)), 1.2), (G(("Kanan & kiri.", False),), 2.1)])
LABELS = [
    (6.55, 7.85, "belah dalam"), (7.90, 10.30, "ruangan dalam"),
    (16.28, 19.35, "sesuai untuk"),
]
HEADLINES = [
    (3.50, 5.55, G(("Atas sampai ", False), ("bawah.", True))),
    (5.60, 6.48, G(("Depan pun ", False), ("ada.", True))),
    (13.85, 15.45, G(("Hujan? Tak ", False), ("basah.", True))),
    (15.52, 16.24, G(("Waterproof", True), (" ✓", True))),
    (16.30, 16.95, G(("Naik ", False), ("motor", True), (" ✓", True))),
    (17.00, 18.40, G(("Anak ", False), ("sekolah", True), (" ✓", True))),
    (18.46, 19.36, G(("Sangat ", False), ("sesuai.", True))),
]
PANELS = [
    dict(start=10.36, end=13.62, label="muat apa?", title=("Semua", "boleh."),
         items=[(10.55, "01", "Ada ruangan dalam"), (10.90, "02", "Letak laptop"), (11.90, "03", "Letak buku-buku")]),
]
SFX_QUIET = [(16.25, 16.50), (18.40, 19.30)]   # "Naik", "sangat sesuai"
CTA_DARK = True
CTA = dict(at=19.42, y=1150, kicker="BERMINAT?", name=[G(("Backpack", False)), G(("Waterproof", True))],
           desc=G(("Banyak poket. ", False), ("Hujan tak basah", True), (".", False)), button="Tekan beg kuning", button_at=20.6)
COVERS = [
    dict(at=29.3, y=1190, label="banyak poket", kicker="Hujan tak basah!", name=[G(("Backpack", False)), G(("Waterproof", True))],
         points=[G(("Muat laptop & buku", False))]),
    dict(at=28.0, y=1190, label="sesuai untuk", kicker="Naik motor · sekolah", name=[G(("Backpack", False)), G(("Waterproof", True))],
         points=[G(("Sangat banyak poket", False))]),
]
