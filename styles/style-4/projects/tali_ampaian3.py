# Tali ampaian berlubang 3 (Drive 1y-4yTclB2WpQS_kagZNFIRTp6DGHfobo)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.37),    # "haa"
    (1.45, 3.84),    # "haa, tengok" + "walaupun pa-" tergantung (diulang penuh selepasnya)
    (7.42, 7.75),    # "haa"
    (9.52, 9.97),    # "haa"
    (11.86, 12.97),  # senyap + "haa"
    (16.72, 17.47),  # "okay"
    (22.35, 23.98),  # senyap (kamera berpusing)
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25
BRIGHTEN = None      # RAW = raw_b.mp4 (styles/style-4/tools/prep_bright.sh raw.mp4 raw_b.mp4) – 30 fps + bahagian gelap dicerahkan

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.93
HEAD_Y = 150          # ruang bumbung kosong atas kepala
LABEL_Y = 46
PHOTO = dict(file="styles/style-1/projects/tali_ampai_lubang_assets/berlubang.jpg")
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.06, [("Tali", 0.00, False), ("ampaian", 0.30, True)]),
    (2.50, [("Walaupun", 1.14, False), ("pakaian", 1.58, False), ("banyak,", 2.08, True)]),
    (3.50, [("dia", 2.52, False), ("tak", 2.72, False), ("merapat", 2.92, True)]),
    (4.22, [("sebabnya", 3.52, False)]),
    (5.50, [("hanger", 4.26, True), ("dia", 4.66, False), ("berada", 4.88, False), ("dalam", 5.26, False)]),
    (6.42, [("lubang", 5.52, True), ("dia", 6.04, False), ("ni.", 6.20, False)]),
    (7.42, [("Jadinya", 6.45, False), ("pakaian", 6.87, False)]),
    (8.30, [("cepat", 7.44, False), ("kering.", 7.83, True)]),
    (9.90, [("Berbanding", 8.36, False), ("tali", 8.84, False), ("yang", 9.10, False), ("ini,", 9.30, False)]),
    (10.66, [("ini", 9.96, False), ("aku", 10.20, False), ("pakai", 10.40, False)]),
    (12.00, [("tali", 10.68, False), ("yang", 11.08, False), ("biasa", 11.22, False), ("saja.", 11.66, False)]),
    (13.35, [("Kalau", 12.14, False), ("tali", 12.38, False), ("menggelenduk,", 12.72, False)]),
    (14.55, [("dia", 13.37, False), ("akan", 13.54, False), ("merapat.", 13.74, False)]),
    (15.70, [("Jadinya", 14.72, False), ("pakaian", 15.06, False)]),
    (16.90, [("lagi", 15.72, False), ("susah", 15.98, False), ("nak", 16.32, False), ("kering.", 16.48, True)]),
    (18.70, [("Ini", 17.05, False), ("nak", 17.42, False), ("pasang", 17.65, False), ("pun", 18.04, False), ("senang.", 18.18, True)]),
]
HOOK = dict(end=2.46, x=40, y=60, kicker="Tali berlubang", title="Ampaian.", title_at=0.25,
            sub=[(G(("Pakaian ", False), ("banyak?", True)), 1.50)])
LABELS = [  # (mula, tamat, teks)
    (2.50, 4.22, "tali berlubang"),
    (8.36, 9.90, "berbanding"),
    (12.14, 16.90, "tali biasa"),
    (17.05, 18.68, "tali berlubang"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.52, 4.22, G(("Tak ", False), ("merapat", True), (" ✓", False))),
    (9.96, 12.05, G(("Tali ", False), ("biasa", True))),
    (12.38, 13.35, G(("Menggelenduk", True), (" ✗", False))),
    (13.40, 14.65, G(("Akan ", False), ("merapat", True), (" ✗", False))),
    (15.72, 16.90, G(("Susah ", False), ("kering", True), (" ✗", False))),
    (17.42, 18.68, G(("Senang ", False), ("pasang", True), (" ✓", False))),
]
PANELS = [  # tajuk = hasil, item = sebabnya
    dict(start=4.24, end=8.32, label="tali berlubang", title=("Cepat", "kering."),
         items=[(4.75, "01", G(("Hanger dalam ", False), ("lubang", True))),
                (5.75, "02", G(("Tak ", False), ("merapat", True))),
                (6.87, "03", G(("Walaupun pakaian ", False), ("banyak", True)))]),
]
CTA = dict(at=18.71, y=1150, kicker="TALI BERLUBANG", name=[G(("Tali", False)), G(("Ampaian", True))],
           desc=G(("Hanger tak merapat. ", False), ("Cepat kering", True), (".", False)),
           button="Tekan beg kuning", button_at=19.5)
COVERS = [  # at = masa ASAL
    dict(at=28.6, label="tali berlubang", kicker="Cepat kering", name=[G(("Tali", False)), G(("Ampaian", True))],
         points=[G(("Hanger ", False), ("tak merapat", True)), G(("Senang ", False), ("pasang", True))]),
    dict(at=24.9, label="tali berlubang", kicker="Senang pasang", name=[G(("Tali", False)), G(("Ampaian", True))],
         points=[G(("Pakaian ", False), ("cepat kering", True))]),
]
