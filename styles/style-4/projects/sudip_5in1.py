# Set Sudip 5pcs (Drive 1pJxSJdfbPjdQdcOsMdGcGJztSkWe_Obw)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (13.40, 14.06),  # "okay" sebelum "Pemegang"
    (15.95, 16.45),  # jeda sebelum "Dia tak berkarat"
    (18.00, 19.08),  # senyap + "okay" sebelum "Harga"
    (10.14, 10.62),  # jeda antara "sayur" … "untuk nak kacau nasi"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 18.44
HEAD_Y = 660          # kepala di atas frame (shot dekat) → tajuk di dada, atas sudip
LABEL_Y = 46
CAPTION_Y = 1480
PHOTO = dict(at=20.5, crop=(140, 640, 840, 640))   # 5 sudip dikembangkan (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [
    (1.45, [("5", 0.00, True), ("pcs", 0.50, True), ("dalam", 0.92, False)]),
    (2.48, [("satu", 1.40, False), ("harga.", 1.72, False)]),
    (3.42, [("5", 2.52, True), ("in", 2.74, True), ("1.", 3.00, True)]),
    (4.44, [("Ini", 3.46, False), ("sudip.", 3.92, True)]),
    (5.62, [("Pelbagai", 4.48, False), ("jenis", 4.88, True), ("sudip.", 5.10, False)]),
    (7.10, [("Untuk", 5.64, False), ("goreng", 6.20, True), ("lauk,", 6.58, False)]),
    (8.90, [("untuk", 7.32, False), ("kacau", 7.76, False), ("sayur,", 8.08, True)]),
    (10.50, [("untuk", 9.04, False), ("kacau", 9.32, False), ("nasi,", 9.64, True)]),
    (11.30, [("semua", 10.64, False), ("boleh.", 10.86, True)]),
    (12.24, [("Pemegang", 11.34, True), ("dia", 11.76, False), ("pun", 11.98, False)]),
    (13.20, [("sangat", 12.24, False), ("selesa.", 12.60, True)]),
    (14.66, [("Dia", 13.30, False), ("tak", 13.58, False), ("berkarat.", 13.82, True)]),
    (15.95, [("Harga", 14.70, False), ("sangat", 14.98, False), ("murah.", 15.40, True)]),
]
HOOK = dict(end=3.42, x=40, y=110, kicker="Set Sudip 5pcs", title="Sudip.", title_at=0.2,
            sub=[(G(("5 pcs ", True), ("satu harga", False)), 0.0),
                 (G((" · 5 ", False), ("in 1", True), (".", False)), 2.52)])
LABELS = [
    (3.46, 10.60, "pelbagai jenis"),
]
HEADLINES = [
    (3.46, 5.62, G(("Pelbagai ", False), ("jenis", True))),
    (5.64, 7.30, G(("Goreng ", False), ("lauk", True), (" ✓", False))),
    (7.32, 9.02, G(("Kacau ", False), ("sayur", True), (" ✓", False))),
    (9.04, 10.62, G(("Kacau ", False), ("nasi", True), (" ✓", False))),
    (10.64, 11.30, G(("Semua ", False), ("boleh.", True))),
]
PANELS = [
    dict(start=11.34, end=15.95, label="kelebihan", title=("Sangat", "selesa."),
         items=[(11.34, "01", G(("Pemegang ", False), ("selesa", True))),
                (13.58, "02", G(("Tak ", False), ("berkarat", True))),
                (14.70, "03", G(("Harga ", False), ("murah", True)))]),
]
CTA = dict(at=16.00, y=1150, kicker="5 IN 1 SATU HARGA", name=[G(("Set Sudip", False)), G(("5pcs", True))],
           desc=G(("Pelbagai jenis. ", False), ("Tak berkarat", True), (".", False)),
           button="Tekan beg kuning", button_at=16.30)
COVERS = [
    dict(at=20.5, label="5 pcs satu harga", kicker="Pelbagai jenis", name=[G(("Set Sudip", False)), G(("5pcs", True))],
         points=[G(("Tak ", False), ("berkarat", True)), G(("Pemegang ", False), ("selesa", True))]),
    dict(at=14.8, label="set sudip", kicker="Pemegang selesa", name=[G(("Set Sudip", False)), G(("5pcs", True))],
         points=[G(("Harga ", False), ("murah", True)), G(("Goreng & ", False), ("kacau", True))]),
]
