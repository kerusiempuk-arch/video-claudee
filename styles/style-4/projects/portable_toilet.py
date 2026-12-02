# Portable Toilet (Drive 1Nd8lAOy7ROXD45c-d0gFwQBh-sthx6Ps)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.95, 3.68),    # "Haa"
    (6.40, 6.92),    # "Okay"
    (10.40, 10.98),  # "Haa"
    (16.80, 18.62),  # "ataupun ibu dalam," (ulang; simpan "ataupun ibu mengandung")
    (20.00, 20.28),  # "Haa"
    (22.80, 23.70),  # "Kalau tak," (gagap)
    (27.00, 27.30),  # "okay"
    (37.70, 44.30),  # CTA ambilan pertama → simpan yang terakhir
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 33.58
HEAD_Y = 640           # kepala di bahagian atas frame semasa duduk → tajuk di dada
LABEL_Y = 46
PHOTO = dict(at=46.0, crop=(420, 760, 660, 500))   # tandas penuh dipegang (kad panel + CTA)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.95, [("Nak", 0.00, False), ("guna", 0.30, False)]),
    (2.40, [("duduk", 1.18, True), ("saja", 1.40, False), ("macam", 1.70, False), ("ni", 2.00, False)]),
    (3.20, [("Ini", 2.56, False), ("adalah", 2.76, False)]),
    (4.80, [("mobile", 3.20, False), ("portable", 3.74, True), ("toilet", 4.16, True)]),
    (5.90, [("Sesuai", 5.00, False), ("untuk", 5.12, False), ("orang", 5.44, False)]),
    (6.95, [("yang", 5.68, False), ("susah", 5.90, False), ("nak", 6.22, False), ("bergerak", 6.40, True)]),
    (8.00, [("Orang", 6.98, False), ("keuzuran", 7.22, True)]),
    (9.30, [("seperti", 8.04, False), ("orang", 8.20, False), ("sakit", 8.48, False), ("lutut", 8.82, True)]),
    (10.60, [("ke", 9.32, False), ("orang", 9.66, False), ("tua", 10.00, True)]),
    (12.95, [("Ibu", 11.52, False), ("yang", 11.68, False), ("baru", 11.78, False), ("lepas", 11.96, False), ("bersalin", 12.24, True)]),
    (14.30, [("ataupun", 13.02, False), ("ibu", 13.42, False), ("mengandung", 13.64, True)]),
    (15.50, [("Dalam", 14.34, False), ("ni", 14.64, False), ("dia", 14.78, False), ("ada", 14.92, False), ("baldi", 15.06, True)]),
    (16.50, [("Kita", 15.56, False), ("boleh", 15.78, False), ("buka", 16.00, True)]),
    (17.50, [("Kalau", 16.56, False), ("tak", 16.74, False), ("nak", 16.90, False), ("guna", 17.06, False)]),
    (18.40, [("kita", 17.54, False), ("boleh", 17.70, False), ("buka", 17.88, True)]),
    (19.70, [("Kalau", 18.50, False), ("nak", 18.66, False), ("guna", 18.86, False)]),
    (20.80, [("penutup", 19.78, True), ("dia", 20.10, False)]),
    (22.70, [("kita", 20.92, False), ("buka", 21.02, False), ("dan", 21.48, False), ("pastikan", 22.18, False)]),
    (24.45, [("kita", 22.80, False), ("sarung", 23.50, False), ("plastik", 23.82, True), ("dulu", 24.22, False)]),
    (25.70, [("dalam", 24.48, False), ("baldi", 24.84, False), ("ni", 25.40, False)]),
    (27.20, [("supaya", 25.72, False), ("senang", 26.10, False), ("nak", 26.36, False), ("cuci", 26.54, True)]),
    (28.45, [("Harga", 27.38, False), ("memang", 28.18, False)]),
    (29.85, [("sangat-sangat", 28.46, False), ("murah", 29.54, True)]),
]
HOOK = dict(end=4.90, x=40, y=880, kicker="Tandas mudah alih", title="Portable.", title_at=0.30,
            sub=[(G(("Duduk ", False), ("saja", True), (".", False)), 1.18),
                 (G(("Mobile ", False), ("toilet", True), (".", False)), 3.20)])
LABELS = [  # (mula, tamat, teks)
    (5.00, 14.30, "sesuai untuk"),
    (20.92, 27.30, "cara guna"),
    (27.38, 29.90, "harga"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.90, 6.98, G(("Susah ", False), ("bergerak", True), (" ✓", False))),
    (6.98, 8.04, G(("Orang ", False), ("uzur", True), (" ✓", False))),
    (8.04, 9.66, G(("Sakit ", False), ("lutut", True), (" ✓", False))),
    (9.66, 11.52, G(("Orang ", False), ("tua", True), (" ✓", False))),
    (11.52, 13.02, G(("Lepas ", False), ("bersalin", True), (" ✓", False))),
    (13.02, 14.30, G(("Ibu ", False), ("mengandung", True), (" ✓", False))),
    (22.80, 26.10, G(("Sarung ", False), ("plastik", True), (" ✓", False))),
    (26.10, 27.38, G(("Senang ", False), ("cuci.", True))),
    (28.18, 29.90, G(("Sangat ", False), ("murah.", True))),
]
PANELS = [
    dict(start=14.34, end=20.90, label="dalam ni", title=("Ada", "baldi."),
         items=[(15.06, "01", G(("Baldi ", False), ("dalam", True))), (15.78, "02", "Boleh buka"),
                (19.78, "03", G(("Ada ", False), ("penutup", True)))]),
]
CTA = dict(at=29.90, y=1150, kicker="TANDAS MUDAH ALIH", name=[G(("Portable", False)), G(("Toilet", True))],
           desc=G(("Tahan ", False), ("150 kg", True), (" · ada baldi · senang cuci.", False)),
           button="Tekan beg kuning", button_at=30.60)
COVERS = [  # at = masa video ASAL
    dict(at=46.0, label="tandas mudah alih", kicker="Sesuai untuk orang uzur", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Tahan ", False), ("150 kg", True)), G(("Senang ", False), ("cuci", True))]),
    dict(at=5.0, label="duduk saja", kicker="Tandas mudah alih", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Harga ", False), ("murah", True))]),
]
