# Pelekat Serangga (Drive 1eU2mQhFUl7qtQVpO_DXJlHWcP5TY2_Hg)
REMOVE = [
    (8.32, 8.72),    # "pokok" kedua (gagap) – simpan "pokok" pertama yang lengkap
    (19.84, 21.44),  # "yang mengganggu pokok kita," – ulang, simpan "yang mengganggu pokok sayur ke"
    (12.04, 12.60),  # bunyi pendek sebelum "Ini lubang"
    (17.56, 18.04),  # "okey"/bunyi sebelum "Serangga"
]
TAIL = 1.0
PUNCH_Y = 0.25
END = 25.73
HEAD_Y = 80           # kepala dekat atas, sedikit ruang
LABEL_Y = 46
PHOTO = dict(at=20.0, crop=(40, 790, 1000, 750))   # dua keping pelekat kuning dibuka (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [
    (1.46, [("Pelekat", 0.00, True), ("serangga", 0.40, False), ("buah.", 0.92, False)]),
    (2.98, [("Ini", 1.86, False), ("dia", 1.96, False), ("gam", 2.10, True), ("dia.", 2.58, False)]),
    (4.10, [("Depan", 3.06, True), ("dan", 3.32, False), ("belakang,", 3.46, True)]),
    (5.14, [("dia", 4.28, False), ("akan", 4.30, False), ("melekat.", 4.50, True)]),
    (6.50, [("Siap", 5.26, False), ("bagi", 5.46, False), ("tali", 5.78, True), ("lagi.", 6.12, False)]),
    (7.84, [("Gantung", 6.62, False), ("pada", 7.02, False), ("pokok.", 7.30, True)]),
    (9.36, [("Contoh,", 7.82, False), ("tanam", 8.28, False), ("pokok", 8.50, False), ("sayur", 8.80, True), ("ke,", 9.22, False)]),
    (10.82, [("pokok", 9.40, False), ("mangga", 9.70, True), ("ke", 10.14, False), ("apa", 10.32, False), ("semua.", 10.42, False)]),
    (11.98, [("Ini", 11.08, False), ("lubang", 11.18, True), ("dia", 11.62, False), ("ni.", 11.84, False)]),
    (13.44, [("Kita", 12.44, False), ("ikat", 12.64, False), ("tali", 12.98, True)]),
    (14.12, [("pada", 13.44, False), ("lubang", 13.64, False), ("ni,", 14.02, False)]),
    (15.04, [("kita", 14.14, False), ("gantung.", 14.36, True)]),
    (16.18, [("Serangga", 15.44, True), ("ke,", 15.96, False)]),
    (17.30, [("apa-apa", 16.38, False), ("yang", 16.64, False), ("mengganggu", 16.84, False)]),
    (18.38, [("pokok", 17.30, False), ("sayur", 17.64, True), ("ke.", 18.14, False)]),
    (19.30, [("Ini", 18.64, False), ("senang.", 18.92, True)]),
    (20.40, [("Tanpa", 19.40, False), ("bahan", 19.68, False), ("kimia,", 19.92, True)]),
    (21.94, [("tanpa", 20.56, False), ("racun", 20.80, True), ("berbahaya.", 21.22, False)]),
]
HOOK = dict(end=2.98, x=40, y=640, kicker="Untuk pokok", title="Pelekat.", title_at=0.0,
            sub=[(G(("Serangga ", False), ("buah", True)), 0.40),
                 (G((" · ada ", False), ("gam", True)), 2.10)])
LABELS = [  # (mula, tamat, teks)
    (4.28, 6.55, "gam dia"),
    (8.28, 10.85, "pokok"),
    (11.08, 15.10, "cara guna"),
]
HEADLINES = [
    (3.06, 4.24, G(("Depan & ", False), ("belakang", True))),
    (4.28, 5.20, G(("Dia ", False), ("melekat.", True))),
    (5.26, 6.55, G(("Siap ", False), ("tali.", True))),
    (6.62, 8.24, G(("Gantung ", False), ("pokok", True))),
    (8.28, 9.36, G(("Pokok ", False), ("sayur", True), (" ✓", False))),
    (9.40, 10.85, G(("Pokok ", False), ("mangga", True), (" ✓", False))),
    (11.08, 12.40, G(("Ada ", False), ("lubang", True))),
    (12.44, 14.12, G(("Ikat ", False), ("tali", True))),
    (14.14, 15.15, G(("Terus ", False), ("gantung.", True))),
    (15.44, 16.34, G(("Serangga", True), (" ✗", False))),
    (16.38, 18.50, G(("Ganggu ", False), ("pokok", True), (" ✗", False))),
]
PANELS = [
    dict(start=18.60, end=22.05, label="pelekat serangga", title=("Ini", "senang."),
         items=[(19.40, "01", G(("Tanpa bahan ", False), ("kimia", True))),
                (20.56, "02", G(("Tanpa ", False), ("racun", True))),
                (21.22, "03", G(("Gam ", False), ("dua belah", True)))]),
]
CTA = dict(at=22.12, y=1150, kicker="TANPA RACUN", name=[G(("Pelekat", False)), G(("Serangga", True))],
           desc=G(("Gam depan & belakang. ", False), ("Siap tali", True), (".", False)),
           button="Tekan beg kuning", button_at=23.20)
COVERS = [
    dict(at=20.0, label="untuk pokok", kicker="Tanpa racun", name=[G(("Pelekat", False)), G(("Serangga", True))],
         points=[G(("Gam ", False), ("depan & belakang", True)), G(("Siap ", False), ("tali", True))]),
    dict(at=28.0, label="pelekat serangga", kicker="Gantung pada pokok", name=[G(("Pelekat", False)), G(("Serangga", True))],
         points=[G(("Tanpa bahan ", False), ("kimia", True))]),
]
