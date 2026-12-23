# Tai Chi Wellness Patch – kebun (Drive 1x7siOA3zLBVtWZEp5ITmMXhyWo2PbC-X)
REMOVE = [
    (2.92, 3.38),    # "ah" sebelum "Satu paket"
    (6.32, 6.89),    # "okey" selepas "lima patch semua"
    (11.55, 11.92),  # "aa" sebelum "pakai ini"
    (14.90, 15.85),  # "okey" selepas "membantu"
    (24.02, 24.355), # "haa" sebelum "Dia ada perasa herba"
    (27.05, 28.42),  # "okey" + "haa" sebelum "Berminat"
]
SRC_END = 32.80
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 24.42
HEAD_Y = 520          # berdiri, kepala dekat atas, produk di perut → tajuk di dada
LABEL_Y = 46
PHOTO = dict(at=31.5, crop=(300, 930, 540, 415))   # bungkusan kuning + kepingan patch
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.78, [("Tai", 0.00, True), ("Chi", 0.38, True)]),
    (2.20, [("Wellness", 0.80, False), ("Patch.", 1.70, False)]),
    (3.42, [("Satu", 2.30, False), ("paket", 2.58, False), ("ni", 2.98, False)]),
    (5.20, [("ada", 3.44, False), ("lima", 3.94, False), ("patch", 4.34, False), ("semua.", 4.60, False)]),
    (6.82, [("Mana", 5.24, False), ("yang", 5.76, False), ("cepat", 6.22, False)]),
    (7.82, [("berasa", 6.84, False), ("lenguh-lenguh", 7.20, True)]),
    (8.72, [("apa", 7.84, False), ("semua", 8.06, False), ("tu,", 8.42, False)]),
    (9.44, [("pakai", 8.66, True), ("ni,", 9.10, False)]),
    (10.58, [("dia", 9.46, False), ("lagi", 9.94, False), ("cepat.", 10.18, False)]),
    (11.46, [("Dia", 10.60, False), ("sangat", 10.76, False), ("membantu.", 11.02, True)]),
    (13.12, [("Tampal", 11.48, True), ("kat", 11.92, False), ("belakang", 12.04, False), ("pinggang", 12.38, True), ("ni", 12.84, False)]),
    (14.02, [("sebelum", 13.18, False), ("tidur,", 13.42, True)]),
    (14.78, [("bangun", 14.06, True), ("tidur", 14.24, False)]),
    (15.76, [("kita", 14.82, False), ("boleh", 14.92, False), ("buka.", 15.10, True)]),
    (16.82, [("Satu", 15.82, False), ("patch", 16.34, True), ("ni", 16.60, False)]),
    (18.36, [("kita", 16.84, False), ("boleh", 17.18, False), ("guna", 17.34, False), ("banyak", 17.64, True), ("kali.", 17.92, True)]),
    (19.48, [("Dia", 18.40, False), ("ada", 18.70, False), ("perasa", 19.10, False)]),
    (20.74, [("herba", 19.50, True), ("kat", 20.02, False), ("dalam", 20.20, False), ("ni.", 20.46, False)]),
]
HOOK = dict(end=5.15, x=40, y=1010, kicker="Wellness patch", title="Tai Chi.", title_at=0.0,
            sub=[(G(("Satu ", False), ("paket", True), (",", False)), 2.30), (G(("ada ", False), ("5 patch", True), (".", False)), 3.40)])
LABELS = [  # (mula, tamat, teks)
    (5.24, 8.49, "cepat lenguh"),
    (15.82, 20.72, "patch ni"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.24, 8.49, G(("Cepat ", False), ("lenguh?", True))),
    (8.59, 10.58, G(("Pakai ", False), ("ini.", True))),
    (10.60, 11.42, G(("Sangat ", False), ("membantu", True))),
    (15.82, 18.34, G(("Guna ", False), ("banyak kali", True))),
    (18.40, 20.72, G(("Ada perasa ", False), ("herba", True))),
]
PANELS = [
    dict(start=11.46, end=15.76, label="cara guna", title=("Cara", "pakai."),
         items=[(12.04, "01", G(("Belakang ", False), ("pinggang", True))),
                (13.18, "02", G(("Sebelum ", False), ("tidur", True))),
                (14.06, "03", G(("Bangun, ", False), ("baru buka", True)))]),
]
CTA = dict(at=20.80, y=1150, kicker="PATCH HERBA", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
           desc=G(("Satu paket 5 patch. ", False), ("Guna banyak kali", True), (".", False)),
           button="Tekan beg kuning", button_at=21.62)
COVERS = [  # at = masa ASAL
    dict(at=1.5, label="cepat lenguh?", kicker="Satu paket 5 patch", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
         points=[G(("Guna ", False), ("banyak kali", True))]),
    dict(at=19.5, label="cara guna", kicker="Tampal belakang pinggang", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
         points=[G(("Pakai ", False), ("sebelum tidur", True))]),
]
