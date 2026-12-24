# Kasut sekolah Abaro (Drive 1lY8qspzEbAPHEKETU9YQQc7QkA0s23Zi)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (21.76, 22.44),  # "okay" sebelum "bahagian dalam"
    (26.50, 26.83),  # "okay" sebelum "berminat"
]
SRC_END = 31.10
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.6
PUNCH_Y = 0.5
# tiada muka: kasut keluar frame + orang lalu pada 30.2 → gambar CTA guna semula babak pembuka (audio kekal)
VIDEO_AT = {28.04: 0.30}

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 27.99
HEAD_Y = 165          # tiada muka, kasut dari y ~600 → tajuk di atas
LABEL_Y = 46
CAPTION_Y = 1640      # bawah kasut
SHADE = True          # dinding cerah + rumput di belakang teks
PHOTO = dict(at=29.55, crop=(0, 890, 1080, 960))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (1.80, [("Kasut", 0.15, False), ("sekolah", 0.60, True), ("Abaro", 1.20, True)]),
    (3.38, [("aku", 1.88, False), ("dapatkan", 2.64, False)]),
    (4.12, [("untuk", 3.40, False), ("anak", 3.68, True), ("aku", 3.92, False)]),
    (5.80, [("pakai", 4.14, False), ("untuk", 4.50, False), ("sekolah", 4.76, True), ("nanti", 5.18, False)]),
    (7.55, [("Yang", 5.86, False), ("spesialnya", 6.24, False), ("kasut", 6.82, False), ("ni", 7.24, False)]),
    (8.62, [("kena", 7.82, False), ("air", 8.24, True)]),
    (10.05, [("terpercik", 8.70, True), ("apa", 9.36, False), ("semua", 9.52, False)]),
    (11.34, [("kaki", 10.16, False), ("kita", 10.46, False), ("belah", 10.70, False), ("dalam", 10.94, False)]),
    (12.30, [("dia", 11.38, False), ("tak", 11.56, True), ("basah", 11.72, True)]),
    (13.64, [("Dia", 12.40, False), ("water", 12.54, True), ("resistant", 12.80, True)]),
    (15.32, [("Tapak", 13.72, False), ("pun", 14.18, False), ("dia", 14.40, False), ("bergrip", 14.72, True)]),
    (16.45, [("anti-slip", 15.40, True)]),
    (17.82, [("Pijak", 16.62, False), ("ke", 16.96, False), ("atas", 17.18, False), ("lantai", 17.38, False)]),
    (19.12, [("ke", 17.86, False), ("atas", 18.00, False), ("minyak", 18.20, True), ("basah", 18.58, True)]),
    (20.30, [("dia", 19.18, False), ("tak", 19.34, True), ("licin", 19.50, True)]),
    (21.10, [("Bahagian", 20.38, False), ("dalam", 20.68, False)]),
    (22.66, [("ada", 21.10, False), ("span", 21.50, True), ("tebal", 21.96, True)]),
    (24.14, [("pakai", 22.72, False), ("sangat", 23.22, False), ("selesa", 23.58, True)]),
]
HOOK = dict(end=5.60, x=40, y=60, kicker="Kasut sekolah", title="Abaro.", title_at=1.15,
            sub=[(G(("Untuk ", False), ("anak", True)), 3.40),
                 (G(("pakai ke ", False), ("sekolah.", True)), 4.14)])
LABELS = [
    (5.86, 13.64, "spesialnya"),
    (13.72, 16.50, "tapak kasut"),
    (20.38, 24.10, "bahagian dalam"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (7.82, 8.66, G(("Kena ", False), ("air?", True))),
    (8.70, 10.10, G(("Terpercik", True), ("?", False))),
    (10.16, 12.34, G(("Kaki ", False), ("tak basah", True), (" ✓", False))),
    (12.40, 13.64, G(("Water ", False), ("resistant.", True))),
    (14.40, 15.30, G(("Tapak ", False), ("bergrip.", True))),
    (15.36, 16.50, G(("Anti-slip", True), (" ✓", False))),
    (20.68, 22.66, G(("Span ", False), ("tebal", True), (" ✓", False))),
    (22.72, 24.10, G(("Sangat ", False), ("selesa.", True))),
]
PANELS = [
    dict(start=16.56, end=20.34, label="tapak anti-slip", title=("Memang", "tak licin."),
         items=[(17.18, "01", G(("Atas ", False), ("lantai", True))),
                (18.20, "02", G(("Atas ", False), ("minyak", True))),
                (18.62, "03", G(("Tempat ", False), ("basah", True)))]),
]
CTA = dict(at=24.16, y=1200, kicker="WATER RESISTANT", name=[G(("Kasut Sekolah", False)), G(("Abaro", True))],
           desc=G(("Anti-slip. ", False), ("Span tebal", True), (", selesa.", False)),
           button="Tekan beg kuning", button_at=24.75, photo_y=90)
COVERS = [  # at = masa ASAL
    dict(at=0.10, y=1210, label="kasut sekolah", kicker="Water resistant", name=[G(("Kasut", False)), G(("Abaro", True))],
         points=[G(("Kaki ", False), ("tak basah", True)), G(("Span tebal, ", False), ("selesa", True))]),
    dict(at=19.0, y=1210, label="tapak anti-slip", kicker="Tak licin", name=[G(("Kasut", False)), G(("Abaro", True))],
         points=[G(("Atas minyak ", False), ("basah", True))]),
]
