# Tai Chi Wellness Patch – padang, langit biru (Drive 1WS2-fFPaD89SHsKQVl0Bp3ElSMiW2aq-)
# Produk sama pernah diedit (video lain): styles/style-4/projects/taichi_patch.py & taichi_patch_kebun.py,
# styles/style-1/projects/taichi_patch.py, styles/style-2/projects/taichi_patch_5pack.py & taichi_patch_padang.py
REMOVE = [
    (0.0, 0.36),     # senyap sebelum "Tai Chi"
    (2.16, 2.68),    # bunyi angin selepas "Patch"
    (4.93, 5.52),    # "okey" selepas "semua"
    (9.78, 10.54),   # "aaa" melekat depan "dah nak"
    (11.02, 11.43),  # klik angin sebelum "bertenaga"
    (13.70, 14.06),  # "okey" sebelum "Cara"
    (19.92, 20.70),  # angin selepas "membantu"
    (22.82, 23.38),  # "okey" selepas "lelaki" ("-ki" bunyi 22.56–22.74, jangan potong)
    (27.58, 28.30),  # "aaa" sebelum "asyik"
    (30.36, 30.635), # "okey" rapat depan "harga" ("har-" mula 30.66)
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 28.03
HEAD_Y = 1110         # patch dipegang di dada (sampai ~1070 semasa punch-in) → tajuk di perut, bawah patch
LABEL_Y = 46
CAPTION_Y = 1450
PHOTO = dict(at=2.3, crop=(30, 660, 600, 450))   # bungkusan kuning + kepingan patch
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)]) – atas rumput: kata kunci putih
    (0.76, [("Tai", 0.02, True), ("Chi", 0.42, True)]),
    (1.98, [("Wellness", 0.78, False), ("Patch.", 1.48, False)]),
    (2.84, [("Satu", 2.02, False), ("pack", 2.28, False), ("ni", 2.50, False)]),
    (4.02, [("5", 2.86, True), ("patch", 3.20, True), ("semua.", 3.54, False)]),
    (5.86, [("Mana", 4.08, False), ("kepada", 4.68, False), ("kaum", 5.08, False), ("lelaki", 5.30, True)]),
    (7.36, [("yang", 5.88, False), ("dah", 6.44, False), ("rasa", 6.60, False), ("lemah", 6.90, True)]),
    (8.10, [("apa", 7.36, False), ("semua", 7.52, False), ("tu,", 7.88, False)]),
    (9.28, [("dah", 8.12, False), ("nak", 8.34, False), ("bertenaga", 8.62, True)]),
    (10.86, [("balik,", 9.30, False), ("cuba", 10.38, True), ("ni.", 10.64, False)]),
    (11.95, [("Cara", 10.92, False), ("nak", 11.14, False), ("guna,", 11.32, True)]),
    (13.26, [("tampal", 11.98, True), ("kat", 12.24, False), ("bahagian", 12.38, False), ("pinggang", 12.70, True)]),
    (14.24, [("kat", 13.28, False), ("belakang", 13.56, True), ("ni,", 13.96, False)]),
    (15.65, [("ataupun", 14.28, False), ("kat", 14.76, False), ("depan.", 15.04, True)]),
    (17.20, [("Membantu", 15.80, False), ("memperkuatkan", 16.36, False)]),
    (18.62, [("lagi", 17.22, False), ("tenaga", 17.46, True), ("lelaki.", 17.88, True)]),
    (19.87, [("Yang", 18.68, False), ("lesu-lesu,", 19.00, True)]),
    (21.04, [("dia", 19.92, False), ("selalu", 20.06, False), ("balik", 20.64, False)]),
    (22.42, [("kerja", 21.06, False), ("penat-penat", 21.40, True), ("tu,", 22.06, False)]),
    (23.48, [("asyik", 22.46, False), ("nak", 22.68, False), ("baring", 22.84, True), ("saja,", 23.22, False)]),
    (24.35, [("cuba", 23.50, True), ("benda", 23.88, False), ("ni.", 24.12, False)]),
    (25.34, [("Harga", 24.37, False), ("pun", 24.70, False), ("sangat", 24.84, False), ("murah.", 25.10, True)]),
]
HOOK = dict(end=4.02, x=530, y=80, kicker="Wellness patch", title="Tai Chi.", title_at=0.0,
            sub=[(G(("Satu ", False), ("pack", True), (", ", False)), 2.02), (G(("5 patch", True), (".", False)), 2.86)])
LABELS = [  # (mula, tamat, teks)
    (18.68, 22.42, "balik kerja"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.08, 6.40, G(("Kaum ", False), ("lelaki.", True))),
    (6.44, 8.08, G(("Rasa ", False), ("lemah?", True))),
    (8.34, 10.30, G(("Nak ", False), ("bertenaga?", True))),
    (15.80, 18.60, G(("Bantu ", False), ("tenaga lelaki", True))),
    (18.68, 20.60, G(("Selalu ", False), ("lesu?", True))),
    (20.64, 22.42, G(("Balik kerja ", False), ("penat?", True))),
    (22.46, 23.46, G(("Asyik ", False), ("baring?", True))),
    (23.50, 24.34, G(("Cuba ", False), ("ini.", True))),
    (24.37, 25.32, G(("Harga ", False), ("murah ✓", True))),
]
PANELS = [
    dict(start=10.90, end=15.70, label="cara guna", title=("Cara", "pakai."),
         items=[(11.98, "01", G(("Tampal di ", False), ("pinggang", True))),
                (13.28, "02", G(("Bahagian ", False), ("belakang", True))),
                (14.76, "03", G(("Atau bahagian ", False), ("depan", True)))]),
]
CTA = dict(at=25.36, y=1150, kicker="TENAGA LELAKI", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
           desc=G(("Satu pack 5 patch. ", False), ("Harga murah", True), (".", False)),
           button="Tekan beg kuning", button_at=25.57)
COVERS = [  # at = masa ASAL
    dict(at=1.4, label="kaum lelaki", kicker="Satu pack 5 patch", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
         points=[G(("Bantu ", False), ("tenaga lelaki", True))]),
    dict(at=29.0, label="cara guna", kicker="Tampal di pinggang", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
         points=[G(("Belakang ", False), ("atau depan", True))]),
]
