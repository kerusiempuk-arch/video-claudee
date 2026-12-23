# Stiker Hilux (Drive 1M2xP97KF1Ldu3Q-V8Gued80bGwUdKxmn)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (10.10, 10.55),  # jeda + "okay" (sebelum "harga" – jangan lewat 10.55)
    (11.68, 12.10),  # jeda
    (13.88, 14.05),  # jeda
]
SRC_END = 18.50
TAIL = 1.1
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.22
HEAD_Y = 80
LABEL_Y = 46
CAPTION_Y = 1700      # bawah stiker putih
PHOTO = dict(at=2.5, crop=(0, 600, 1080, 820))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (1.20, [("Stiker", 0.15, False), ("Hilux", 0.68, True)]),
    (2.76, [("pasang", 1.28, False), ("pada", 2.10, False), ("kanan", 2.46, True)]),
    (3.38, [("dan", 2.78, False), ("kiri", 2.96, True)]),
    (4.42, [("body", 3.40, False), ("kereta", 3.94, True)]),
    (5.48, [("sangat", 4.46, False), ("menarik", 5.04, True)]),
    (6.55, [("stiker", 5.52, False), ("ni", 6.00, False)]),
    (8.15, [("Pasang", 6.86, False), ("ni", 7.12, False), ("nampak", 7.30, False)]),
    (8.93, [("kenderaan", 8.20, False), ("kita", 8.70, False)]),
    (9.85, [("nampak", 8.95, False), ("lebih", 9.26, False), ("garang", 9.50, True)]),
    (11.03, [("harga", 9.87, False), ("pun", 10.26, False), ("sangat", 10.41, False), ("murah", 10.64, True)]),
    (11.74, [("Nak", 11.07, False), ("pasang", 11.24, False), ("pun", 11.62, False)]),
    (12.75, [("senang", 11.76, True), ("saja", 12.14, False)]),
    (13.66, [("Sekali", 12.86, False), ("beli", 13.12, False), ("dapat", 13.42, False)]),
    (14.72, [("kanan", 13.68, True), ("dan", 14.12, False), ("kiri", 14.28, True)]),
]
HOOK = dict(end=4.40, x=40, y=40, kicker="Stiker body kereta", title="Hilux.", title_at=0.30,
            sub=[(G(("Pasang ", False), ("kanan", True)), 1.28),
                 (G(("dan ", False), ("kiri", True), (".", False)), 2.78)])
LABELS = []
HEADLINES = [
    (4.46, 6.82, G(("Sangat ", False), ("menarik.", True))),
    (12.86, 14.72, G(("Dapat ", False), ("kanan & kiri", True))),
]
PANELS = [
    dict(start=6.86, end=12.78, label="bila dah pasang", title=("Nampak lebih", "garang."),
         items=[(8.20, "01", G(("Kanan ", False), ("& kiri", True))), (10.41, "02", G(("Harga ", False), ("murah", True))),
                (11.24, "03", G(("Senang ", False), ("pasang", True)))]),
]
CTA = dict(at=14.75, y=1150, kicker="KANAN & KIRI", name=[G(("Stiker", False)), G(("Hilux", True))],
           desc=G(("Harga murah. ", False), ("Senang pasang", True), (".", False)),
           button="Tekan beg kuning", button_at=14.95)
COVERS = [  # at = masa ASAL
    dict(at=2.5, label="stiker body", kicker="Nampak lebih garang", name=[G(("Stiker", False)), G(("Hilux", True))],
         points=[G(("Dapat ", False), ("kanan & kiri", True))]),
    dict(at=8.6, label="senang pasang", kicker="Kanan & kiri", name=[G(("Stiker", False)), G(("Hilux", True))],
         points=[G(("Harga ", False), ("murah", True))]),
]
