# Seluar trek sekolah (Drive 19-nAkh9HAjqWiL_VslmzrIkvPqBAPhrw)
REMOVE = [
    (0.00, 1.42),    # "haa, tengok" → mula terus "Getah pun tengok sangat kuat"
    (3.20, 4.72),    # jeda + "haa"
    (7.22, 7.67),    # "okey"
    (8.36, 9.02),    # jeda + "haa"
    (12.60, 13.27),  # "haa"
    (24.90, 26.82),  # "ada pelbagai saiz" (diulang; simpan yang kedua, terus ke CTA)
]
SRC_END = 30.90       # selepas ni dia berpaling + bunyi
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.26
HEAD_Y = 1400         # muka di atas, baju putih di tengah (tajuk hijau tenggelam) → bawah tangan, atas kain gelap
LABEL_Y = 1285
CAPTION_Y = 1530
PHOTO = dict(at=4.0, crop=(60, 560, 960, 730))
G = lambda *p: list(p)
CAPTIONS = [
    (0.70, [("Getah", 0.06, True), ("pun", 0.56, False)]),
    (1.62, [("tengok", 0.70, False), ("sangat", 1.02, False), ("kuat", 1.32, True)]),
    (2.60, [("Seluar", 1.66, False), ("trek", 2.18, True), ("ni", 2.40, False)]),
    (3.22, [("aku", 2.72, False), ("beli", 2.86, False), ("nak", 3.14, False)]),
    (4.10, [("bagi", 3.24, False), ("ke", 3.56, False), ("anak", 3.68, True), ("aku", 3.88, False)]),
    (4.86, [("untuk", 4.12, False), ("sekolah", 4.40, True)]),
    (5.72, [("Bahagian", 4.90, False), ("belakang", 5.10, True)]),
    (7.10, [("poket", 5.80, False), ("ada", 6.20, False), ("zip", 6.38, True), ("lagi", 6.62, False)]),
    (7.78, [("Letak", 7.16, False), ("duit", 7.34, True)]),
    (8.42, [("tak", 7.82, False), ("jatuh", 7.92, True)]),
    (9.36, [("Kiri", 8.46, True), ("kanan", 8.80, True)]),
    (10.14, [("ada", 9.42, False), ("poket", 9.60, True)]),
    (10.76, [("Tengok", 10.20, False), ("anak", 10.40, False), ("aku", 10.62, False)]),
    (11.52, [("seluk", 10.78, True), ("tangan", 11.06, False)]),
    (12.90, [("dalam", 11.54, False), ("poket", 12.12, True), ("dia", 12.60, False)]),
    (14.36, [("Jadinya", 13.20, False), ("barang", 13.76, True)]),   # perkataan selepas ini tak jelas → tiada kapsyen
    (15.10, [("dalam", 14.56, False), ("ni", 14.80, False)]),
    (16.30, [("dia", 15.12, False), ("susah", 15.18, False), ("nak", 15.48, False), ("jatuh", 15.60, True)]),
    (17.34, [("Kain", 16.52, True), ("memang", 17.00, False)]),
    (18.44, [("sangat", 17.36, False), ("berkualiti", 17.62, True)]),
    (19.14, [("Dia", 18.56, False), ("tebal", 18.72, True)]),
    (20.44, [("Ada", 19.32, False), ("pelbagai", 19.52, False), ("saiz", 19.92, True)]),
]
HOOK = dict(end=2.65, x=40, y=1020, kicker="Seluar untuk sekolah", title="trek.", title_at=0.30,
            sub=[(G(("Getah ", False), ("sangat kuat", True), (".", False)), 1.02)])
LABELS = [
    (2.86, 4.88, "aku beli"),
    (4.94, 8.40, "poket belakang"),
    (8.46, 16.35, "poket tepi"),
]
HEADLINES = [
    (3.24, 4.08, G(("Untuk ", False), ("anak", True))),
    (4.12, 4.90, G(("Untuk ", False), ("sekolah.", True))),
    (5.80, 7.10, G(("Ada ", False), ("zip", True), (" ✓", False))),
    (7.16, 8.42, G(("Duit tak ", False), ("jatuh.", True))),
    (8.46, 10.14, G(("Kiri ", False), ("kanan", True), (" ✓", False))),
    (10.78, 12.90, G(("Boleh ", False), ("seluk", True), (" ✓", False))),
    (14.56, 16.38, G(("Barang susah ", False), ("jatuh.", True))),
]
PANELS = [
    dict(start=16.45, end=20.50, label="kain seluar ni", title=("Sangat", "berkualiti."),
         items=[(17.62, "01", "Kain berkualiti"), (18.72, "02", G(("Kain ", False), ("tebal", True))),
                (19.52, "03", G(("Pelbagai ", False), ("saiz", True)))]),
]
CTA = dict(at=20.50, y=1150, kicker="UNTUK SEKOLAH", name=[G(("Seluar", False)), G(("Trek", True))],
           desc=G(("Getah kuat. ", False), ("Poket ada zip", True), (" · pelbagai saiz.", False)),
           button="Tekan beg kuning", button_at=21.10, photo_y=150)
COVERS = [
    dict(at=30.0, label="untuk sekolah", kicker="Kain tebal", name=[G(("Seluar", False)), G(("Trek", True))],
         points=[G(("Getah ", False), ("sangat kuat", True)), G(("Pelbagai ", False), ("saiz", True))]),
    dict(at=10.2, label="poket belakang", kicker="Poket ada zip", name=[G(("Seluar", False)), G(("Trek", True))],
         points=[G(("Duit ", False), ("tak jatuh", True)), G(("Poket ", False), ("kiri kanan", True))]),
]
