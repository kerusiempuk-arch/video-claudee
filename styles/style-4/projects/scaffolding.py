# Scaffolding / staging (Drive 12y9SeyfVTCNGWE0e0B1WzEJQ_z7uiyQ6)
# DILULUSKAN & dirender akhir (final.mp4 + cover.png + cover2.png)
# Label jenama pada baldi cat dikaburkan dahulu → raw_blur.mp4 jadi RAW build.py & cover.py:
#   blur_label.py raw.mp4 raw_blur.mp4 chk.jpg --scene 33.0,34.9,34.23:200,1420,330,330:165,1812,600,220 \
#     --scene 41.45,99,42.5:285,1440,300,130:280,1600,310,270 --fix 41.64,41.74:200,1700,420,330
REMOVE = [
    (0.00, 14.36),   # arahan kepada jurukamera ("dekat… fokus") + "nah"
    (21.05, 21.72),  # "okey"
    (26.85, 27.68),  # bunyi pendek
    (38.20, 39.36),  # "okay"
]
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.68
HEAD_Y = 560           # bawah dagu, atas papan scaffolding
LABEL_Y = 46
PHOTO = dict(at=6.0, crop=(0, 480, 1080, 820))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.24, [("Scaffolding", 0.00, True), ("ataupun", 0.86, False)]),
    (2.10, [("staging", 1.28, True)]),
    (2.84, [("Aku", 2.16, False), ("guna", 2.22, False), ("ini", 2.56, False)]),
    (3.58, [("untuk", 2.86, False), ("buat", 3.20, False), ("kerja", 3.34, False)]),
    (4.76, [("tempat", 3.60, True), ("tinggi", 3.86, True), ("rumah", 4.20, False), ("aku", 4.48, False)]),
    (5.52, [("Aku", 4.84, False), ("baru", 5.06, False), ("lepas", 5.30, False)]),
    (6.40, [("mengecat", 5.54, True), ("rumah", 5.90, True)]),
    (7.72, [("Boleh", 6.60, False), ("nak", 6.76, False), ("lipat", 6.94, True)]),
    (9.55, [("Dia", 7.88, False), ("sangat", 8.18, False), ("ringan", 8.58, True), ("sahaja", 9.02, False)]),
    (10.66, [("Angkat", 9.76, False), ("tengok", 10.12, False)]),
    (12.46, [("Dia", 10.78, False), ("ada", 11.08, False), ("support", 11.86, True)]),
    (14.60, [("ataupun", 12.66, False), ("besi", 13.46, True), ("penyokong", 13.72, True)]),
    (15.34, [("Ada", 14.72, False), ("dawai", 14.86, True)]),
    (16.90, [("supaya", 15.36, False), ("lagi", 15.80, False), ("stabil", 16.04, True)]),
    (18.70, [("Ketinggian", 17.04, True), ("boleh", 17.80, False), ("laras", 18.24, True)]),
    (19.95, [("Nak", 18.76, False), ("tinggi,", 18.86, True), ("nak", 19.22, False), ("rendah", 19.38, True)]),
    (20.70, [("Heavy", 20.04, True), ("duty", 20.30, True)]),
]
HOOK = dict(end=3.50, x=40, y=470, kicker="Scaffolding", title="Staging.", title_at=0.30,
            sub=[(G(("Untuk ", False), ("kerja rumah", True), (".", False)), 2.22)])
LABELS = [  # (mula, tamat, teks)
    (3.60, 6.45, "kegunaan"),
    (6.60, 10.60, "kelebihan"),
    (17.04, 19.95, "ketinggian"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.60, 5.00, G(("Tempat ", False), ("tinggi", True), (" ✓", False))),
    (5.54, 6.55, G(("Mengecat", True), (" ✓", False))),
    (6.94, 8.10, G(("Boleh ", False), ("lipat.", True))),
    (8.58, 10.60, G(("Sangat ", False), ("ringan.", True))),
    (17.60, 19.95, G(("Boleh ", False), ("laras.", True))),
    (20.04, 20.76, G(("Heavy ", False), ("duty.", True))),
]
PANELS = [
    dict(start=10.76, end=16.95, label="binaan", title=("Lagi", "stabil."),
         items=[(11.86, "01", G(("Ada ", False), ("support", True))), (13.46, "02", "Besi penyokong"),
                (14.86, "03", G(("Ada ", False), ("dawai", True)))]),
]
CTA = dict(at=20.82, y=1150, kicker="KERJA TEMPAT TINGGI", name=[G(("Scaffolding", False)), G(("Staging", True))],
           desc=G(("Ringan, boleh lipat, ", False), ("boleh laras", True), (".", False)),
           button="Tekan beg kuning", button_at=21.30, photo_y=1130)
COVERS = [  # at = masa video ASAL
    dict(at=12.5, label="boleh lipat", kicker="Kerja tempat tinggi", name=[G(("Scaffolding", False)), G(("Staging", True))],
         points=[G(("Ringan & ", False), ("boleh laras", True))]),
    dict(at=28.5, label="lagi stabil", kicker="Ada besi penyokong", name=[G(("Scaffolding", False)), G(("Staging", True))],
         points=[G(("Boleh laras ", False), ("tinggi rendah", True))]),
]
