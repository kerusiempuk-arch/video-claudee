# Tai Chi Wellness Patch – kebun (Drive 1x7siOA3zLBVtWZEp5ITmMXhyWo2PbC-X)
REMOVE = [
    (1.16, 1.83),    # "Wellne-" tergantung (gagap), simpan "Wellness" penuh
    (2.92, 3.38),    # "ah" sebelum "Satu paket"
    (6.32, 6.89),    # "okey" selepas "lima patch semua"
    (11.55, 11.92),  # "aa" sebelum "pakai ini"
    (12.70, 14.00),  # "dia lagi cepat" (owner: potong)
    (15.22, 15.85),  # "okey" selepas "membantu" ("-tu" tamat 15.20)
    (24.02, 24.355), # "haa" sebelum "Dia ada perasa herba"
    (27.05, 28.42),  # "okey" + "haa" sebelum "Berminat"
]
SRC_END = 32.80
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.16
HEAD_Y = 520          # berdiri, kepala dekat atas, produk di perut → tajuk di dada
LABEL_Y = 46
PHOTO = dict(at=31.5, crop=(300, 930, 540, 415))   # bungkusan kuning + kepingan patch
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.64, [("Tai", 0.00, True), ("Chi", 0.38, True)]),
    (1.73, [("Wellness", 0.64, False), ("Patch.", 1.23, False)]),
    (2.95, [("Satu", 1.83, False), ("paket", 2.11, False), ("ni", 2.51, False)]),
    (4.73, [("ada", 2.97, False), ("lima", 3.47, False), ("patch", 3.87, False), ("semua.", 4.13, False)]),
    (6.35, [("Mana", 4.77, False), ("yang", 5.29, False), ("cepat", 5.75, False)]),
    (7.35, [("berasa", 6.37, False), ("lenguh-lenguh", 6.73, True)]),
    (8.25, [("apa", 7.37, False), ("semua", 7.59, False), ("tu,", 7.95, False)]),
    (8.92, [("pakai", 8.19, True), ("ni,", 8.63, False)]),
    (10.19, [("Dia", 9.01, False), ("sangat", 9.17, False), ("membantu.", 9.43, True)]),
    (11.85, [("Tampal", 10.21, True), ("kat", 10.65, False), ("belakang", 10.77, False), ("pinggang", 11.11, True), ("ni", 11.57, False)]),
    (12.75, [("sebelum", 11.91, False), ("tidur,", 12.15, True)]),
    (13.51, [("bangun", 12.79, True), ("tidur", 12.97, False)]),
    (14.49, [("kita", 13.55, False), ("boleh", 13.65, False), ("buka.", 13.83, True)]),
    (15.55, [("Satu", 14.55, False), ("patch", 15.07, True), ("ni", 15.33, False)]),
    (17.09, [("kita", 15.57, False), ("boleh", 15.91, False), ("guna", 16.07, False), ("banyak", 16.37, True), ("kali.", 16.65, True)]),
    (18.21, [("Dia", 17.13, False), ("ada", 17.43, False), ("perasa", 17.83, False)]),
    (19.47, [("herba", 18.23, True), ("kat", 18.75, False), ("dalam", 18.93, False), ("ni.", 19.19, False)]),
]
HOOK = dict(end=4.68, x=40, y=1010, kicker="Wellness patch", title="Tai Chi.", title_at=0.0,
            sub=[(G(("Satu ", False), ("paket", True), (",", False)), 1.83), (G(("ada ", False), ("5 patch", True), (".", False)), 2.93)])
LABELS = [  # (mula, tamat, teks)
    (5.65, 8.02, "cepat lenguh"),
    (14.55, 19.45, "patch ni"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.65, 8.02, G(("Cepat ", False), ("lenguh?", True))),
    (8.12, 8.99, G(("Pakai ", False), ("ini.", True))),
    (9.01, 10.15, G(("Sangat ", False), ("membantu", True))),
    (14.55, 17.07, G(("Guna ", False), ("banyak kali", True))),
    (17.13, 19.45, G(("Ada perasa ", False), ("herba", True))),
]
PANELS = [
    dict(start=10.19, end=14.49, label="cara guna", title=("Cara", "pakai."),
         items=[(10.77, "01", G(("Belakang ", False), ("pinggang", True))),
                (11.91, "02", G(("Sebelum ", False), ("tidur", True))),
                (12.79, "03", G(("Bangun, ", False), ("baru buka", True)))]),
]
CTA = dict(at=19.53, y=1150, kicker="PATCH HERBA", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
           desc=G(("Satu paket 5 patch. ", False), ("Guna banyak kali", True), (".", False)),
           button="Tekan beg kuning", button_at=20.35)
COVERS = [  # at = masa ASAL
    dict(at=1.5, label="cepat lenguh?", kicker="Satu paket 5 patch", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
         points=[G(("Guna ", False), ("banyak kali", True))]),
    dict(at=19.5, label="cara guna", kicker="Tampal belakang pinggang", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
         points=[G(("Pakai ", False), ("sebelum tidur", True))]),
]
