# Stand beroda peti sejuk / mesin basuh, boleh laras (Drive 1DLQ6mqCyiLoe86Ec0FYFh-3cyi8kP_2M) — produk sama: styles/style-2 & style-3 projects/stand_peti.py
# Jenama peti sejuk di latar (ELBA) dikaburkan dahulu → raw_blur.mp4 = RAW untuk build + cover:
#   .venv-style1/bin/python -I styles/style-4/tools/blur_logo_flat.py raw.mp4 raw_blur.mp4 check.jpg --ref 30.0:125,1155,70,24 --region 0,780,700,1520 \
#     --span 3.54,4.12 --span 4.38,4.88 --span 9.75,10.32 --span 13.10,13.36 --span 24.24,25.38 --span 28.0,29.48
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.52),    # senyap awal
    (10.26, 10.90),  # bunyi stand berlaga sebelum "ini pun sama"
    (12.02, 12.80),  # "ok" selepas "sama"
    (20.22, 21.84),  # "haa" selepas "vakum"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.95          # suara tamat ~33.0; gambar diteruskan sampai hujung fail
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 27.14
HEAD_Y = 640          # kepala dekat atas, dada kosong, stand di pinggang
LABEL_Y = 730
CAPTION_Y = 1700
PHOTO = dict(at=28.6, crop=(80, 940, 960, 730))
G = lambda *p: list(p)
CAPTIONS = [
    (1.60, [("Adjustable", 0.08, True), ("stand,", 1.14, True)]),
    (2.76, [("nak", 1.60, False), ("lapik", 1.98, False)]),
    (3.78, [("peti", 2.80, True), ("sejuk", 3.10, True)]),
    (5.10, [("ataupun", 3.78, False), ("mesin", 4.26, True), ("basuh.", 4.60, True)]),
    (6.18, [("Dan", 5.12, False), ("ini", 5.40, False)]),
    (7.05, [("jarak", 6.18, False), ("kita", 6.62, False), ("boleh", 6.86, False)]),
    (7.76, [("nak", 7.06, False), ("adjust,", 7.24, True)]),
    (8.38, [("nak", 7.76, False), ("besar,", 7.90, True)]),
    (9.36, [("nak", 8.38, False), ("kecil.", 8.56, True)]),
    (10.50, [("Ini", 9.44, False), ("pun", 9.62, False), ("sama.", 9.78, True)]),
    (11.72, [("Bahagian", 10.62, False), ("bawah", 10.94, False), ("dia,", 11.38, False)]),
    (12.78, [("dia", 11.76, False), ("roda.", 12.16, True)]),
    (13.66, [("Boleh", 12.80, False), ("pusing", 12.98, True)]),
    (15.04, [("360", 13.70, True), ("darjah.", 14.40, True)]),
    (16.00, [("Dan", 15.08, False), ("ada", 15.28, False), ("juga", 15.48, False)]),
    (16.90, [("stand", 16.00, False), ("yang", 16.24, False), ("kekal,", 16.48, True)]),
    (17.80, [("dia", 16.90, False), ("vakum.", 17.08, True)]),
    (18.82, [("Boleh", 17.90, False), ("nak", 18.06, False), ("tinggi,", 18.40, True)]),
    (19.60, [("nak", 18.86, False), ("rendah.", 18.98, True)]),
    (20.70, [("Dia", 19.66, False), ("melekat.", 19.82, True)]),
    (21.80, [("Dia", 20.84, False), ("sangat", 21.06, False), ("kuat.", 21.36, True)]),
]
HOOK = dict(end=5.05, x=24, y=40, kicker="adjustable", title="Stand.", title_at=0.35,
            sub=[(G(("Peti sejuk", True)), 2.80), (G((" · ", False), ("mesin basuh", True)), 4.26)])
LABELS = [
    (6.60, 9.40, "boleh laras"),
    (11.70, 15.00, "bahagian bawah"),
]
HEADLINES = [
    (6.60, 7.74, G(("Boleh ", False), ("adjust.", True))),
    (7.76, 8.36, G(("Nak besar", False), (" ✓", True))),
    (8.38, 9.40, G(("Nak kecil", False), (" ✓", True))),
    (11.74, 12.76, G(("Ada ", False), ("roda.", True))),
    (12.80, 15.00, G(("Pusing ", False), ("360°.", True))),
    (16.00, 17.76, G(("Kaki ", False), ("vakum.", True))),
]
PANELS = [
    dict(start=17.84, end=21.84, label="kaki stand", title=("Sangat", "kuat."),
         items=[(18.10, "01", G(("Boleh ", False), ("tinggi", True))),
                (18.90, "02", G(("Boleh ", False), ("rendah", True))),
                (19.82, "03", G(("Kaki ", False), ("melekat", True)))]),
]
CTA = dict(at=21.86, y=1270, photo_y=80, photo_right=30, photo_w=310, photo_h=235,   # kanan atas: muka turun di hujung
           kicker="SANGAT KUAT", name=[G(("Stand", False)), G(("Beroda", True))],
           desc=G(("Peti sejuk & mesin basuh. ", False), ("Boleh adjust", True), (".", False)),
           button="Tekan beg kuning", button_at=23.5)
COVERS = [
    dict(at=28.6, y=520, label="boleh adjust", kicker="PETI SEJUK · MESIN BASUH", name=[G(("Stand", False)), G(("Beroda", True))],
         points=[]),
    dict(at=18.6, y=440, label="roda 360°", kicker="PETI SEJUK · MESIN BASUH", name=[G(("Stand", False)), G(("Beroda", True))],
         points=[]),
]
