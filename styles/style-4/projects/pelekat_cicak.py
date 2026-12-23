# Pelekat Cicak & Lipas (Drive 1y84zFIM6Cxobf2TZ0ADjtL1oJ-gTFAcV) – diluluskan, render akhir siap
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.05, 5.57),    # okay
    (7.65, 8.78),    # jeda + okay
    (18.05, 18.80),  # okay
    (25.46, 26.20),  # okay
    (27.25, 28.80),  # jeda panjang "dengan … pelekat"
]
TAIL = 1.0
PUNCH_Y = 0.25
BRIGHTEN = dict(shadows=0.30, blacks=0.08)   # cerahkan bahagian gelap sahaja – baju biru kekal gelap supaya tajuk hijau jelas

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 26.86
HEAD_Y = 800          # kepala di bucu atas selepas ~7 s → tajuk paras dada
CAPTION_Y = 1740      # bawah kad putih di riba (1640 bertindih kad)
LABEL_Y = 46
PHOTO = dict(at=2.0, crop=(100, 850, 820, 600))   # kipas 10 pek (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (1.20, [("Pelekat", 0.00, True), ("cicak,", 0.52, False)]),
    (2.45, [("lipas", 1.26, True), ("pun", 1.68, False), ("boleh.", 1.90, False)]),
    (3.18, [("Tengok", 2.60, False), ("sekali,", 2.90, False)]),
    (4.45, [("aku", 3.22, False), ("beli", 3.38, False), ("10", 3.64, True), ("pieces.", 3.90, False)]),
    (5.76, [("Ini", 4.58, False), ("umpan", 4.76, True), ("dia.", 5.34, False)]),
    (6.54, [("Cara", 5.80, False), ("dia,", 6.16, False)]),
    (7.50, [("kita", 6.58, False), ("buka", 6.70, True), ("ni.", 7.12, False)]),
    (8.24, [("Ini", 7.58, False), ("seal,", 7.88, True)]),
    (9.04, [("dia", 8.24, False), ("ada", 8.28, False), ("pelekat.", 8.42, True)]),
    (10.10, [("Kita", 9.08, False), ("buka", 9.26, False), ("seal", 9.64, True)]),
    (11.46, [("dan", 10.14, False), ("kita", 10.36, False), ("tabur", 10.64, False), ("umpan", 10.94, True)]),
    (12.22, [("ni", 11.46, False), ("dalam", 11.60, False), ("ni.", 11.82, False)]),
    (13.12, [("Nanti", 12.28, False), ("cicak", 12.46, True), ("ke,", 13.04, False)]),
    (13.74, [("lipas", 13.14, True), ("ke,", 13.62, False)]),
    (14.70, [("dia", 13.76, False), ("akan", 13.94, False), ("datang.", 14.08, True)]),
    (15.52, [("Sesuai", 14.74, False), ("dia", 15.04, False), ("letak", 15.24, False)]),
    (16.66, [("bawah", 15.52, False), ("dapur", 15.84, True), ("ke,", 16.32, False)]),
    (18.08, [("bawah", 16.70, False), ("singki", 16.90, True), ("ke,", 17.44, False)]),
    (19.32, [("bawah", 18.12, False), ("katil", 18.50, True), ("ke,", 18.90, False)]),
    (20.54, [("belakang", 19.36, False), ("almari", 19.70, True), ("ke,", 20.26, False)]),
    (21.50, [("sangat", 20.58, False), ("sesuai.", 20.80, True)]),
]
HOOK = dict(end=4.50, x=300, y=24, kicker="Cicak · lipas", title="Pelekat.", title_at=0.0,
            sub=[(G(("Cicak, ", False), ("lipas", True), (" pun boleh", False)), 1.26),
                 (G((" · ", False), ("10", True), (" pieces", False)), 3.64)])
LABELS = [  # (mula, tamat, teks)
    (4.58, 6.50, "umpan dia"),
    (6.58, 10.10, "cara guna"),
    (14.78, 21.50, "sesuai letak"),
]
HEADLINES = [
    (6.66, 7.54, G(("Kita ", False), ("buka.", True))),
    (7.58, 9.04, G(("Ada ", False), ("pelekat.", True))),
    (9.08, 10.10, G(("Buka ", False), ("seal", True), (" ✓", False))),
    (15.52, 16.66, G(("Bawah ", False), ("dapur", True), (" ✓", False))),
    (16.70, 18.08, G(("Bawah ", False), ("singki", True), (" ✓", False))),
    (18.12, 19.32, G(("Bawah ", False), ("katil", True), (" ✓", False))),
    (19.36, 20.54, G(("Belakang ", False), ("almari", True), (" ✓", False))),
    (20.58, 21.50, G(("Sangat ", False), ("sesuai.", True))),
]
PANELS = [
    dict(start=10.14, end=14.72, label="cara guna", title=("Tabur", "umpan."),
         items=[(10.45, "01", G(("Buka ", False), ("seal", True))),
                (10.94, "02", G(("Tabur umpan ", False), ("dalam ni", True))),
                (12.46, "03", G(("Cicak, lipas ", False), ("akan datang", True)))]),
]
CTA = dict(at=21.55, y=1200, photo_y=560, kicker="CICAK · LIPAS", name=[G(("Pelekat", False)), G(("Cicak", True))],
           desc=G(("Siap umpan. ", False), ("Lipas pun boleh", True), (".", False)),
           button="Tekan beg kuning", button_at=22.90)
COVERS = [  # at = masa ASAL
    dict(at=28.6, y=1130, label="cicak · lipas", kicker="Lipas pun boleh", name=[G(("Pelekat", False)), G(("Cicak", True))],
         points=[G(("10 ", True), ("pieces", False)), G(("Siap ", False), ("umpan", True))]),
    dict(at=2.0, y=1260, label="pelekat cicak", kicker="Lipas pun boleh", name=[G(("Pelekat", False)), G(("Cicak", True))],
         points=[G(("Siap ", False), ("umpan", True))]),
]
