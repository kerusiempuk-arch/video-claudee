# Stand Heavy Duty – stand mesin basuh / peti sejuk beroda (Drive 1292R1vS2uwxeh5RimQIz_Z_193HG12-s)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.95, 4.70),    # "okay" + jeda
    (24.50, 25.50),  # "ok"
    (30.30, 31.38),  # jeda + "nah"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 30.44
HEAD_Y = 105
LABEL_Y = 46
PHOTO = dict(at=13.0, crop=(250, 1170, 830, 620))   # stand atas lantai, roda nampak (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.66, [("Stand", 0.00, False), ("mesin", 0.34, False)]),
    (1.50, [("basuh", 0.66, True), ("boleh.", 1.10, False)]),
    (2.22, [("Stand", 1.58, False), ("untuk", 1.66, False), ("peti", 1.98, False)]),
    (2.86, [("sejuk", 2.22, True), ("boleh.", 2.52, False)]),
    (3.96, [("Kita", 2.86, False), ("letak.", 3.32, False)]),
    (4.90, [("Contoh,", 4.00, False)]),
    (6.10, [("ini", 4.98, False), ("peti", 5.28, False), ("sejuk.", 5.58, True)]),
    (7.60, [("Kita", 6.16, False), ("letak", 6.40, False), ("kat", 6.76, False), ("atas", 6.98, True), ("ni.", 7.28, False)]),
    (8.84, [("Jadinya", 7.66, False), ("nak", 8.18, False), ("cuci", 8.42, True)]),
    (9.58, [("belah", 8.84, False), ("bawah,", 9.10, True)]),
    (10.50, [("belah", 9.62, False), ("belakang.", 9.80, True)]),
    (11.50, [("Lagi", 10.60, False), ("senang.", 10.80, True)]),
    (13.00, [("Dia", 11.78, False), ("boleh", 12.18, False), ("nak", 12.48, False), ("buka,", 12.68, True)]),
    (13.64, [("nak", 13.06, False), ("besar,", 13.18, True)]),
    (14.60, [("nak", 13.68, False), ("kecil.", 13.86, True)]),
    (15.68, [("Ikut", 14.70, False), ("sesuai", 15.12, False), ("yang", 15.46, False)]),
    (16.48, [("saiz", 15.70, True), ("barang", 16.04, False)]),
    (17.44, [("yang", 16.40, False), ("kita", 16.50, False), ("nak", 16.74, False), ("letak.", 16.86, False)]),
    (18.66, [("Dia", 17.50, False), ("boleh", 17.64, False), ("tampung", 17.86, False), ("beban", 18.22, False)]),
    (20.50, [("sampai", 18.68, False), ("500", 19.18, True), ("kilogram.", 19.70, True)]),
    (21.80, [("Siap", 20.58, False), ("ada", 20.68, False), ("roda", 20.90, True), ("lagi.", 21.32, False)]),
    (23.30, [("Empat", 21.92, False), ("penjuru,", 22.26, False)]),
    (24.76, [("360", 23.44, True), ("darjah.", 24.06, True)]),
    (26.10, [("Tapak", 24.80, False), ("yang", 25.02, False), ("kekal", 25.12, True), ("pun", 25.50, False), ("ada.", 25.66, False)]),
]
HOOK = dict(end=2.86, x=40, y=110, kicker="Stand beroda", title="Stand.", title_at=0.0,
            sub=[(G(("Mesin ", False), ("basuh", True), (" ✓", False)), 0.34),
                 (G(("Peti ", False), ("sejuk", True), (" ✓", False)), 1.98)])
LABELS = [  # (mula, tamat, teks)
    (2.86, 7.60, "contoh"),
    (7.66, 11.60, "kelebihan"),
    (11.78, 17.44, "boleh laras"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.86, 6.10, G(("Peti ", False), ("sejuk", True))),
    (6.16, 7.60, G(("Letak ", False), ("atas", True))),
    (7.66, 9.58, G(("Cuci ", False), ("bawah", True), (" ✓", False))),
    (9.62, 10.55, G(("Cuci ", False), ("belakang", True), (" ✓", False))),
    (10.60, 11.60, G(("Lagi ", False), ("senang.", True))),
    (11.78, 13.06, G(("Boleh ", False), ("buka", True))),
    (13.06, 14.62, G(("Besar", True), (" / ", False), ("kecil", True))),
    (14.70, 17.44, G(("Ikut ", False), ("saiz", True))),
]
PANELS = [
    dict(start=17.50, end=26.15, label="heavy duty", title=("Tampung", "500 kg."),
         items=[(18.68, "01", G(("Tahan ", False), ("500 kg", True))),
                (20.90, "02", G(("Roda ", False), ("360°", True))),
                (24.80, "03", G(("Tapak ", False), ("kekal", True)))]),
]
CTA = dict(at=26.30, y=1150, kicker="MESIN BASUH & PETI SEJUK", name=[G(("Stand", False)), G(("Heavy Duty", True))],
           desc=G(("Tampung ", False), ("500 kg", True), (". Roda 360°.", False)),
           button="Tekan beg kuning", button_at=27.40)
COVERS = [  # at = masa ASAL
    dict(at=1.0, label="stand beroda", kicker="Mesin basuh & peti sejuk", name=[G(("Stand", False)), G(("Heavy Duty", True))],
         points=[G(("Tampung ", False), ("500 kg", True)), G(("Roda ", False), ("360°", True))]),
    dict(at=13.0, label="heavy duty", kicker="Boleh laras saiz", name=[G(("Stand", False)), G(("Heavy Duty", True))],
         points=[G(("Senang ", False), ("cuci", True), (" bawah", False))]),
]
