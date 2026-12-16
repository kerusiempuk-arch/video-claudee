# Portable Toilet – video 2 (Drive 1s2cE6tHCWUGF5XbCWm5RH4lzzRH6jFEb)
# produk sama dengan portable_toilet.py (Drive 1Nd8lAOy7ROXD45c-d0gFwQBh-sthx6Ps)
# SELEPAS build.py: jalankan styles/style-4/projects/portable_toilet2_voicefix.sh <raw.mp4> <hf> (kuatkan "Por-" saat pertama)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.82, 2.52),    # "okey. Aa," (mula selepas hujung "toilet" – RMS)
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
END = 28.44
HEAD_Y = 700          # kepala di bucu atas frame (berdiri/membongkok) → tajuk paras dada
LABEL_Y = 46
PHOTO = dict(at=7.0, crop=(250, 760, 660, 500))
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.14, [("Portable", 0.00, True), ("toilet", 0.70, True)]),
    (2.40, [("untuk", 1.14, False), ("orang", 1.52, False), ("tua", 1.76, True)]),
    (3.30, [("Orang", 2.58, False), ("sakit", 2.62, False), ("lutut", 2.92, True)]),
    (4.50, [("orang", 3.36, False), ("keuzuran", 3.62, True)]),
    (5.40, [("Sangat", 4.64, False), ("sesuai", 4.86, True)]),
    (6.70, [("Boleh", 5.42, False), ("bawa", 5.62, False), ("ke", 5.94, False), ("mana-mana", 6.12, True)]),
    (7.76, [("Letak", 6.78, False), ("dalam", 7.00, False), ("kereta", 7.28, True)]),
    (9.06, [("pun", 7.74, False), ("boleh", 7.96, False), ("nak", 8.24, False), ("guna", 8.50, False)]),
    (10.70, [("Dalam", 9.08, False), ("ni", 9.36, False), ("ada", 9.84, False), ("baldi", 9.96, True)]),
    (12.20, [("Kita", 11.02, False), ("boleh", 11.18, False), ("guna", 11.52, False), ("baldi", 11.72, True)]),
    (13.55, [("Kalau", 12.26, False), ("tak", 12.44, False), ("nak", 12.62, False), ("guna", 12.78, False), ("baldi", 13.02, True)]),
    (15.20, [("kita", 13.60, False), ("letak", 13.80, False), ("ni", 14.70, False)]),
    (16.40, [("terus", 15.22, False), ("atas", 15.68, False), ("lubang", 15.84, False), ("jamban", 16.08, True)]),
    (17.20, [("rumah", 16.38, False), ("kita", 16.66, False)]),
    (18.76, [("Terus", 17.62, False), ("kita", 17.90, False), ("duduk", 18.18, True)]),
    (19.80, [("boleh", 18.74, False), ("guna", 19.14, False)]),
    (21.05, [("Kalau", 19.86, False), ("nak", 20.08, False), ("guna", 20.26, False), ("baldi", 20.50, True)]),
    (22.30, [("pastikan", 21.28, False), ("sarung", 21.54, False), ("plastik", 21.88, True)]),
    (23.00, [("dulu", 22.28, False), ("kat", 22.46, False), ("sini", 22.62, False)]),
    (24.40, [("Supaya", 23.30, False), ("senang", 23.82, False)]),
    (25.70, [("kita", 24.42, False), ("nak", 24.64, False), ("cuci", 24.78, True), ("kotoran", 25.08, False)]),
    (26.90, [("Sangat", 25.82, False), ("membantu", 26.02, True)]),
]
HOOK = dict(end=2.50, x=520, y=30, kicker="Tandas mudah alih", title="Portable.", title_at=0.3,
            sub=[(G(("Untuk orang ", False), ("tua", True), (".", False)), 1.14)])
LABELS = [  # (mula, tamat, teks)
    (2.58, 4.64, "sesuai untuk"),
    (5.42, 9.08, "mudah alih"),
    (15.22, 19.80, "tanpa baldi"),
    (19.86, 25.80, "guna baldi"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.58, 3.36, G(("Sakit ", False), ("lutut", True), (" ✓", False))),
    (3.36, 4.64, G(("Orang ", False), ("uzur", True), (" ✓", False))),
    (4.64, 5.42, G(("Sangat ", False), ("sesuai.", True))),
    (5.42, 6.78, G(("Ke ", False), ("mana-mana", True), (" ✓", False))),
    (6.78, 9.08, G(("Dalam ", False), ("kereta", True), (" ✓", False))),
    (15.22, 17.62, G(("Atas ", False), ("jamban", True), (" ✓", False))),
    (17.62, 19.86, G(("Terus ", False), ("duduk.", True))),
    (21.28, 23.30, G(("Sarung ", False), ("plastik", True), (" ✓", False))),
    (23.30, 25.82, G(("Senang ", False), ("cuci.", True))),
    (25.82, 26.98, G(("Sangat ", False), ("membantu.", True))),
]
PANELS = [
    dict(start=9.08, end=15.20, label="dalam ni", title=("Ada", "baldi."),
         items=[(9.96, "01", G(("Baldi ", False), ("dalam", True))),
                (11.02, "02", G(("Guna ", False), ("baldi", True))),
                (12.26, "03", G(("Atau ", False), ("tanpa", True), (" baldi", False)))]),
]
CTA = dict(at=26.98, y=1150, kicker="TANDAS MUDAH ALIH", name=[G(("Portable", False)), G(("Toilet", True))],
           desc=G(("Ada ", False), ("baldi", True), (" · senang cuci.", False)), button="Tekan beg kuning", button_at=27.20)
COVERS = [  # at = masa video ASAL
    dict(at=7.0, label="tandas mudah alih", kicker="Sesuai untuk orang tua", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Ada ", False), ("baldi", True)), G(("Senang ", False), ("cuci", True))]),
    dict(at=25.5, label="terus duduk", kicker="Tandas mudah alih", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Boleh ", False), ("bawa", True), (" ke mana-mana", False))]),
]
