# Scaffolding / staging lipat (Drive 1-JkeOSO95KigkZXdCg1NuYwsGBlIXmgn)
# DILULUSKAN & dirender akhir (hantar.mp4 + cover.png + cover2.png)
# Skrip kabur: scaffolding_lipat_assets/ (blur_brand.py → lid.py → apply.py, dijalankan dalam folder yang ada raw.mp4)
# Label baldi cat + logo seluar dikaburkan setiap frame (raw_blur.mp4), kemudian cerahkan lembut (curves 0.1/0.125 0.3/0.35 0.6/0.63, saturation 1.08) → raw_b.mp4 = RAW build & cover
REMOVE = [
    (0.00, 0.26),    # sebelum "Scaffolding"
    (2.24, 3.03),    # "okey, aa" selepas "staging"
    (13.62, 14.08),  # "aa" sebelum "ringan"
    (17.22, 17.86),  # bunyi angkat
    (24.08, 25.02),  # "aa"
    (26.30, 26.545), # "aa" sebelum "senang"
    (31.32, 31.84),  # "haa" sebelum "ni"
    (33.18, 34.33),  # jeda + "ni" tergantung
    (34.69, 35.37),  # "penyo–" (gagap) → "penyokong"
    (37.36, 38.33),  # "okey"
    (42.52, 42.97),  # jeda + klik antara "dengan" dan "scaffolding"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.8
PUNCH_Y = 0.25
BRIGHTEN = None        # dah dicerahkan dalam raw_b.mp4

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 37.72
HEAD_Y = 1180          # dinding kosong bawah papan scaffolding (orang berdiri di kanan)
LABEL_Y = 46
CAPTION_PILL = True    # dinding kelabu cerah di belakang kapsyen
TXT_SHADOW = "0 0 4px rgba(0,0,0,1), 0 0 14px rgba(0,0,0,.95), 0 2px 26px rgba(0,0,0,.85)"
PHOTO = dict(file="assets/products/scaffolding/p6_produk.jpg")
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.98, [("Scaffolding", 0.36, True)]),
    (2.00, [("ataupun", 0.98, False), ("staging", 1.46, True)]),
    (3.10, [("Nak", 2.06, False), ("mengecat", 2.20, True), ("rumah", 2.60, True)]),
    (4.30, [("nak", 3.30, False), ("ikat", 3.42, True), ("bata", 3.66, True)]),
    (5.76, [("nak", 4.44, False), ("pasang", 4.58, True), ("atap", 5.42, True)]),
    (7.02, [("ke,", 5.76, False), ("atas", 6.00, False), ("bumbung", 6.22, True), ("ke,", 6.74, False)]),
    (7.80, [("apa-apa", 7.04, False)]),
    (8.66, [("tempat", 7.90, False), ("kerja,", 8.22, False)]),
    (9.76, [("untuk", 8.68, False), ("kerja", 8.94, False), ("tinggi", 9.24, True)]),
    (10.70, [("nak", 9.80, False), ("pasang", 9.94, True), ("lampu", 10.18, True)]),
    (11.40, [("ke", 10.70, False), ("apa-apa", 10.82, False), ("semua,", 10.98, False)]),
    (12.40, [("sangat", 11.52, False), ("sesuai", 11.72, True)]),
    (13.18, [("Ringan", 12.44, True), ("sahaja", 12.84, False)]),
    (14.24, [("Tengok", 13.28, False), ("satu", 13.56, True), ("tangan", 13.86, True)]),
    (15.55, [("sahaja", 14.24, False), ("boleh", 14.54, False), ("angkat", 14.82, True)]),
    (16.85, [("Lepas tu", 15.70, False), ("yang", 15.88, False), ("spesial lagi", 16.04, True)]),
    (18.40, [("kita boleh", 17.08, False), ("lipat", 17.50, True), ("benda ni", 17.94, False)]),
    (19.80, [("Nak", 18.50, False), ("lepas", 18.66, False), ("guna,", 19.04, False)]),
    (20.66, [("nak", 19.84, False), ("simpan,", 19.98, True)]),
    (21.50, [("boleh", 20.68, False), ("lipat", 20.88, True)]),
    (22.80, [("Dengan dia", 21.54, False), ("ringan", 21.92, True), ("macam ni,", 22.28, False)]),
    (23.62, [("senang", 22.82, True), ("kita", 23.22, False), ("nak", 23.42, False)]),
    (24.94, [("alih", 23.62, True), ("ke mana-mana", 24.02, False), ("tempat", 24.52, False)]),
    (26.04, [("untuk kita", 24.94, False), ("nak buat", 25.40, False), ("kerja", 25.66, False)]),
    (27.44, [("Contoh", 26.08, False), ("nak buat kerja", 26.44, False), ("mengecat", 26.92, True)]),
    (28.80, [("ni dia ada", 27.46, False), ("support", 27.98, True), ("dia,", 28.44, False)]),
    (30.14, [("besi", 28.80, True), ("penyokong", 29.26, True), ("dia", 29.76, False)]),
    (31.06, [("dan juga", 30.14, False), ("dawai", 30.64, True)]),
    (32.60, [("Boleh", 31.06, False), ("laras", 31.46, True), ("ketinggian", 31.92, True)]),
    (33.50, [("Nak", 32.72, False), ("tinggi,", 32.88, True)]),
    (34.14, [("nak", 33.56, False), ("rendah", 33.64, True)]),
]
HOOK = dict(end=2.10, x=40, y=1060, kicker="Kerja tempat tinggi", title="Scaffolding.", title_at=0.30,
            sub=[(G(("ataupun ", False), ("staging", True), (".", False)), 1.20)])
LABELS = [  # (mula, tamat, teks)
    (2.20, 12.38, "kegunaan"),
    (12.50, 13.50, "kelebihan"),
    (13.60, 15.60, "satu tangan"),
    (17.10, 21.45, "boleh lipat"),
    (22.82, 25.95, "senang alih"),
    (32.68, 34.12, "ketinggian"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.20, 3.22, G(("Mengecat ", False), ("rumah", True), (" ✓", False))),
    (3.32, 4.36, G(("Ikat ", False), ("bata", True), (" ✓", False))),
    (4.50, 7.75, G(("Pasang ", False), ("atap", True), (" ✓", False))),
    (8.70, 9.72, G(("Kerja ", False), ("tinggi", True), (" ✓", False))),
    (9.86, 11.35, G(("Pasang ", False), ("lampu", True), (" ✓", False))),
    (11.52, 12.38, G(("Sangat ", False), ("sesuai.", True))),
    (12.48, 13.48, G(("Ringan ", False), ("sahaja.", True))),
    (17.30, 19.70, G(("Boleh ", False), ("lipat.", True))),
    (19.88, 21.45, G(("Senang ", False), ("simpan.", True))),
    (22.82, 25.95, G(("Senang ", False), ("alih.", True))),
    (32.72, 34.12, G(("Tinggi, ", False), ("rendah", True), (" ✓", False))),
]
PANELS = [
    dict(start=27.45, end=32.60, label="binaan", title=("Ada", "support."),
         items=[(28.80, "01", G(("Besi ", False), ("penyokong", True))), (30.60, "02", G(("Ada ", False), ("dawai", True))),
                (31.20, "03", G(("Boleh ", False), ("laras tinggi", True)))]),
]
CTA = dict(at=34.18, y=1150, kicker="KERJA TEMPAT TINGGI", name=[G(("Scaffolding", False)), G(("Staging", True))],
           desc=G(("Ringan, boleh lipat, ", False), ("boleh laras", True), (".", False)),
           button="Tekan beg kuning", button_at=34.72, photo_y=1130)
COVERS = [  # at = masa video ASAL
    dict(at=19.6, y=1130, label="boleh lipat", kicker="Kerja tempat tinggi", name=[G(("Scaffolding", False)), G(("Staging", True))],
         points=[G(("Ringan & ", False), ("boleh laras", True))]),
    dict(at=44.3, y=1150, label="ringan sahaja", kicker="Satu tangan boleh angkat", name=[G(("Scaffolding", False)), G(("Staging", True))],
         points=[G(("Senang simpan & ", False), ("senang alih", True))]),
]
