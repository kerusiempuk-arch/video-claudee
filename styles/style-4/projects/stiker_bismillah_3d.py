# Stiker Bismillah 3D – emas timbul (Drive 1h1xnX7G7lmBJr2tFkd2w4gXSbFwXNsYr)
# Label jenama pada balang di latar dikaburkan dahulu → build & cover guna raw_b.mp4:
#   .venv-style1/bin/python -I styles/style-4/tools/blur_label.py raw.mp4 raw_b.mp4 blur.jpg \
#     --scene 7.50,21.02,12.0:171,422,137,85:165,490,185,185 --scene 21.03,21.45,21.27:150,440,70,80:170,520,120,115
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.78),    # "dekat ini, dekat-dekat" (arahan kamera)
    (23.90, 24.62),  # "okay"
]
SRC_END = 30.85     # kepala terkeluar frame selepas ini
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 27.09
HEAD_Y = 1580         # bawah stiker (jangan tutup tulisan)
LABEL_Y = 46
CAPTION_Y = 1700
PHOTO = dict(at=3.4, crop=(0, 385, 1080, 820))   # stiker penuh hujung ke hujung
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.85, [("Stiker", 0.05, False), ("Bismillah", 0.62, True)]),
    (3.00, [("lekat", 1.92, False), ("pada", 2.70, False)]),
    (4.15, [("hendal", 3.00, False), ("motor", 3.36, True)]),
    (4.90, [("ataupun", 4.20, False), ("pada", 4.62, False)]),
    (5.85, [("dashboard", 4.90, True), ("kereta", 5.26, True)]),
    (7.20, [("pada", 5.92, False), ("cermin", 6.18, True), ("kereta", 6.48, True)]),
    (8.36, [("pada", 7.38, False), ("cermin", 7.68, True)]),
    (9.50, [("untuk", 8.36, False), ("kita", 8.56, False), ("menilik", 8.88, False)]),
    (11.20, [("pada", 9.50, False), ("pintu", 10.42, True), ("rumah", 10.80, True)]),
    (12.08, [("ataupun", 11.30, False), ("mana-mana", 11.62, False)]),
    (13.35, [("tempat", 12.08, False), ("yang", 12.40, False), ("sesuai", 12.60, True)]),
    (15.20, [("sebagai", 13.40, False), ("tanda", 13.96, False), ("peringatan", 14.44, True)]),
    (16.50, [("untuk kita", 15.22, False), ("sebelum", 15.84, False), ("nak", 16.30, False)]),
    (18.05, [("memulakan", 16.52, True), ("sesuatu", 17.00, False), ("perkara", 17.44, False)]),
    (19.02, [("Sangat", 18.10, False), ("menarik", 18.52, True)]),
    (19.85, [("dia", 19.04, False), ("3D", 19.26, True)]),
    (21.05, [("dia", 19.90, False), ("timbul", 20.14, True), ("macam ni", 20.60, False)]),
    (22.36, [("Ada", 21.18, False), ("pelbagai", 21.42, False), ("jenis", 21.90, True)]),
    (23.66, [("ada", 22.38, False), ("pelbagai", 22.62, False), ("desain", 23.12, True)]),
]
HOOK = dict(end=4.35, x=40, y=1195, kicker="Stiker islamik", title="Bismillah.", title_at=0.55,
            sub=[(G(("Lekat pada ", False), ("hendal motor", True)), 2.60)])
LABELS = [  # (mula, tamat, teks)
    (4.45, 13.35, "lekat pada"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.90, 5.80, G(("Dashboard ", False), ("kereta", True), (" ✓", False))),
    (6.45, 7.35, G(("Cermin ", False), ("kereta", True), (" ✓", False))),
    (7.68, 9.55, G(("Cermin ", False), ("menilik", True), (" ✓", False))),
    (10.40, 11.25, G(("Pintu ", False), ("rumah", True), (" ✓", False))),
    (11.62, 13.35, G(("Mana-mana ", False), ("tempat", True), (" ✓", False))),
    (13.96, 15.75, G(("Tanda ", False), ("peringatan.", True))),
    (15.84, 18.02, G(("Sebelum ", False), ("bermula.", True))),
]
PANELS = [
    dict(start=18.08, end=23.72, label="stiker ni", title=("Sangat", "menarik."),
         items=[(19.26, "01", G(("Dia ", False), ("3D", True))),
                (20.14, "02", G(("Dia ", False), ("timbul", True))),
                (21.42, "03", G(("Pelbagai ", False), ("jenis", True))),
                (22.62, "04", G(("Pelbagai ", False), ("desain", True)))]),
]
CTA = dict(at=23.76, y=1300, kicker="3D · TIMBUL", name=[G(("Stiker", False)), G(("Bismillah", True))],
           desc=G(("Pelbagai jenis. ", False), ("Pelbagai desain", True), (".", False)),
           button="Tekan beg kuning", button_at=24.60, photo_y=620)
COVERS = [  # at = masa ASAL
    dict(at=15.4, label="stiker islamik", kicker="3D · timbul", name=[G(("Stiker", False)), G(("Bismillah", True))],
         points=[G(("Motor · kereta · ", False), ("pintu rumah", True))], y=1130),
    dict(at=3.4, label="stiker 3d", kicker="Sangat menarik", name=[G(("Stiker", False)), G(("Bismillah", True))],
         points=[G(("Tanda ", False), ("peringatan", True)), G(("Pelbagai ", False), ("desain", True))], y=1130),
]
