# Mata Grinder 3 inci (Drive 1UFVtLms06fACFo2ssTyGRF29gcLx8FQx)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.55),    # senyap awal
    (2.22, 3.48),    # "aaa"
    (19.85, 21.40),  # "okay" + bunyi (tiada perkataan) sebelum "Sambung"
]
TAIL = 1.5            # video pendek – butang CTA perlu >= 2 s
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 20.27
HEAD_Y = 800          # berdiri, kepala di atas frame → tajuk paras dada
LABEL_Y = 46
CAPTION_Y = 1380
PHOTO = dict(at=24.5, crop=(220, 790, 800, 600))   # gambar produk (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.92, [("Nak", 0.00, False), ("buang", 0.26, False), ("karat", 0.54, True)]),
    (1.70, [("pada", 0.92, False), ("besi", 1.16, True)]),
    (2.95, [("pada", 1.76, False), ("pagar", 1.90, True)]),
    (4.30, [("pada", 3.04, False), ("bingkai", 3.18, False), ("pintu", 3.54, True)]),
    (5.50, [("ataupun", 4.34, False), ("nak asah", 4.56, False), ("pisau", 4.94, True)]),
    (6.90, [("nak asah", 5.58, False), ("parang", 5.88, True)]),
    (7.88, [("nak asah", 6.98, False), ("mata", 7.50, False)]),
    (9.05, [("mesin", 7.88, False), ("rumput", 8.12, True)]),
    (9.85, [("semua", 9.10, False), ("boleh", 9.24, True)]),
    (11.20, [("Ini", 9.92, False), ("mata", 10.06, False), ("dia ni", 10.50, False)]),
    (12.12, [("Tiga", 11.28, True), ("pieces", 11.48, True), ("aku", 11.80, False)]),
    (13.60, [("dapat", 12.12, False), ("dalam", 12.38, False), ("satu harga", 12.68, True)]),
    (15.20, [("Dia", 13.76, False), ("sangat", 14.08, False), ("tahan", 14.40, True)]),
    (16.48, [("Dia", 15.38, False), ("3 inci", 15.68, True)]),
    (17.70, [("Sambung", 16.52, False), ("pada", 16.82, False), ("grinder", 17.08, True)]),
    (18.44, [("terus", 17.80, False), ("boleh", 17.94, True), ("buat", 18.20, False)]),
]
HOOK = dict(end=2.98, x=40, y=620, kicker="Mata grinder 3 inci", title="Karat.", title_at=0.30,
            sub=[(G(("Buang ", False), ("karat", True)), 0.54),
                 (G((" pada ", False), ("besi", True), (", ", False), ("pagar", True), (".", False)), 1.16)])
LABELS = [  # (mula, tamat, teks)
    (3.04, 9.85, "boleh guna"),
    (16.52, 18.44, "guna"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.04, 4.30, G(("Bingkai ", False), ("pintu", True), (" ✓", False))),
    (4.34, 5.50, G(("Asah ", False), ("pisau", True), (" ✓", False))),
    (5.58, 6.90, G(("Asah ", False), ("parang", True), (" ✓", False))),
    (6.98, 9.05, G(("Mesin ", False), ("rumput", True), (" ✓", False))),
    (9.10, 9.85, G(("Semua ", False), ("boleh.", True))),
    (16.52, 17.75, G(("Sambung ", False), ("grinder", True))),
    (17.80, 18.44, G(("Terus ", False), ("boleh.", True))),
]
PANELS = [  # panel navy skrin penuh + senarai 01/02/03 + gambar produk + PiP
    dict(start=9.92, end=16.48, label="mata grinder", title=("Tiga", "pieces."),
         items=[(11.28, "01", G(("3 pieces ", False), ("satu harga", True))),
                (14.08, "02", G(("Sangat ", False), ("tahan", True))),
                (15.68, "03", G(("Saiz ", False), ("3 inci", True)))]),
]
CTA = dict(at=18.44, y=1150, kicker="BUANG KARAT · ASAH", name=[G(("Mata", False)), G(("Grinder", True))],
           desc=G(("3 pieces satu harga. ", False), ("Sangat tahan", True), (" · 3 inci.", False)),
           button="Tekan beg kuning", button_at=18.60)
COVERS = [  # at = masa ASAL
    dict(at=7.0, y=1230, label="3 pieces", kicker="Buang karat · asah", name=[G(("Mata", False)), G(("Grinder", True))],
         points=[G(("Saiz ", False), ("3 inci", True)), G(("Sangat ", False), ("tahan", True))]),
    dict(at=24.6, y=1230, label="3 inci", kicker="Sambung pada grinder", name=[G(("Mata", False)), G(("Grinder", True))],
         points=[G(("Buang ", False), ("karat", True), (" · asah ", False), ("pisau", True))]),
]
