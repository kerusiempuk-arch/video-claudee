# Jaring tingkap / jaring nyamuk DIY (Drive 1C83UkqLFkWRfoA2mnBr1hiUcB1nZSIon) — produk sama: jaring_tingkap.py dalam Style 1, 2 & 3
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 0.24),
    (2.34, 2.74),    # "okey" selepas "jaring nyamuk"
    (6.52, 7.28),    # "okey" selepas "sangat senang"
    (9.88, 10.26),   # "okey" selepas "lembut saja"
    (12.86, 13.84),  # tersasul "mana ruma-" → simpan "mana rumah" yang kedua
    (19.68, 20.06),  # "aa" sebelum "pasang ni"
    (23.44, 23.92),  # "okey" sebelum "harga"
    # 12.6 "-put" (mere-put) = suku kata, BUKAN "okey" → jangan potong
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.12
G = lambda *p: list(p)

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 25.12
# jaring besar dibentang (pinggang–kaki), kepala dekat atas → semua teks atas jaring (macam tikar_kemping.py)
HEAD_Y = 1290
LABEL_Y = 1170
CAPTION_Y = 1510
SHADE = True          # jaring kelabu pucat
CTA_DARK = True
PHOTO = dict(file="assets/products/jaring_tingkap/crop/gunting.jpg")   # gambar listing owner (tangan.jpg: jaring tak nampak bila kecil)
CAPTIONS = [
    (1.02, [("Jaring", 0.02, True), ("tingkap", 0.44, True)]),
    (2.10, [("ataupun", 1.02, False), ("jaring", 1.44, True), ("nyamuk,", 1.68, True)]),
    (3.70, [("nak", 2.12, False), ("buat", 2.34, False), ("DIY", 2.56, True), ("sendiri,", 2.98, True)]),
    (4.66, [("nak", 3.84, False), ("pasang,", 3.94, True)]),
    (6.10, [("sangat", 4.68, False), ("senang.", 5.26, True)]),
    (7.10, [("Dia", 6.18, False), ("sangat", 6.40, False), ("kuat,", 6.68, True)]),
    (8.60, [("tapi", 7.12, False), ("dia", 7.44, False), ("lembut", 7.62, True), ("saja.", 8.04, False)]),
    (9.42, [("Dia", 8.66, False), ("tahan", 8.80, True), ("lama,", 9.02, True)]),
    (11.04, [("jadinya", 9.44, False), ("susah", 9.88, False), ("nak", 10.36, False), ("mereput.", 10.48, True)]),
    (12.10, [("Mana", 11.08, False), ("rumah,", 11.42, True)]),
    (13.20, [("bahagian", 12.20, False), ("tingkap", 12.48, True), ("tu", 12.96, False)]),
    (14.12, [("ada", 13.22, False), ("ruang,", 13.58, True)]),
    (15.56, [("ada", 14.14, False), ("saluran", 14.50, True)]),
    (16.68, [("angin", 15.58, True), ("masuk", 15.88, False), ("tu.", 16.36, False)]),
    (17.38, [("Pasang", 16.70, True), ("ni,", 17.14, False)]),
    (18.56, [("serangga,", 17.40, True), ("nyamuk", 18.06, True)]),
    (19.70, [("dia", 18.58, False), ("tak akan", 18.78, True), ("masuk", 19.02, True), ("rumah.", 19.26, False)]),
]
HOOK = dict(end=3.70, x=40, y=900, kicker="Untuk tingkap rumah", title="Jaring.", title_at=0.1,
            sub=[(G(("Tahan ", False), ("nyamuk,", True)), 1.68), (G(("buat ", False), ("DIY sendiri.", True)), 2.56)])
LABELS = [
    (12.20, 16.60, "bahagian tingkap"),
]
HEADLINES = [
    (3.84, 4.64, G(("Nak ", False), ("pasang?", True))),
    (4.68, 6.12, G(("Sangat ", False), ("senang.", True))),
    (13.22, 14.44, G(("Ada ", False), ("ruang", True))),
    (14.50, 16.60, G(("Angin ", False), ("masuk", True))),
    (17.40, 18.02, G(("Serangga", True), (" ✗", False))),
    (18.06, 18.72, G(("Nyamuk", True), (" ✗", False))),
    (18.78, 19.72, G(("Tak akan ", False), ("masuk.", True))),
]
PANELS = [
    dict(start=6.20, end=11.04, label="kelebihan", title=("Sangat", "kuat."),
         items=[(7.30, "01", G(("Tapi ", False), ("lembut", True))),
                (8.80, "02", G(("Tahan ", False), ("lama", True))),
                (9.88, "03", G(("Susah nak ", False), ("mereput", True)))]),
]
CTA = dict(at=19.80, y=1150, kicker="HARGA SANGAT MURAH", name=[G(("Jaring", False)), G(("Tingkap", True))],
           desc=G(("Nyamuk tak masuk. ", False), ("Pasang sendiri", True), (".", False)),
           button="Tekan beg kuning", button_at=21.15)
COVERS = [  # masa ASAL
    dict(at=27.6, label="jaring nyamuk", kicker="Kuat & tahan lama", name=[G(("Jaring", False)), G(("Tingkap", True))],
         points=[G(("Nyamuk ", False), ("tak masuk", True)), G(("DIY, ", False), ("pasang sendiri", True))]),
    dict(at=20.2, label="DIY sendiri", kicker="Serangga tak masuk", name=[G(("Jaring", False)), G(("Tingkap", True))],
         points=[G(("Senang ", False), ("pasang", True))]),
]
