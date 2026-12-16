# Portable Toilet – video 2 (Drive 1s2cE6tHCWUGF5XbCWm5RH4lzzRH6jFEb)
# produk sama dengan portable_toilet.py (Drive 1Nd8lAOy7ROXD45c-d0gFwQBh-sthx6Ps)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.72, 2.52),    # "okey. Aa,"
    (6.86, 7.46),    # "okey"
    (10.42, 11.38),  # "okey. Aa,"
    (12.10, 13.38),  # "Aa,"
    (16.90, 18.48),  # "ataupun tak nak guna baldi." (ulang; simpan "Kalau tak nak guna baldi,")
    (20.06, 20.44),  # "aa,"
    (33.16, 35.55),  # "okey."
]
SRC_END = 38.55      # selepas "beg kuning" (bunyi pendek 38.73)
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 28.34
HEAD_Y = 700          # kepala di bucu atas frame (berdiri/membongkok) → tajuk paras dada
LABEL_Y = 46
PHOTO = dict(at=7.0, crop=(250, 760, 660, 500))
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.04, [("Portable", 0.00, True), ("toilet", 0.70, True)]),
    (2.30, [("untuk", 1.04, False), ("orang", 1.42, False), ("tua", 1.66, True)]),
    (3.20, [("Orang", 2.48, False), ("sakit", 2.52, False), ("lutut", 2.82, True)]),
    (4.40, [("orang", 3.26, False), ("keuzuran", 3.52, True)]),
    (5.30, [("Sangat", 4.54, False), ("sesuai", 4.76, True)]),
    (6.60, [("Boleh", 5.32, False), ("bawa", 5.52, False), ("ke", 5.84, False), ("mana-mana", 6.02, True)]),
    (7.66, [("Letak", 6.68, False), ("dalam", 6.90, False), ("kereta", 7.18, True)]),
    (8.96, [("pun", 7.64, False), ("boleh", 7.86, False), ("nak", 8.14, False), ("guna", 8.40, False)]),
    (10.60, [("Dalam", 8.98, False), ("ni", 9.26, False), ("ada", 9.74, False), ("baldi", 9.86, True)]),
    (12.10, [("Kita", 10.92, False), ("boleh", 11.08, False), ("guna", 11.42, False), ("baldi", 11.62, True)]),
    (13.45, [("Kalau", 12.16, False), ("tak", 12.34, False), ("nak", 12.52, False), ("guna", 12.68, False), ("baldi", 12.92, True)]),
    (15.10, [("kita", 13.50, False), ("letak", 13.70, False), ("ni", 14.60, False)]),
    (16.30, [("terus", 15.12, False), ("atas", 15.58, False), ("lubang", 15.74, False), ("jamban", 15.98, True)]),
    (17.10, [("rumah", 16.28, False), ("kita", 16.56, False)]),
    (18.66, [("Terus", 17.52, False), ("kita", 17.80, False), ("duduk", 18.08, True)]),
    (19.70, [("boleh", 18.64, False), ("guna", 19.04, False)]),
    (20.95, [("Kalau", 19.76, False), ("nak", 19.98, False), ("guna", 20.16, False), ("baldi", 20.40, True)]),
    (22.20, [("pastikan", 21.18, False), ("sarung", 21.44, False), ("plastik", 21.78, True)]),
    (22.90, [("dulu", 22.18, False), ("kat", 22.36, False), ("sini", 22.52, False)]),
    (24.30, [("Supaya", 23.20, False), ("senang", 23.72, False)]),
    (25.60, [("kita", 24.32, False), ("nak", 24.54, False), ("cuci", 24.68, True), ("kotoran", 24.98, False)]),
    (26.80, [("Sangat", 25.72, False), ("membantu", 25.92, True)]),
]
HOOK = dict(end=2.40, x=520, y=30, kicker="Tandas mudah alih", title="Portable.", title_at=0.3,
            sub=[(G(("Untuk orang ", False), ("tua", True), (".", False)), 1.04)])
LABELS = [  # (mula, tamat, teks)
    (2.48, 4.54, "sesuai untuk"),
    (5.32, 8.98, "mudah alih"),
    (15.12, 19.70, "tanpa baldi"),
    (19.76, 25.70, "guna baldi"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.48, 3.26, G(("Sakit ", False), ("lutut", True), (" ✓", False))),
    (3.26, 4.54, G(("Orang ", False), ("uzur", True), (" ✓", False))),
    (4.54, 5.32, G(("Sangat ", False), ("sesuai.", True))),
    (5.32, 6.68, G(("Ke ", False), ("mana-mana", True), (" ✓", False))),
    (6.68, 8.98, G(("Dalam ", False), ("kereta", True), (" ✓", False))),
    (15.12, 17.52, G(("Atas ", False), ("jamban", True), (" ✓", False))),
    (17.52, 19.76, G(("Terus ", False), ("duduk.", True))),
    (21.18, 23.20, G(("Sarung ", False), ("plastik", True), (" ✓", False))),
    (23.20, 25.72, G(("Senang ", False), ("cuci.", True))),
    (25.72, 26.88, G(("Sangat ", False), ("membantu.", True))),
]
PANELS = [
    dict(start=8.98, end=15.10, label="dalam ni", title=("Ada", "baldi."),
         items=[(9.86, "01", G(("Baldi ", False), ("dalam", True))),
                (10.92, "02", G(("Guna ", False), ("baldi", True))),
                (12.16, "03", G(("Atau ", False), ("tanpa", True), (" baldi", False)))]),
]
CTA = dict(at=26.88, y=1150, kicker="TANDAS MUDAH ALIH", name=[G(("Portable", False)), G(("Toilet", True))],
           desc=G(("Ada ", False), ("baldi", True), (" · senang cuci.", False)), button="Tekan beg kuning", button_at=27.10)
COVERS = [  # at = masa video ASAL
    dict(at=7.0, label="tandas mudah alih", kicker="Sesuai untuk orang tua", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Ada ", False), ("baldi", True)), G(("Senang ", False), ("cuci", True))]),
    dict(at=25.5, label="terus duduk", kicker="Tandas mudah alih", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Boleh ", False), ("bawa", True), (" ke mana-mana", False))]),
]
