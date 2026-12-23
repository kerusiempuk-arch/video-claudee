# Stiker Jimny 4Sport (Drive 1HzVO45UJQMm7kwmhIH5CgbjrKouchkft)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 0.50),      # senyap sebelum "Stiker"
    (2.34, 4.03),     # bunyi angin + "okay" selepas "Sport"
    (6.42, 7.14),     # "tu" tergantung antara dua jeda ("geng-geng Jimny … tu … pakai")
    (10.73, 11.36),   # "okay" + jeda sebelum "Nak pasang pun senang"
]
TAIL = 1.1
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 12.62
HEAD_Y = 800          # berdiri, kepala dekat atas frame → tajuk di dada
LABEL_Y = 46
CAPTION_Y = 1640      # bawah stiker (dipegang di pinggang)
PHOTO = dict(at=14.0, crop=(80, 1090, 920, 690))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.80, [("Stiker", 0.05, True), ("Jimny", 0.86, True), ("4Sport", 1.48, False)]),
    (2.72, [("Sangat", 1.90, False), ("cantik", 2.18, True)]),
    (4.22, [("Yang", 2.80, False), ("geng-geng", 3.26, False), ("Jimny", 3.62, True)]),
    (5.66, [("pakai", 4.30, False), ("stiker", 4.64, True), ("ni", 5.14, False)]),
    (7.05, [("nampak", 5.68, False), ("lagi", 6.32, False), ("menarik", 6.54, True)]),
    (7.92, [("lagi", 7.10, False), ("bergaya", 7.24, True)]),
    (9.30, [("Nak", 8.04, False), ("pasang", 8.24, False), ("pun", 8.66, False), ("senang", 8.80, True)]),
]
HOOK = dict(end=1.86, x=40, y=60, kicker="Untuk geng Jimny", title="Stiker.", title_at=0.05,
            sub=[(G(("Jimny ", True), ("4Sport", False)), 0.86)])
LABELS = [  # (mula, tamat, teks)
    (2.80, 4.24, "sesuai untuk"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (1.90, 2.76, G(("Sangat ", False), ("cantik.", True))),
    (2.80, 4.24, G(("Geng ", False), ("Jimny", True), (" ✓", False))),
]
PANELS = [
    dict(start=4.28, end=9.32, label="pakai stiker ni", title=("Lagi", "bergaya."),
         items=[(5.68, "01", G(("Nampak ", False), ("menarik", True))),
                (7.24, "02", G(("Lagi ", False), ("bergaya", True))),
                (8.24, "03", G(("Senang ", False), ("pasang", True)))]),
]
CTA = dict(at=9.36, y=870, kicker="DESAIN SANGAT MENARIK", name=[G(("Stiker", False)), G(("Jimny 4Sport", True))],
           desc=G(("Nampak bergaya. ", False), ("Senang pasang", True), (".", False)),
           button="Tekan beg kuning", button_at=10.40)
COVERS = [  # at = masa ASAL
    dict(at=5.0, y=1180, label="geng jimny", kicker="4Sport", name=[G(("Stiker", False)), G(("Jimny", True))],
         points=[G(("Senang ", False), ("pasang", True))]),
    dict(at=14.0, y=720, label="4sport", kicker="Lagi bergaya", name=[G(("Stiker", False)), G(("Jimny", True))],
         points=[G(("Desain ", False), ("menarik", True))]),
]
