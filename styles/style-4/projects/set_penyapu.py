# Set Penyapu (Drive 15spCMgXVDlAmK0zp-kOCF--6pEIymQl6)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.30, 1.95),    # "okay"
    (14.60, 15.86),  # "Nak guna," – ulang, simpan "tak nak guna"
    (21.30, 22.84),  # bunyi sangkut + "okay"
    (26.00, 28.36),  # CTA ambilan pertama – simpan yang terakhir
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.80
HEAD_Y = 105
LABEL_Y = 46
PHOTO = dict(at=8.0, crop=(40, 1080, 760, 570))   # penyapu + penyodok (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.10, [("Penyapu.", 0.00, True)]),
    (2.10, [("Ini", 1.12, False), ("penyodok.", 1.42, True)]),
    (2.74, [("Siap", 2.12, False), ("ada", 2.42, False)]),
    (3.95, [("bergigi", 2.74, True), ("macam", 3.16, False), ("ni,", 3.48, False)]),
    (6.20, [("sekiranya", 4.00, False), ("ada", 5.08, False)]),
    (7.68, [("sarang", 6.22, False), ("labah-labah", 6.66, True), ("ke,", 7.42, False)]),
    (8.60, [("rambut", 7.70, True), ("ke", 8.10, False)]),
    (9.34, [("melekat", 8.26, False), ("kat", 8.62, False), ("sini,", 8.84, False)]),
    (11.15, [("kita", 9.36, False), ("buat", 9.84, False), ("macam", 10.12, False), ("tu", 10.38, False), ("saja,", 10.66, False)]),
    (12.28, [("dia", 11.18, False), ("akan", 11.30, False), ("tertanggal.", 11.52, True)]),
    (13.18, [("Tak", 12.30, False), ("nak", 12.40, False), ("guna,", 12.56, False)]),
    (14.50, [("kita", 13.20, False), ("boleh", 13.28, False), ("lipat.", 13.44, True)]),
    (15.70, [("Yang", 14.54, False), ("ni", 14.62, False), ("kita", 14.80, False)]),
    (17.00, [("boleh", 15.52, False), ("sangkut", 15.72, True), ("saja", 16.20, False), ("macam", 16.52, False), ("ni.", 16.76, False)]),
    (18.86, [("Jadinya", 17.02, False), ("lebih", 17.44, False), ("menjimatkan", 17.70, True), ("ruang,", 18.12, True)]),
    (19.70, [("lebih", 18.88, False), ("kemas.", 19.08, True)]),
]
HOOK = dict(end=2.10, x=40, y=110, kicker="Set penyapu + penyodok", title="Penyapu.", title_at=0.0,
            sub=[(G(("Ini ", False), ("penyodok", True), (".", False)), 1.12)])
LABELS = [  # (mula, tamat, teks) – tiada: tajuk di tengah bertindih pil, kepala terlalu dekat untuk HEAD_Y 165
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.12, 4.00, G(("Ada ", False), ("bergigi", True))),
    (4.00, 6.20, G(("Kalau ", False), ("melekat", True))),
    (6.22, 7.68, G(("Labah-labah", True), (" ✓", False))),
    (7.70, 9.34, G(("Rambut", True), (" ✓", False))),
    (9.36, 11.15, G(("Buat ", False), ("macam ni", True))),
    (11.18, 12.25, G(("Terus ", False), ("tertanggal.", True))),
]
PANELS = [
    dict(start=12.30, end=19.72, label="set penyapu", title=("Lebih", "kemas."),
         items=[(13.28, "01", G(("Boleh ", False), ("lipat", True))),
                (15.52, "02", G(("Boleh ", False), ("sangkut", True))),
                (17.70, "03", G(("Jimat ", False), ("ruang", True)))]),
]
CTA = dict(at=19.82, y=1150, kicker="PENYAPU + PENYODOK", name=[G(("Set", False)), G(("Penyapu", True))],
           desc=G(("Siap bergigi. ", False), ("Boleh lipat", True), (".", False)),
           button="Tekan beg kuning", button_at=20.90)
COVERS = [  # at = masa ASAL
    dict(at=8.0, label="set penyapu", kicker="Penyapu + penyodok", name=[G(("Set", False)), G(("Penyapu", True))],
         points=[G(("Siap ", False), ("bergigi", True)), G(("Boleh ", False), ("lipat", True))]),
    dict(at=18.5, label="jimat ruang", kicker="Boleh lipat & sangkut", name=[G(("Set", False)), G(("Penyapu", True))],
         points=[G(("Lebih ", False), ("kemas", True))]),
]
