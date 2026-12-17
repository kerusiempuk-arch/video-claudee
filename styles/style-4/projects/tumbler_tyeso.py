# Tumbler Tyeso / botol air 1500 ml (Drive 10wSG4P1nwhy3_95m1xloDkGFfPeqaG4u)
# Produk sama pernah diedit dalam Style 3: styles/style-3/projects/tumbler.py (Drive lain)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (7.85, 8.43),    # "okay" (semak RMS: "nak" mula 8.45)
    (11.92, 13.33),  # "okay" + "nah" sebelum "ini tangkai dia"
]
SRC_END = 21.25       # +0.35 s footage selepas "beg kuning" (kabur, bawah CTA gelap) supaya butang >= 2 s
TAIL = 1.5            # video pendek – butang CTA >= 2 s
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.32
HEAD_Y = 165          # ada ruang atas kepala
LABEL_Y = 46
PHOTO = dict(at=18.0, crop=(180, 880, 900, 700))   # botol penuh condong (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.82, [("Tumbler", 0.00, True)]),
    (2.02, [("ataupun", 0.82, False), ("botol", 1.32, False), ("air,", 1.74, True)]),
    (3.38, [("daripada", 2.04, False), ("Tyeso.", 2.52, True)]),
    # 3.40–4.24 tak jelas ("air … ni") → tiada kapsyen
    (5.30, [("Saiz", 4.28, False), ("dia", 4.54, False), ("besar.", 4.86, True)]),
    (7.10, [("1500", 6.38, True), ("ml.", 6.70, True)]),
    (7.78, [("Nak", 7.22, False), ("buka,", 7.34, False)]),
    (8.48, [("just", 7.80, False), ("kita", 7.92, False), ("klik", 8.22, True)]),
    (9.30, [("kat", 8.50, False), ("sini", 8.58, False), ("saja,", 8.82, False)]),
    (9.98, [("dia", 9.42, False), ("buka", 9.48, False)]),
    (10.60, [("dengan", 9.84, False), ("sendiri.", 10.02, True)]),
    # 10.80–11.54 "ini tang… dia" tak jelas → tiada kapsyen
    (13.40, [("Ada", 11.78, False), ("pelbagai", 11.96, False), ("saiz,", 12.68, True)]),
    (14.20, [("ada", 13.60, False), ("pelbagai", 13.72, False)]),
    (15.10, [("jenis", 14.20, False), ("warna.", 14.62, True)]),
]
HOOK = dict(end=4.26, x=300, y=30, kicker="Botol air", title="Tumbler.", title_at=0.0,
            sub=[(G(("Botol ", False), ("air", True), (",", False)), 1.32),
                 (G(("dari ", False), ("Tyeso", True), (".", False)), 2.52)])
LABELS = [  # (mula, tamat, teks)
    (4.28, 7.20, "saiz"),
    (7.22, 10.70, "cara buka"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.28, 6.36, G(("Saiz ", False), ("besar.", True))),
    (6.38, 7.20, G(("1500 ", True), ("ml.", False))),
    (7.22, 9.40, G(("Klik ", True), ("sini.", False))),
    (9.42, 10.70, G(("Buka ", False), ("sendiri.", True))),
]
PANELS = [
    dict(start=10.72, end=15.10, label="pilihan", title=("Ada", "pelbagai."),
         items=[(10.90, "01", G(("1500 ", True), ("ml", False))),
                (12.68, "02", G(("Pelbagai ", False), ("saiz", True))),
                (14.20, "03", G(("Pelbagai ", False), ("warna", True)))]),
]
CTA = dict(at=15.10, y=1150, kicker="1500 ML", name=[G(("Tumbler", False)), G(("Tyeso", True))],
           desc=G(("Klik, ", False), ("buka sendiri", True), (". Pelbagai warna.", False)),
           button="Tekan beg kuning", button_at=15.10)
COVERS = [  # at = masa ASAL
    dict(at=20.3, label="botol air", kicker="Saiz besar · 1500 ml", name=[G(("Tumbler", False)), G(("Tyeso", True))],
         points=[G(("Klik, ", False), ("buka sendiri", True)), G(("Pelbagai ", False), ("warna", True))]),
    dict(at=13.6, label="cara buka", kicker="Klik sini saja", name=[G(("Tumbler", False)), G(("Tyeso", True))],
         points=[G(("Buka ", False), ("sendiri", True))]),
]
