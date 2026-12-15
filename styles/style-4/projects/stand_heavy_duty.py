# Stand heavy duty beroda boleh laras – peti sejuk / mesin basuh (Drive 1d5zLqHKikrhduJZ02S3EmUg6RNxEizG9)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.74, 6.50),    # "okay"
    (6.95, 8.02),    # "lebih dia," (simpan "Stand ini, dia ada roda")
    (9.05, 9.45),    # bunyi pendek selepas "roda"
    (9.90, 11.20),   # "Roda dia," (simpan "keempat-empat roda dia")
    (12.36, 12.86),  # "okay" (simpan "keempat-empat rodanya, dia boleh berpusing")
    (16.05, 17.20),  # "okay"
    (21.00, 22.15),  # "okay"
    (27.60, 28.25),  # "haa"
    (29.98, 31.48),  # jeda + "haa"
    (31.88, 33.16),  # "haa, boleh nak besar" (simpan "boleh nak besarkan")
    (36.38, 36.54),  # "ha"
    (38.20, 39.00),  # "ok"
    (49.30, 49.88),  # "ok"
    (51.30, 53.16),  # CTA ambil pertama "berminat dengan stand"
]
SRC_END = 56.95
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 37.56
HEAD_Y = 80           # duduk bersila, kepala dekat atas → tiada pil label
LABEL_Y = 46
PHOTO = dict(at=19.0, crop=(300, 660, 780, 620))   # stand penuh dipegang (kad panel + CTA)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)]) – 'tempat bacaan air' disahkan owner; 'tapak kekal' tak jelas → tiada kapsyen
    (1.45, [('Stand', 0.0, False), ('untuk', 0.24, False), ('peti', 0.5, True), ('sejuk', 0.74, True), ('boleh', 1.06, False)]),
    (3.10, [('untuk', 1.72, False), ('mesin', 1.9, True), ('basuh', 2.16, True), ('boleh', 2.6, False)]),
    (4.75, [('ataupun', 3.2, False), ('benda-benda', 3.66, False), ('yang', 4.22, False), ('berat', 4.5, True)]),
    (6.30, [('Stand', 4.72, False), ('ini', 4.94, False), ('dia', 5.2, False), ('ada', 5.38, False), ('roda', 5.5, True)]),
    (7.60, [('Keempat-empat', 6.42, True), ('roda', 6.92, True), ('dia', 7.4, False)]),
    (8.60, [('dia', 7.68, False), ('boleh', 7.68, False), ('berpusing', 7.84, True)]),
    (10.65, [('360', 8.56, True), ('darjah', 9.78, True)]),
    (11.70, [('Dia', 10.76, False), ('boleh', 10.96, False), ('tampung', 11.22, True)]),
    (13.05, [('kapasiti', 11.66, False), ('berat', 12.72, True)]),
    (14.50, [('sampai', 13.0, False), ('500', 13.38, True), ('kilogram', 13.88, True)]),
    (16.10, [('Nah', 14.52, False), ('kita', 14.7, False), ('boleh', 14.88, False), ('nak', 15.16, False), ('laras', 15.44, True)]),
    (17.95, [('Ikut', 16.18, False), ('kesesuaian', 16.58, False), ('saiz', 17.4, True)]),
    (19.25, [('yang', 17.92, False), ('kita', 18.08, False), ('nak', 18.36, False), ('letak', 18.52, False), ('barang', 18.82, True)]),
    (20.70, [('Contoh', 19.28, False), ('aku', 19.42, False), ('buka', 19.72, False), ('lock', 20.06, True), ('dia', 20.32, False)]),
    (21.75, [('Tengok', 21.16, False)]),
    (23.30, [('Nak', 21.94, False), ('besarkan', 22.12, True), ('ataupun', 22.9, False)]),
    (24.15, [('nak', 23.26, False), ('kecilkan', 23.56, True)]),
    (25.40, [('begitu', 24.34, False), ('juga', 24.44, False), ('belah', 24.8, False), ('sini', 25.14, False)]),
    (26.40, [('Bagi', 25.6, False), ('tempat', 25.72, False), ('letak', 26.14, True)]),
    (27.90, [('dia', 26.6, False), ('ni', 26.8, False), ('dia', 27.1, False), ('ada', 27.2, False), ('span', 27.48, True)]),
    (29.45, [('Lepas', 27.88, False), ('itu', 28.42, False), ('dia', 28.94, False), ('ada', 29.1, False)]),
    (31.00, [('tempat', 29.42, False), ('bacaan', 30.52, True)]),
    (32.10, [('air', 31.06, True), ('untuk', 31.38, False)]),
    (33.25, [('keseimbangan', 31.96, True), ('dia', 32.88, False)]),
]
HOOK = dict(end=4.70, x=560, y=110, kicker="Stand heavy duty", title="Stand.", title_at=0.30,
            sub=[(G(("Peti sejuk", True), (" ✓", False)), 0.50),
                 (G(("Mesin basuh", True), (" ✓", False)), 1.90),
                 (G(("Barang ", False), ("berat", True), (" ✓", False)), 4.50)])
LABELS = []
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.38, 6.35, G(("Ada ", False), ("roda.", True))),
    (7.84, 10.70, G(("Pusing ", False), ("360°", True))),
    (17.40, 19.25, G(("Ikut ", False), ("saiz.", True))),
    (20.06, 21.75, G(("Buka ", False), ("lock.", True))),
    (22.12, 23.50, G(("Besarkan", True), (" ✓", False))),
    (23.56, 25.40, G(("Kecilkan", True), (" ✓", False))),
    (27.20, 28.50, G(("Ada ", False), ("span.", True))),
    (29.42, 31.90, G(("Bacaan ", False), ("air.", True))),
    (31.96, 33.30, G(("Keseimbangan", True), (" ✓", False))),
]
PANELS = [
    dict(start=10.76, end=16.10, label="heavy duty", title=("Tampung", "500 kg"),
         items=[(10.96, "01", G(("Roda pusing ", False), ("360°", True))),
                (13.38, "02", G(("Kapasiti ", False), ("500 kg", True))),
                (15.44, "03", G(("Boleh ", False), ("laras", True)))]),
]
CTA = dict(at=34.70, y=1150, kicker="HEAVY DUTY", name=[G(("Stand", False)), G(("Heavy Duty", True))],
           desc=G(("Tampung ", False), ("500 kg", True), (" · roda 360° · boleh laras.", False)),
           button="Tekan beg kuning", button_at=35.30)
COVERS = [  # at = masa video ASAL
    dict(at=19.0, label="heavy duty", kicker="Peti sejuk · mesin basuh", name=[G(("Stand", False)), G(("Heavy Duty", True))],
         points=[G(("Tampung ", False), ("500 kg", True))]),
    dict(at=26.0, label="boleh laras", kicker="Roda pusing 360°", name=[G(("Stand", False)), G(("Heavy Duty", True))],
         points=[G(("Boleh ", False), ("laras", True), (" ikut saiz", False)), G(("Tampung ", False), ("500 kg", True))]),
]
