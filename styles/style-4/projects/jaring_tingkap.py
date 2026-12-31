# Jaring tingkap / jaring nyamuk DIY (Drive 1C83UkqLFkWRfoA2mnBr1hiUcB1nZSIon) — produk sama: jaring_tingkap.py dalam Style 1, 2 & 3
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 0.24),
    (2.34, 2.74),    # "okey" selepas "jaring nyamuk"
    (5.14, 5.55),    # "aa" sebelum "sangat senang"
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
END = 24.71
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
    (4.50, [("nak", 3.84, False), ("pasang,", 3.94, True)]),
    (5.69, [("sangat", 4.50, False), ("senang.", 4.85, True)]),
    (6.69, [("Dia", 5.77, False), ("sangat", 5.99, False), ("kuat,", 6.27, True)]),
    (8.19, [("tapi", 6.71, False), ("dia", 7.03, False), ("lembut", 7.21, True), ("saja.", 7.63, False)]),
    (9.01, [("Dia", 8.25, False), ("tahan", 8.39, True), ("lama,", 8.61, True)]),
    (10.63, [("jadinya", 9.03, False), ("susah", 9.47, False), ("nak", 9.95, False), ("mereput.", 10.07, True)]),
    (11.69, [("Mana", 10.67, False), ("rumah,", 11.01, True)]),
    (12.79, [("bahagian", 11.79, False), ("tingkap", 12.07, True), ("tu", 12.55, False)]),
    (13.71, [("ada", 12.81, False), ("ruang,", 13.17, True)]),
    (15.15, [("ada", 13.73, False), ("saluran", 14.09, True)]),
    (16.27, [("angin", 15.17, True), ("masuk", 15.47, False), ("tu.", 15.95, False)]),
    (16.97, [("Pasang", 16.29, True), ("ni,", 16.73, False)]),
    (18.15, [("serangga,", 16.99, True), ("nyamuk", 17.65, True)]),
    (19.29, [("dia", 18.17, False), ("tak akan", 18.37, True), ("masuk", 18.61, True), ("rumah.", 18.85, False)]),
]
HOOK = dict(end=3.70, x=40, y=900, kicker="Untuk tingkap rumah", title="Jaring.", title_at=0.1,
            sub=[(G(("Tahan ", False), ("nyamuk,", True)), 1.68), (G(("buat ", False), ("DIY sendiri.", True)), 2.56)])
LABELS = [
    (11.79, 16.19, "bahagian tingkap"),
]
HEADLINES = [
    (3.84, 4.50, G(("Nak ", False), ("pasang?", True))),
    (4.50, 5.71, G(("Sangat ", False), ("senang.", True))),
    (12.81, 14.03, G(("Ada ", False), ("ruang", True))),
    (14.09, 16.19, G(("Angin ", False), ("masuk", True))),
    (16.99, 17.61, G(("Serangga", True), (" ✗", False))),
    (17.65, 18.31, G(("Nyamuk", True), (" ✗", False))),
    (18.37, 19.31, G(("Tak akan ", False), ("masuk.", True))),
]
PANELS = [
    dict(start=5.79, end=10.63, label="kelebihan", title=("Sangat", "kuat."),
         items=[(6.89, "01", G(("Tapi ", False), ("lembut", True))),
                (8.39, "02", G(("Tahan ", False), ("lama", True))),
                (9.47, "03", G(("Susah nak ", False), ("mereput", True)))]),
]
CTA = dict(at=19.39, y=1150, kicker="HARGA SANGAT MURAH", name=[G(("Jaring", False)), G(("Tingkap", True))],
           desc=G(("Nyamuk tak masuk. ", False), ("Pasang sendiri", True), (".", False)),
           button="Tekan beg kuning", button_at=20.74)
COVERS = [  # masa ASAL
    dict(at=27.6, label="jaring nyamuk", kicker="Kuat & tahan lama", name=[G(("Jaring", False)), G(("Tingkap", True))],
         points=[G(("Nyamuk ", False), ("tak masuk", True)), G(("DIY, ", False), ("pasang sendiri", True))]),
    dict(at=20.2, label="DIY sendiri", kicker="Serangga tak masuk", name=[G(("Jaring", False)), G(("Tingkap", True))],
         points=[G(("Senang ", False), ("pasang", True))]),
]
