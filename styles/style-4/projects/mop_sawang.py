# Mop sawang labah-labah (Drive 1bir9hGoUyJRAvw01hYOKdW2RHwsh_WtK)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.00),    # "aaa" + senyap
    (21.26, 21.84),  # bunyi pendek antara "steel" … "Berminat" (tiada perkataan dlm transkrip ASAL)
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 19.90
HEAD_Y = 120
LABEL_Y = 46
PHOTO = dict(at=16.5, crop=(80, 860, 920, 720))   # kepala mop di tangan (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.72, [("Nak", 0.00, False), ("lap", 0.54, False)]),
    (1.62, [("sawang", 0.74, True), ("labah-labah", 0.96, True)]),
    (2.74, [("menggunakan", 1.62, False)]),
    (3.58, [("mop", 2.74, True), ("ni.", 3.18, False)]),
    (4.18, [("Tengok.", 3.92, False)]),
    (5.00, [("Sangat", 4.18, False), ("tinggi,", 4.48, True)]),
    (5.50, [("panjang.", 5.04, True)]),
    (6.42, [("Kita", 6.00, False), ("boleh", 6.14, False)]),
    (7.16, [("nak", 6.42, False), ("bengkok", 6.88, True)]),
    (7.74, [("macam", 7.16, False), ("ni", 7.38, False)]),
    (8.90, [("ataupun", 7.74, False), ("macam", 8.18, False), ("ni.", 8.44, False)]),
    (10.18, [("180", 9.02, True), ("darjah.", 9.50, False)]),
    # 10.34–12.56 "Bagi yang tepi, dia ada …-… macam ni" – tak jelas, tiada kapsyen
    (13.00, [("Tengah,", 12.68, False)]),
    (13.80, [("dia", 13.08, False), ("macam", 13.18, False), ("span.", 13.42, True)]),
    (14.94, [("Dia", 13.98, False), ("sangat", 14.16, False), ("panjang,", 14.40, True)]),
    (15.90, [("stainless", 15.20, True), ("steel.", 15.38, True)]),
]
HOOK = dict(end=3.70, x=330, y=110, kicker="Sawang labah-labah", title="Mop.", title_at=0.0,
            sub=[(G(("Lap ", False), ("sawang", True), (",", False)), 0.74),
                 (G(("guna ", False), ("mop", True), (" ni.", False)), 2.74)])
LABELS = [  # (mula, tamat, teks)
    (3.84, 5.95, "batang mop"),
    (6.00, 10.20, "kepala mop"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.84, 5.02, G(("Sangat ", False), ("tinggi.", True))),
    (5.04, 5.95, G(("Panjang.", True))),
    (6.00, 8.95, G(("Boleh ", False), ("bengkok.", True))),
    (9.02, 10.25, G(("180", True), (" darjah", False))),
]
PANELS = [
    dict(start=10.34, end=16.00, label="mop sawang", title=("Mop", "sawang."),
         items=[(12.68, "01", G(("Tengah ", False), ("span", True))),
                (14.16, "02", G(("Sangat ", False), ("panjang", True))),
                (15.20, "03", G(("Stainless ", True), ("steel", False)))]),
]
CTA = dict(at=16.18, y=1150, kicker="SAWANG LABAH-LABAH", name=[G(("Mop", False)), G(("Sawang", True))],
           desc=G(("Sangat panjang. ", False), ("Stainless steel", True), (".", False)),
           button="Tekan beg kuning", button_at=17.28)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=15.6, label="sawang labah-labah", kicker="Sangat panjang", name=[G(("Mop", False)), G(("Sawang", True))],
         points=[G(("Boleh ", False), ("bengkok", True)), G(("Stainless ", True), ("steel", False))]),
    dict(at=6.5, label="mop sawang", kicker="Sangat tinggi", name=[G(("Mop", False)), G(("Sawang", True))],
         points=[G(("Lap ", False), ("sawang", True), (" labah-labah", False))]),
]
