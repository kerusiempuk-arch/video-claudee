# Tai Chi Wellness Patch (Drive 1C1AU27vuBvWXezOa_AMINCbmycPPsQtE)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.04, 12.64),   # "dekat dalam" (ulang) + buka pek senyap + "okey"
    (16.20, 16.86),  # "okey"
    (20.30, 21.18),  # "okey"
    (29.36, 29.62),  # "aa"
    (22.80, 24.88),  # "okey" + "yang mana badan" (ulang; simpan "yang mana badan lesu")
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 15.28
HEAD_Y = 105
LABEL_Y = 46
PHOTO = dict(at=0.8, crop=(400, 990, 500, 540))   # pek kuning (masa ASAL)
G = lambda *p: list(p)
F, T = False, True
CAPTIONS = [
    (0.82, [("Tai", 0.00, T), ("Chi", 0.42, T)]),
    (1.84, [("Wellness", 0.82, F), ("Patch", 1.38, T)]),
    (2.50, [("Tengok", 1.86, F)]),
    (3.10, [("Kita", 2.52, F), ("buka", 2.66, F)]),
    (4.20, [("dalam", 3.24, F), ("dia", 3.56, F)]),
    (4.80, [("Macam", 4.24, F), ("ni", 4.44, F)]),
    (6.10, [("buka", 4.82, F), ("pelekat", 5.18, T), ("dia", 5.68, F)]),
    (6.75, [("Dah", 6.14, F), ("tampal", 6.20, T)]),
    (7.62, [("kat", 6.62, F), ("belakang", 6.78, T), ("saja", 7.24, F)]),
    (8.62, [("Dapat", 7.68, F), ("melegakan", 7.86, T)]),
    (10.10, [("Badan", 9.22, F), ("lesu", 9.56, T)]),
    (10.92, [("sakit", 10.16, F), ("pinggang", 10.34, T)]),
    (11.80, [("kurang", 10.98, F), ("tenaga", 11.14, T)]),
    (12.80, [("sangat", 11.86, F), ("sesuai", 12.02, T)]),
]
HOOK = dict(end=2.45, x=40, y=110, kicker="Tai Chi Wellness", title="Patch.", title_at=0.30,
            sub=[(G(("Jom ", F), ("tengok", T), (".", F)), 1.86)])
LABELS = [
    (2.52, 6.10, "buka pek"),
    (6.14, 8.62, "cara guna"),
]
HEADLINES = [
    (2.52, 4.20, G(("Dalam ", F), ("pek", T))),
    (4.24, 6.10, G(("Buka ", F), ("pelekat", T))),
    (6.14, 7.62, G(("Tampal ", F), ("belakang", T))),
    (7.68, 8.62, G(("Dapat ", F), ("lega.", T))),
]
PANELS = [
    dict(start=8.62, end=12.80, label="sangat sesuai", title=("Sesuai untuk", "badan lesu"),
         items=[(9.22, "01", G(("Badan ", F), ("lesu", T))), (10.16, "02", G(("Sakit ", F), ("pinggang", T))),
                (10.98, "03", G(("Kurang ", F), ("tenaga", T)))]),
]
CTA = dict(at=12.84, y=1150, kicker="TAMPAL DI BELAKANG", name=[G(("Tai Chi", F)), G(("Wellness Patch", T))],
           desc=G(("Badan lesu. ", F), ("Sakit pinggang", T), (" · kurang tenaga.", F)),
           button="Tekan beg kuning", button_at=13.20)
COVERS = [  # at = masa ASAL
    dict(at=0.8, label="wellness patch", kicker="Tampal di belakang", name=[G(("Tai Chi", F)), G(("Wellness Patch", T))],
         points=[G(("Badan lesu · ", F), ("sakit pinggang", T))]),
    dict(at=30.0, label="cara guna", kicker="Dapat melegakan", name=[G(("Tai Chi", F)), G(("Wellness Patch", T))],
         points=[G(("Badan lesu · ", F), ("sakit pinggang", T)), G(("Kurang ", F), ("tenaga", T))]),
]
