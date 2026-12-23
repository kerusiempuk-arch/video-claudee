# Pewangi poket (Drive 109ePf11LaSJ91YX1e293avfW1jlYz9Vv)
# Selepas build.py, ganti gambar kad dengan gambar listing owner (6 perisa):
#   ffmpeg -y -i styles/style-1/projects/pewangi_poket_assets/6_perisa.jpg <work_dir>/assets/product.png
REMOVE = [
    (12.66, 13.44),  # "okay"
    (17.08, 17.84),  # "okay"
    (26.18, 28.46),  # jeda + "okay, nah"
    (31.10, 31.47),  # "ok"
]
SRC_END = 35.70      # selepas "beg kuning", sebelum dia tunduk
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 28.21
HEAD_Y = 165
LABEL_Y = 46
CAPTION_Y = 1690      # bawah paket yang dipegang di riba
PHOTO = dict(at=5.5, crop=(160, 1200, 760, 420))   # diganti gambar listing (atas)
G = lambda *p: list(p)
CAPTIONS = [  # senarai perisa (7.06–11.34) tiada kapsyen: tajuk atas dah sebut, kapsyen kena paket
    (1.90, [("Sangat", 0.00, False), ("menyegarkan", 0.92, True)]),
    (3.50, [("sangat", 2.06, False), ("menenangkan", 2.28, True)]),
    (4.26, [("Ini", 3.62, False), ("adalah", 3.74, False)]),
    (5.40, [("pewangi", 4.28, True), ("poket", 4.76, True)]),
    (6.95, [("Ada", 5.48, False), ("pelbagai", 5.66, False), ("perisa", 6.14, True)]),
    (12.55, [("Aku", 11.42, False), ("beli", 11.56, False), ("ni", 11.92, False)]),
    (13.85, [("harga", 12.76, False), ("sangat", 13.12, False), ("murah", 13.44, True)]),
    (14.85, [("sangat", 13.90, False), ("berbaloi", 14.12, True)]),
    (15.82, [("Letak", 15.00, False), ("dalam", 15.22, False), ("poket", 15.44, True)]),
    (17.10, [("sambil", 15.84, False), ("jalan-jalan", 16.16, True)]),
    (18.40, [("lebih", 17.20, False), ("menenangkan", 17.36, True)]),
    (19.20, [("fikiran", 18.42, True)]),
    (20.55, [("Letak", 19.34, False), ("dalam", 19.50, False), ("kereta", 19.76, True), ("ke", 20.34, False)]),
    (21.28, [("letak", 20.60, False), ("kat", 20.96, False), ("bilik", 21.04, True)]),
    (22.02, [("tidur", 21.30, True), ("ke", 21.80, False)]),
    (22.82, [("ketahanan", 22.10, False), ("dia", 22.64, False)]),
    (23.80, [("30", 22.84, True), ("hari", 23.20, True)]),
    (24.68, [("Satu", 23.90, False), ("paket", 24.16, True), ("ni", 24.54, False)]),
    (25.45, [("sangat", 24.70, False), ("lama", 25.00, True)]),
]
HOOK = dict(end=3.52, x=40, y=60, kicker="Untuk poket, kereta & bilik", title="Pewangi.", title_at=0.25,
            sub=[(G(("Sangat ", False), ("menyegarkan", True), (",", False)), 0.92),
                 (G(("sangat ", False), ("menenangkan", True), (".", False)), 2.28)])
LABELS = [
    (5.48, 11.34, "perisa"),
    (12.76, 14.85, "harga"),
    (15.00, 22.00, "letak mana"),
]
HEADLINES = [
    (5.66, 7.02, G(("Pelbagai ", False), ("perisa.", True))),
    (7.06, 7.86, G(("Berry", True), (" ✓", False))),
    (7.90, 8.88, G(("Jasmine", True), (" ✓", False))),
    (8.92, 9.84, G(("Sea ", False), ("breeze", True), (" ✓", False))),
    (9.88, 10.60, G(("Rose", True), (" ✓", False))),
    (10.64, 11.34, G(("Lemon", True), (" ✓", False))),
    (12.76, 14.85, G(("Sangat ", False), ("murah.", True))),
    (15.22, 17.12, G(("Dalam ", False), ("poket", True), (" ✓", False))),
    (17.20, 19.28, G(("Fikiran ", False), ("tenang.", True))),
    (19.50, 20.56, G(("Dalam ", False), ("kereta", True), (" ✓", False))),
    (20.60, 22.00, G(("Bilik ", False), ("tidur", True), (" ✓", False))),
]
PANELS = [
    dict(start=22.05, end=25.50, label="ketahanan", title=("Tahan", "30 hari."),
         items=[(22.84, "01", G(("30 hari", True), (" wangi", False))), (23.90, "02", "Satu paket saja"), (24.70, "03", "Sangat lama")]),
]
CTA = dict(at=25.54, y=1150, kicker="PELBAGAI PERISA", name=[G(("Pewangi", False)), G(("Poket", True))],
           desc=G(("Tahan 30 hari. ", False), ("Harga murah", True), (".", False)),
           button="Tekan beg kuning", button_at=26.00)
COVERS = [  # at = masa video ASAL
    dict(at=2.0, y=1190, label="pelbagai perisa", kicker="Tahan 30 hari", name=[G(("Pewangi", False)), G(("Poket", True))],
         points=[G(("Menyegarkan · ", False), ("menenangkan", True))]),
    dict(at=5.5, y=690, label="letak mana", kicker="Pelbagai perisa", name=[G(("Pewangi", False)), G(("Poket", True))],
         points=[G(("Poket · kereta · ", False), ("bilik tidur", True))]),
]
