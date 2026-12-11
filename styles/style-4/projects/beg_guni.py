# Beg Guni besar lutsinar (Drive 1-4YtvKssB7akt0Z4zzUkk75GH52M2z33)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.48),    # "ha"
    (4.74, 5.48),    # "okay"
    (7.86, 8.66),    # "okay"
    (13.05, 14.42),  # senyap + "okay"
    (21.00, 21.88),  # "ha"
    (27.88, 28.62),  # "okay" ("warna" mula 28.70)
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 33.14
HEAD_Y = 165
LABEL_Y = 46
PHOTO = dict(at=2.0, crop=(0, 930, 1080, 810))   # beg dibentang penuh (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.66, [("Kita", 0.00, False), ("tengok", 0.14, False), ("beg", 0.42, False)]),
    (1.70, [("saiz", 0.68, False), ("besar.", 1.12, True)]),
    (2.50, [("Ini", 1.80, False), ("adalah", 2.00, False)]),
    (3.32, [("beg", 2.52, False), ("guni,", 2.76, True)]),
    (4.30, [("warna", 3.36, False), ("lutsinar.", 3.66, True)]),
    (5.00, [("Zip", 4.40, True), ("dia,", 4.72, False)]),
    (6.66, [("tengok", 5.18, False), ("bukaan", 5.54, False), ("zip", 5.96, True), ("dia.", 6.24, False)]),
    (8.25, [("Bukaan", 6.72, False), ("dia", 7.18, False), ("habis", 7.62, True)]),
    (9.22, [("sampai", 8.30, False), ("ke", 8.64, False), ("bawah.", 8.82, True)]),
    (10.60, [("Sini", 9.26, False), ("pun", 9.56, False), ("sama", 9.84, False), ("juga.", 10.22, False)]),
    (12.20, [("Kita", 10.82, False), ("buka,", 11.00, False), ("jadinya", 11.58, False)]),
    (13.70, [("nak", 12.22, False), ("letak", 12.78, False), ("barang,", 13.10, True)]),
    (14.80, [("bukaan", 13.72, False), ("macam", 14.30, False), ("ni", 14.54, False)]),
    (15.62, [("lagi", 14.78, False), ("senang,", 15.10, True)]),
    (16.80, [("lagi", 15.66, False), ("memudahkan.", 15.90, True)]),
    (17.88, [("Nak", 17.06, False), ("pergi,", 17.20, False)]),
    (18.92, [("nak", 17.92, False), ("balik", 18.10, False), ("kampung,", 18.42, True)]),
    (19.90, [("nak", 18.92, False), ("pergi", 19.10, False), ("travel,", 19.34, True)]),
    (20.95, [("satu", 20.08, False), ("family,", 20.24, True)]),
    (21.74, [("sangat", 21.00, False), ("senang", 21.28, True)]),
    (22.66, [("menggunakan", 21.72, False), ("beg", 22.22, False), ("ni.", 22.46, False)]),
    (23.40, [("Warna", 22.68, False), ("dia", 22.98, False), ("pun", 23.24, False)]),
    (24.40, [("cerah", 23.40, True), ("macam", 23.86, False), ("ni.", 24.14, False)]),
    (25.74, [("Dengan", 24.46, False), ("zip", 25.02, True), ("dia", 25.40, False), ("pun", 25.62, False)]),
    (27.18, [("sangat", 25.76, False), ("berkualiti,", 26.04, True)]),
    (28.30, [("susah", 27.22, False), ("nak", 27.60, False), ("rosak.", 27.78, True)]),
]
HOOK = dict(end=4.30, x=40, y=110, kicker="Kita tengok", title="Beg Guni.", title_at=0.0,
            sub=[(G(("Saiz ", False), ("besar", True), (",", False)), 0.68),
                 (G(("warna ", False), ("lutsinar", True), (".", False)), 3.36)])
LABELS = [  # (mula, tamat, teks)
    (4.40, 10.60, "bukaan zip"),
    (10.82, 16.80, "letak barang"),
    (17.06, 22.66, "sesuai untuk"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.40, 6.70, G(("Bukaan ", False), ("zip", True))),
    (6.72, 10.60, G(("Sampai ", False), ("bawah.", True))),
    (10.82, 16.80, G(("Lagi ", False), ("senang.", True))),
    (17.06, 18.90, G(("Balik ", False), ("kampung", True), (" ✓", False))),
    (18.92, 20.04, G(("Pergi ", False), ("travel", True), (" ✓", False))),
    (20.08, 22.66, G(("Satu ", False), ("family", True), (" ✓", False))),
]
PANELS = [
    dict(start=22.68, end=28.30, label="kualiti", title=("Sangat", "berkualiti."),
         items=[(23.40, "01", G(("Warna ", False), ("cerah", True))),
                (25.02, "02", G(("Zip ", False), ("berkualiti", True))),
                (27.22, "03", G(("Susah ", False), ("rosak", True)))]),
]
CTA = dict(at=28.30, y=1150, kicker="SAIZ BESAR", name=[G(("Beg", False)), G(("Guni", True))],
           desc=G(("Lutsinar. ", False), ("Zip sampai bawah", True), (".", False)),
           button="Tekan beg kuning", button_at=30.20)
COVERS = [  # at = masa ASAL
    dict(at=2.0, label="saiz besar", kicker="Warna lutsinar", name=[G(("Beg", False)), G(("Guni", True))],
         points=[G(("Zip ", False), ("sampai bawah", True)), G(("Susah ", False), ("rosak", True))]),
    dict(at=20.0, label="beg guni", kicker="Balik kampung, travel", name=[G(("Beg", False)), G(("Guni", True))],
         points=[G(("Bukaan ", False), ("besar", True))]),
]
