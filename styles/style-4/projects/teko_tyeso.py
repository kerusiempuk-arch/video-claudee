# Teko Tyeso dengan filter (Drive 1GOuAANZLdn_pChqntMPDkIatERtS2dX0)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.50),    # "Okay"
    (2.38, 3.72),    # "Okay" + jeda
    (11.26, 12.26),  # "dia tak akan tercampur" (ulang; simpan "dia tak akan bercampur dengan air")
    (22.50, 23.58),  # "okay" + jeda
]
SRC_END = 31.5
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.96
HEAD_Y = 60            # duduk, kepala dekat atas tapi ada sedikit ruang → tiada pil label semasa tajuk
LABEL_Y = 46
PHOTO = dict(at=30.5, crop=(0, 660, 800, 640))   # teko penuh dipegang (kad panel + CTA)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.44, [("Kita", 0.00, False), ("tengok", 0.22, False), ("kat", 0.56, False), ("dalam", 0.76, False)]),
    (2.94, [("dia", 1.52, False), ("ada", 1.62, False), ("filter", 1.94, True)]),
    (4.04, [("Jadinya", 3.10, False), ("kita", 3.32, False), ("letak", 3.58, False)]),
    (5.16, [("serbuk", 4.04, False), ("teh", 4.50, True), ("ke", 4.70, False)]),
    (6.38, [("serbuk", 5.46, False), ("kopi", 5.70, True), ("ke", 6.18, False)]),
    (7.82, [("serbuk", 6.58, False), ("Nescafé", 7.00, True), ("ke", 7.62, False)]),
    (8.74, [("dalam", 7.82, False), ("ni", 8.04, False), ("dia", 8.24, False), ("tak", 8.42, False), ("akan", 8.58, False)]),
    (9.74, [("bercampur", 8.74, True), ("dengan", 9.22, False), ("air", 9.44, False)]),
    (11.52, [("Kita", 10.30, False), ("tutup", 10.54, True), ("macam", 11.10, False), ("ni", 11.24, False)]),
    (12.88, [("campur", 11.70, False), ("air", 12.10, False), ("panas", 12.24, True)]),
    (13.74, [("dan", 13.02, False), ("dia", 13.08, False), ("akan", 13.22, False), ("mendak", 13.38, True)]),
    (14.46, [("dengan", 13.74, False), ("sendiri", 13.90, False)]),
    (16.80, [("Jadinya", 14.90, False), ("senang", 15.30, True), ("nak", 15.98, False), ("dibancuh", 16.16, False)]),
    (18.02, [("Design", 16.96, False), ("pun", 17.14, False), ("sangat", 17.32, False), ("menarik", 17.60, True)]),
    (19.12, [("Ada", 18.18, False), ("pelbagai", 18.36, False), ("saiz", 18.78, True)]),
    (20.48, [("ada", 19.32, False), ("pelbagai", 19.44, False), ("warna", 19.86, True)]),
]
HOOK = dict(end=2.95, x=40, y=110, kicker="Teko dengan filter", title="Tyeso.", title_at=0.30,
            sub=[(G(("Ada ", False), ("filter", True), (" dalam.", False)), 1.62)])
LABELS = [  # (mula, tamat, teks) – tiada: kepala dekat atas, pil kena tajuk
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.04, 5.40, G(("Serbuk ", False), ("teh", True), (" ✓", False))),
    (5.46, 6.52, G(("Serbuk ", False), ("kopi", True), (" ✓", False))),
    (6.58, 8.20, G(("Nescafé", True), (" ✓", False))),
    (8.24, 10.20, G(("Tak ", False), ("bercampur.", True))),
    (10.30, 11.65, G(("Tutup ", False), ("macam ni.", True))),
    (11.70, 13.00, G(("Air ", False), ("panas", True), (" ✓", False))),
    (13.02, 14.85, G(("Mendak ", True), ("sendiri.", False))),
    (14.90, 16.90, G(("Senang ", False), ("bancuh.", True))),
]
PANELS = [
    dict(start=16.96, end=20.62, label="teko ni", title=("Sangat", "menarik."),
         items=[(17.32, "01", G(("Ada ", False), ("filter", True))), (18.36, "02", "Pelbagai saiz"),
                (19.44, "03", "Pelbagai warna")]),
]
CTA = dict(at=20.70, y=1150, kicker="TEKO DENGAN FILTER", name=[G(("Teko", False)), G(("Tyeso", True))],
           desc=G(("Ada filter. ", False), ("Senang bancuh", True), (" · pelbagai warna.", False)),
           button="Tekan beg kuning", button_at=21.10)
COVERS = [  # at = masa video ASAL
    dict(at=30.5, label="ada filter", kicker="Teko dengan filter", name=[G(("Teko", False)), G(("Tyeso", True))],
         points=[G(("Senang ", False), ("bancuh", True))]),
    dict(at=7.0, label="filter dalam", kicker="Teh · kopi · Nescafé", name=[G(("Teko", False)), G(("Tyeso", True))],
         points=[G(("Mendak ", False), ("sendiri", True))]),
]
