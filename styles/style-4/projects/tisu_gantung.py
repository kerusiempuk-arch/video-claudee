# Tisu Gantung (Drive 1Ye7ACM-m0bfKi85Idn1w9vVRk180MUbB)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (7.85, 8.42),    # "okay"
    (12.36, 12.86),  # bunyi pendek
    (22.48, 23.36),  # "okay" sebelum "berminat"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.04
HEAD_Y = 720          # berdiri, kepala dekat atas → tajuk di dada, atas produk
LABEL_Y = 46
CAPTION_Y = 1640      # bawah produk
PHOTO = dict(at=26.5, crop=(0, 920, 1080, 740))
G = lambda *p: list(p)
CAPTIONS = [
    (1.10, [("Tisu", 0.00, False), ("gantung", 0.44, True)]),
    (1.94, [("Satu", 1.14, False), ("pek", 1.60, False)]),
    (3.20, [("1,500", 1.94, True), ("pieces", 2.50, False)]),
    (4.12, [("Ini", 3.30, False), ("aku", 3.78, False)]),
    (5.60, [("dapatkan", 4.12, False), ("satu", 4.58, False), ("kotak", 4.82, True), ("terus", 5.14, False)]),
    (6.45, [("6", 5.72, True), ("pek", 6.00, True)]),
    (7.22, [("Sangat", 6.54, False), ("banyak", 6.82, True)]),
    (8.50, [("Kalau", 7.28, False), ("tisu", 7.46, False), ("biasa", 7.78, True)]),
    (9.16, [("satu", 8.62, False), ("pek", 8.76, False)]),
    (10.30, [("1,000", 9.18, True), ("pieces", 9.42, False), ("saja", 9.70, False)]),
    (11.26, [("Dengan", 10.46, False), ("harga", 10.72, False)]),
    (12.55, [("yang", 11.28, False), ("sangat", 11.46, False), ("murah", 11.78, True), ("ni", 12.14, False)]),
    (14.40, [("memang", 12.70, False), ("sangat-sangat", 12.98, False), ("berbaloi", 13.58, True)]),
    (15.54, [("Nak", 14.40, False), ("lap", 14.86, False), ("muka", 15.06, True)]),
    (16.24, [("nak", 15.58, False), ("lap", 15.72, False), ("tangan", 15.86, True)]),
    (17.25, [("nak", 16.28, False), ("lap", 16.44, False), ("meja", 16.58, True)]),
    (18.10, [("Semua", 17.28, False), ("boleh", 17.48, True)]),
]
HOOK = dict(end=3.25, x=40, y=700, kicker="Satu kotak 6 pek", title="Tisu gantung.", title_at=0.20,
            sub=[(G(("Satu pek ", False), ("1,500 pieces", True), (".", False)), 1.94)])
LABELS = [
    (3.30, 7.22, "satu kotak"),
    (7.28, 10.35, "tisu biasa"),
    (14.40, 18.15, "boleh lap"),
]
HEADLINES = [
    (4.58, 5.68, G(("Satu ", False), ("kotak", True))),
    (5.72, 6.50, G(("6 ", False), ("pek.", True))),
    (6.54, 7.24, G(("Sangat ", False), ("banyak.", True))),
    (7.46, 9.14, G(("Tisu ", False), ("biasa?", True))),
    (9.18, 10.35, G(("1,000", True), (" saja ✗", False))),
    (14.86, 15.55, G(("Lap ", False), ("muka", True), (" ✓", False))),
    (15.58, 16.25, G(("Lap ", False), ("tangan", True), (" ✓", False))),
    (16.28, 17.24, G(("Lap ", False), ("meja", True), (" ✓", False))),
    (17.28, 18.20, G(("Semua ", False), ("boleh.", True))),
]
PANELS = [
    dict(start=10.42, end=14.32, label="tisu gantung", title=("Sangat", "berbaloi."),
         items=[(10.90, "01", G(("Harga ", False), ("murah", True))),
                (11.80, "02", G(("Satu pek ", False), ("1,500 pieces", True))),
                (12.98, "03", G(("Satu kotak ", False), ("6 pek", True)))]),
]
CTA = dict(at=18.24, y=1150, kicker="SANGAT BERBALOI", name=[G(("Tisu", False)), G(("Gantung", True))],
           desc=G(("Satu kotak 6 pek. ", False), ("1,500 pieces", True), (" sepek.", False)),
           button="Tekan beg kuning", button_at=18.80)
COVERS = [  # at = masa video ASAL
    dict(at=19.5, y=1180, label="satu kotak 6 pek", kicker="Sangat berbaloi", name=[G(("Tisu", False)), G(("Gantung", True))],
         points=[G(("Satu pek ", False), ("1,500 pieces", True))]),
    dict(at=1.6, y=1180, label="boleh lap", kicker="Harga murah", name=[G(("Tisu", False)), G(("Gantung", True))],
         points=[G(("Muka · tangan · ", False), ("meja", True))]),
]
