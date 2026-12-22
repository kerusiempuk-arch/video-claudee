# Lighter USB – video 3, banding lighter biasa (Drive 11pegGM07ZjwLW5HB3NOXnjJy6qk8CGku)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (11.54, 12.24),  # "okey"
    (14.94, 15.88),  # "okey" + senyap
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 18.52
HEAD_Y = 1450         # muka penuh di atas + lighter dipegang di dada → tajuk di bawah produk
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=19.2, crop=(500, 600, 560, 430))   # lighter emas di tangan (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.60, [("Dua-dua", 0.04, False), ("ni", 0.82, False), ("lighter.", 0.90, True)]),
    (2.64, [("Ini", 1.80, False), ("lighter", 2.08, False)]),
    (3.45, [("yang", 2.64, False), ("biasa.", 2.72, True)]),
    # 3.58–4.62 "Ini … gas" tak jelas → tiada kapsyen (tunggu owner sahkan)
    (5.65, [("Udara", 4.74, False), ("berangin,", 5.02, True)]),
    (7.20, [("tangan", 5.78, False), ("basah", 5.98, True), ("bermasalah.", 6.40, False)]),
    (8.10, [("Dia", 7.30, False), ("tak", 7.40, False), ("akan", 7.58, False), ("hidup.", 7.70, True)]),
    (9.10, [("Ini", 8.28, False), ("semua", 8.58, False), ("tu", 8.84, False)]),
    (9.95, [("tak", 9.12, False), ("ada", 9.22, False), ("masalah.", 9.38, True)]),
    (10.62, [("Nak", 10.06, False), ("buka,", 10.18, True)]),
    (11.75, [("tolak", 10.66, False), ("ke", 10.86, False), ("belakang", 11.06, True), ("saja,", 11.38, False)]),
    (12.60, [("dia", 11.92, False), ("akan", 11.98, False), ("hidup.", 12.14, True)]),
    (13.68, [("Senang", 12.66, False), ("dibawa.", 13.04, True)]),
    (15.05, [("Desain", 13.72, False), ("terbaru.", 14.28, True)]),
    (16.26, [("Kaler", 15.06, False), ("pun", 15.32, False), ("sangat", 15.52, False), ("menarik.", 15.76, True)]),
]
HOOK = dict(end=2.55, x=440, y=110, kicker="Dua-dua ni", title="Lighter.", title_at=0.0,
            sub=[(G(("Yang ", False), ("mana", True), (" lebih senang?", False)), 0.90)])
LABELS = [  # (mula, tamat, teks)
    (2.64, 8.15, "lighter biasa"),
    (8.28, 12.60, "lighter usb"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.64, 4.66, G(("Yang ", False), ("biasa.", True))),
    (4.74, 5.70, G(("Angin", True), (" ✗", False))),
    (5.78, 7.22, G(("Tangan ", False), ("basah", True), (" ✗", False))),
    (7.30, 8.15, G(("Tak ", False), ("hidup", True), (" ✗", False))),
    (8.28, 9.98, G(("Tak ada ", False), ("masalah.", True))),
    (10.06, 11.84, G(("Tolak ke ", False), ("belakang", True))),
    (11.92, 12.60, G(("Terus ", False), ("hidup", True), (" ✓", False))),
]
PANELS = [
    dict(start=12.66, end=16.26, label="kelebihan", title=("Sangat", "menarik."),
         items=[(12.95, "01", G(("Senang ", False), ("dibawa", True))),
                (13.72, "02", G(("Desain ", False), ("terbaru", True))),
                (15.06, "03", G(("Kaler ", False), ("menarik", True)))]),
]
CTA = dict(at=16.28, y=1150, kicker="TANPA GAS", name=[G(("Lighter", False)), G(("USB", True))],
           desc=G(("Tolak ke belakang, ", False), ("terus hidup", True), (".", False)),
           button="Tekan beg kuning", button_at=16.48, photo_y=1040)   # 680 tutup lighter dipegang
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = lampu menyala
    dict(at=19.7, label="tanpa gas", kicker="Desain terbaru", name=[G(("Lighter", False)), G(("USB", True))],
         points=[G(("Senang ", False), ("dibawa", True)), G(("Tolak, terus ", False), ("hidup", True))]),
    dict(at=14.4, label="lighter usb", kicker="Tak takut angin", name=[G(("Lighter", False)), G(("USB", True))],
         points=[G(("Tolak, terus ", False), ("hidup", True))]),
]
