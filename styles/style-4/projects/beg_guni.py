# Beg Guni besar lutsinar (Drive 1-4YtvKssB7akt0Z4zzUkk75GH52M2z33)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.48),    # "ha"
    (4.74, 5.48),    # "okay"
    (7.86, 8.66),    # "okay"
    (13.05, 14.42),  # senyap + "okay"
    (21.00, 22.96),  # "ha" + "nak pergi" (owner minta buang)
    (27.88, 28.62),  # "okay" ("warna" mula 28.70)
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 32.06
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
    (17.84, [("Nak", 16.90, False), ("balik", 17.02, False), ("kampung,", 17.34, True)]),
    (18.82, [("nak", 17.84, False), ("pergi", 18.02, False), ("travel,", 18.26, True)]),
    (19.87, [("satu", 19.00, False), ("family,", 19.16, True)]),
    (20.66, [("sangat", 19.92, False), ("senang", 20.20, True)]),
    (21.58, [("menggunakan", 20.64, False), ("beg", 21.14, False), ("ni.", 21.38, False)]),
    (22.32, [("Warna", 21.60, False), ("dia", 21.90, False), ("pun", 22.16, False)]),
    (23.32, [("cerah", 22.32, True), ("macam", 22.78, False), ("ni.", 23.06, False)]),
    (24.66, [("Dengan", 23.38, False), ("zip", 23.94, True), ("dia", 24.32, False), ("pun", 24.54, False)]),
    (26.10, [("sangat", 24.68, False), ("berkualiti,", 24.96, True)]),
    (27.22, [("susah", 26.14, False), ("nak", 26.52, False), ("rosak.", 26.70, True)]),
]
HOOK = dict(end=4.30, x=40, y=110, kicker="Kita tengok", title="Beg Guni.", title_at=0.0,
            sub=[(G(("Saiz ", False), ("besar", True), (",", False)), 0.68),
                 (G(("warna ", False), ("lutsinar", True), (".", False)), 3.36)])
LABELS = [  # (mula, tamat, teks)
    (4.40, 10.60, "bukaan zip"),
    (10.82, 16.80, "letak barang"),
    (16.90, 21.58, "sesuai untuk"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.40, 6.70, G(("Bukaan ", False), ("zip", True))),
    (6.72, 10.60, G(("Sampai ", False), ("bawah.", True))),
    (10.82, 16.80, G(("Lagi ", False), ("senang.", True))),
    (16.90, 17.82, G(("Balik ", False), ("kampung", True), (" ✓", False))),
    (17.84, 18.96, G(("Pergi ", False), ("travel", True), (" ✓", False))),
    (19.00, 21.58, G(("Satu ", False), ("family", True), (" ✓", False))),
]
PANELS = [
    dict(start=21.60, end=27.22, label="kualiti", title=("Sangat", "berkualiti."),
         items=[(22.32, "01", G(("Warna ", False), ("cerah", True))),
                (23.94, "02", G(("Zip ", False), ("berkualiti", True))),
                (26.14, "03", G(("Susah ", False), ("rosak", True)))]),
]
CTA = dict(at=27.22, y=1150, kicker="SAIZ BESAR", name=[G(("Beg", False)), G(("Guni", True))],
           desc=G(("Lutsinar. ", False), ("Zip sampai bawah", True), (".", False)),
           button="Tekan beg kuning", button_at=29.12)
COVERS = [  # at = masa ASAL
    dict(at=2.0, label="saiz besar", kicker="Warna lutsinar", name=[G(("Beg", False)), G(("Guni", True))],
         points=[G(("Zip ", False), ("sampai bawah", True)), G(("Susah ", False), ("rosak", True))]),
    dict(at=20.0, label="beg guni", kicker="Balik kampung, travel", name=[G(("Beg", False)), G(("Guni", True))],
         points=[G(("Bukaan ", False), ("besar", True))]),
]
