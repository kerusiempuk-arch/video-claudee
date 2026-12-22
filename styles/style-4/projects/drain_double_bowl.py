# Drain Sink Double Bowl (Drive 1A5INPZPZ2zshJE2K6qhyqEeoTGW0hcH0)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.90),
    (3.42, 3.93),    # "okay"
    (7.50, 8.07),    # "haa"
    (13.10, 16.12),  # "haa, ini aku dah…" (ayat tergantung; ambilan lengkap "ini aku dah dapat yang baru")
    (18.20, 18.62),  # "okay"
    (26.25, 26.54),  # "haa"
    (27.66, 28.08),  # "haa"
    (32.62, 33.40),  # "tersumbat, kalau" (ulang: "kalau air tersumbat, kalau tersumbat ke")
    (45.30, 46.30),  # jeda "Berminat dengan … drain sink"
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 35.66
HEAD_Y = 145
LABEL_Y = 46
PHOTO = dict(at=1.5, crop=(0, 1000, 1080, 810))   # seluruh drain (dua mangkuk + tabung jernih)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.10, [("Drain", 0.10, False), ("sink", 0.62, True)]),
    (2.25, [("double", 1.16, False), ("bowl", 1.64, True)]),
    (3.66, [("Sesuai", 2.34, True), ("untuk", 2.82, False)]),
    (4.55, [("singki", 3.68, False), ("yang", 4.40, False)]),
    (5.70, [("double", 4.58, True), ("macam", 5.00, False), ("ni", 5.32, False)]),
    (6.95, [("Ni", 5.78, False), ("rumah", 5.98, False), ("aku", 6.20, False), ("ni", 6.54, False)]),
    (7.70, [("Yang", 6.98, False), ("lama", 7.10, True)]),
    (9.20, [("aku", 7.80, False), ("custom", 8.06, True), ("sendiri", 8.44, False), ("saja", 8.82, False)]),
    (10.72, [("aku", 10.18, False), ("gam", 10.46, True)]),
    (11.72, [("Ini", 10.78, False), ("aku", 11.04, False), ("dah", 11.34, False), ("dapat", 11.50, False)]),
    (12.56, [("yang", 11.74, False), ("baru", 11.98, True), ("dah", 12.36, False)]),
    (13.10, [("Ini", 12.62, False), ("kita", 12.80, False), ("boleh", 12.98, False)]),
    (14.30, [("buka", 13.12, True), ("satu-satu", 13.44, False)]),
    (15.16, [("Ini", 14.38, False), ("kita", 14.60, False), ("boleh", 14.94, False)]),
    (16.38, [("laras", 15.18, True), ("nak", 15.58, False), ("panjang", 15.80, True)]),
    (17.10, [("nak", 16.44, False), ("pendek", 16.64, True)]),
    (18.24, [("ikut", 17.12, False), ("saiz", 17.50, True), ("singki", 17.74, False)]),
    (18.95, [("rumah", 18.26, False), ("kita", 18.48, False)]),
    (19.90, [("Belah", 19.00, False), ("bawah", 19.18, False), ("ni", 19.44, False)]),
    (20.76, [("dia", 19.94, False), ("warna", 20.04, False), ("jernih", 20.30, True)]),
    (21.92, [("Ini", 20.84, False), ("filter", 21.02, True), ("dia", 21.50, False)]),
    (23.45, [("Kalau", 21.98, False), ("air", 22.20, False), ("tersumbat", 22.42, True), ("ke", 23.16, False)]),
    (24.28, [("ataupun", 23.56, False), ("dah", 23.82, False), ("banyak", 24.00, False)]),
    (24.78, [("kelodak", 24.30, True)]),
    (25.70, [("kita", 24.80, False), ("boleh", 24.98, False), ("nampak", 25.14, True)]),
    (26.55, [("kita", 25.72, False), ("boleh", 25.92, False), ("buka", 26.10, True)]),
    (28.10, [("Seterusnya", 26.58, False), ("boleh", 27.20, False), ("cuci", 27.38, True)]),
    (29.64, [("Ini", 28.22, False), ("saluran", 28.54, False), ("utama", 28.98, True), ("dia", 29.48, False)]),
    (31.20, [("ke", 29.68, False), ("paip", 30.22, False), ("air", 30.52, False), ("buang", 30.70, True)]),
]
HOOK = dict(end=5.65, x=410, y=690, kicker="Untuk singki dua mangkuk", title="Drain sink.", title_at=0.30,
            sub=[(G(("Double ", False), ("bowl", True), (".", False)), 1.16),
                 (G(("Sesuai ", False), ("singki double", True), (".", False)), 2.34)])
LABELS = [  # (mula, tamat, teks)
    (5.78, 10.70, "yang lama"),
    (10.78, 14.25, "yang baru"),
    (18.98, 21.90, "belah bawah"),
    (28.22, 31.20, "ke paip buang"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (6.98, 9.20, G(("Custom ", False), ("sendiri", True))),
    (10.10, 10.74, G(("Kena ", False), ("gam", True), (" ✗", False))),
    (11.50, 12.58, G(("Dapat ", False), ("baru.", True))),
    (12.98, 14.25, G(("Buka ", False), ("satu-satu", True), (" ✓", False))),
    (19.94, 21.92, G(("Warna ", False), ("jernih.", True))),
    (21.98, 23.52, G(("Air ", False), ("tersumbat?", True))),
    (23.56, 24.78, G(("Banyak ", False), ("kelodak?", True))),
    (24.98, 25.88, G(("Boleh ", False), ("nampak", True), (" ✓", False))),
    (25.92, 27.16, G(("Boleh ", False), ("buka", True), (" ✓", False))),
    (27.20, 28.18, G(("Boleh ", False), ("cuci", True), (" ✓", False))),
    (28.54, 31.20, G(("Saluran ", False), ("utama.", True))),
]
PANELS = [
    dict(start=14.34, end=18.95, label="ikut singki", title=("Boleh", "laras."),
         items=[(15.80, "01", "Nak panjang"), (16.64, "02", "Nak pendek"), (17.50, "03", G(("Ikut ", False), ("saiz singki", True)))]),
]
CTA = dict(at=31.26, y=1150, kicker="BOLEH LARAS", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
           desc=G(("Tabung jernih. ", False), ("Boleh buka & cuci", True), (".", False)),
           button="Tekan beg kuning", button_at=32.40,
           photo_y=110, photo_right=690)   # muka di kanan → gambar produk di dinding kiri atas
COVERS = [  # at = masa ASAL; produk y 870–1370 → teks diturunkan
    dict(at=48.0, y=1270, label="singki dua mangkuk", kicker="Boleh laras", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
         points=[]),
    dict(at=36.0, y=1230, label="tabung jernih", kicker="Boleh buka & cuci", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
         points=[]),
]
