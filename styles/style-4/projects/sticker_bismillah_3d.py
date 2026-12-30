# Sticker Bismillah 3D (Drive 1HsdsbScufIZn6GIkFdMTIHyWr2hcH-99)
# Label jenama pada balang di latar dikaburkan dahulu → build + cover guna raw_b2.mp4:
#   .venv-style1/bin/python -I styles/style-4/tools/blur_label.py raw.mp4 raw_b.mp4 chk.jpg \
#     --scene 0,3.4,1.5:868,665,150,215:888,728,158,180 --scene 3.4,8.1,5:850,522,120,225:840,590,156,186 \
#     --scene 8.1,12.6,10:890,275,170,230:935,360,155,185 --scene 12.6,16.9,14.5:880,500,150,160:1000,512,150,170
# Jenama pada pengisar (kiri):
#   blur_label.py raw_b.mp4 raw_b2.mp4 chk2.jpg --scene 0,4.5,2.5:100,955,110,180:-4,962,125,80
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (8.08, 8.56),    # okey
]
SRC_END = 16.90      # lepas ni tangan turun, kamera beralih
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.6
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 15.52
HEAD_Y = 1150         # dada (baju hitam) – dinding kuning-hijau di atas kepala buat teks hijau hilang
LABEL_Y = 46
CAPTION_Y = 1780      # bawah sticker (jangan tutup tulisan)
PHOTO = dict(at=5.2, crop=(440, 1255, 480, 360))   # tulisan penuh, tajam
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.62, [("Sticker", 0.10, False), ("Bismillah", 0.62, True)]),
    (2.96, [("lekat", 1.90, False), ("pada", 2.14, False), ("motor", 2.40, True)]),
    (4.66, [("ataupun", 2.96, False), ("pada", 3.84, False), ("kereta", 4.12, True)]),
    (5.80, [("ataupun", 4.66, False), ("di", 5.10, False), ("cermin", 5.26, True)]),
    (6.95, [("ataupun", 5.80, False), ("pintu", 6.12, True), ("rumah", 6.42, True)]),
    (7.92, [("Sangat", 6.98, False), ("menarik", 7.28, True)]),
    (8.80, [("Dia", 7.94, False), ("3D", 8.08, True)]),
    (10.25, [("Ada", 8.86, False), ("pelbagai", 9.04, False), ("design", 9.50, True)]),
    (12.05, [("ada", 10.32, False), ("pelbagai", 10.42, False), ("bentuk", 11.24, True)]),
]
HOOK = dict(end=4.64, x=40, y=40, kicker="Sticker", title="Bismillah.", title_at=0.30,
            sub=[(G(("Lekat pada ", False), ("motor", True)), 2.40), (G((" · ", False), ("kereta", True)), 4.12)])
LABELS = [(5.10, 6.92, "lekat pada")]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.10, 6.08, G(("Cermin", False), (" ✓", True))),
    (6.12, 6.95, G(("Pintu ", False), ("rumah", True), (" ✓", True))),
]
PANELS = [
    dict(start=6.98, end=12.08, label="sticker ni", title=("Sangat", "menarik."),
         items=[(8.08, "01", G(("Tulisan ", False), ("3D", True))),
                (9.50, "02", G(("Pelbagai ", False), ("design", True))),
                (11.24, "03", G(("Pelbagai ", False), ("bentuk", True)))]),
]
CTA = dict(at=12.10, y=975, kicker="MOTOR · KERETA · RUMAH", name=[G(("Sticker", False)), G(("Bismillah", True))],
           desc=G(("3D", True), (" · pelbagai design", False)), button="Tekan beg kuning", button_at=12.40, photo_y=665, photo_h=235)
COVERS = [  # at = masa ASAL
    dict(at=16.1, label="sticker 3d", kicker="Motor · kereta · rumah", name=[G(("Sticker", False)), G(("Bismillah", True))],
         points=[], y=940),
    dict(at=2.8, label="sticker 3d", kicker="Cermin · pintu rumah", name=[G(("Sticker", False)), G(("Bismillah", True))],
         points=[], y=1010),
]
