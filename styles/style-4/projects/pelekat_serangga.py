# Pelekat Serangga (Drive 1eU2mQhFUl7qtQVpO_DXJlHWcP5TY2_Hg)
REMOVE = [
    (7.82, 8.42),    # "pokok," gagap
    (19.84, 21.44),  # "yang mengganggu pokok kita," – ulang, simpan "yang mengganggu pokok sayur ke"
    (12.04, 12.60),  # bunyi pendek sebelum "Ini lubang"
    (17.56, 18.04),  # "okey"/bunyi sebelum "Serangga"
]
TAIL = 1.0
PUNCH_Y = 0.25
END = 25.53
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
    (7.64, [("Gantung", 6.62, False), ("pada", 7.02, False), ("pokok.", 7.30, True)]),
    (9.16, [("Contoh,", 7.62, False), ("tanam", 8.08, False), ("pokok", 8.30, False), ("sayur", 8.60, True), ("ke,", 9.02, False)]),
    (10.62, [("pokok", 9.20, False), ("mangga", 9.50, True), ("ke", 9.94, False), ("apa", 10.12, False), ("semua.", 10.22, False)]),
    (11.78, [("Ini", 10.88, False), ("lubang", 10.98, True), ("dia", 11.42, False), ("ni.", 11.64, False)]),
    (13.24, [("Kita", 12.24, False), ("ikat", 12.44, False), ("tali", 12.78, True)]),
    (13.92, [("pada", 13.24, False), ("lubang", 13.44, False), ("ni,", 13.82, False)]),
    (14.84, [("kita", 13.94, False), ("gantung.", 14.16, True)]),
    (15.98, [("Serangga", 15.24, True), ("ke,", 15.76, False)]),
    (17.10, [("apa-apa", 16.18, False), ("yang", 16.44, False), ("mengganggu", 16.64, False)]),
    (18.18, [("pokok", 17.10, False), ("sayur", 17.44, True), ("ke.", 17.94, False)]),
    (19.10, [("Ini", 18.44, False), ("senang.", 18.72, True)]),
    (20.20, [("Tanpa", 19.20, False), ("bahan", 19.48, False), ("kimia,", 19.72, True)]),
    (21.74, [("tanpa", 20.36, False), ("racun", 20.60, True), ("berbahaya.", 21.02, False)]),
]
HOOK = dict(end=2.98, x=40, y=640, kicker="Untuk pokok", title="Pelekat.", title_at=0.0,
            sub=[(G(("Serangga ", False), ("buah", True)), 0.40),
                 (G((" · ada ", False), ("gam", True)), 2.10)])
LABELS = [  # (mula, tamat, teks)
    (4.28, 6.55, "gam dia"),
    (8.08, 10.65, "pokok"),
    (10.88, 14.90, "cara guna"),
]
HEADLINES = [
    (3.06, 4.24, G(("Depan & ", False), ("belakang", True))),
    (4.28, 5.20, G(("Dia ", False), ("melekat.", True))),
    (5.26, 6.55, G(("Siap ", False), ("tali.", True))),
    (6.62, 8.04, G(("Gantung ", False), ("pokok", True))),
    (8.08, 9.16, G(("Pokok ", False), ("sayur", True), (" ✓", False))),
    (9.20, 10.65, G(("Pokok ", False), ("mangga", True), (" ✓", False))),
    (10.88, 12.20, G(("Ada ", False), ("lubang", True))),
    (12.24, 13.92, G(("Ikat ", False), ("tali", True))),
    (13.94, 14.95, G(("Terus ", False), ("gantung.", True))),
    (15.24, 16.14, G(("Serangga", True), (" ✗", False))),
    (16.18, 18.30, G(("Ganggu ", False), ("pokok", True), (" ✗", False))),
]
PANELS = [
    dict(start=18.40, end=21.85, label="pelekat serangga", title=("Ini", "senang."),
         items=[(19.20, "01", G(("Tanpa bahan ", False), ("kimia", True))),
                (20.36, "02", G(("Tanpa ", False), ("racun", True))),
                (21.02, "03", G(("Gam ", False), ("dua belah", True)))]),
]
CTA = dict(at=21.92, y=1150, kicker="TANPA RACUN", name=[G(("Pelekat", False)), G(("Serangga", True))],
           desc=G(("Gam depan & belakang. ", False), ("Siap tali", True), (".", False)),
           button="Tekan beg kuning", button_at=23.00)
COVERS = [
    dict(at=20.0, label="untuk pokok", kicker="Tanpa racun", name=[G(("Pelekat", False)), G(("Serangga", True))],
         points=[G(("Gam ", False), ("depan & belakang", True)), G(("Siap ", False), ("tali", True))]),
    dict(at=28.0, label="pelekat serangga", kicker="Gantung pada pokok", name=[G(("Pelekat", False)), G(("Serangga", True))],
         points=[G(("Tanpa bahan ", False), ("kimia", True))]),
]
