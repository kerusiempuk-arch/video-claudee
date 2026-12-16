# Perangkap Cicak (Drive 1LEzVZBlV-ASVkEV08HBE7CxYk6TYUOPN)
REMOVE = [
    (1.36, 1.60),    # "aa" selepas "cicak"
    (6.86, 7.15),    # "okay" sebelum "Bukan setakat"
    (11.10, 12.20),  # "Nak tahu," pertama (ulang) – simpan "nak tahu jadi ke tak?"
]
SRC_END = 15.95       # selepas "beg kuning ni", sebelum bunyi ketuk di 16.0
TAIL = 1.5            # video pendek → butang CTA ≥ 2 s
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 12.68
HEAD_Y = 1450         # kepala dekat atas + pek dipegang di dada → tajuk bawah produk
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=12.5, crop=(440, 680, 640, 620))   # kipas 10 pek (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [
    (1.08, [("Perangkap", 0.00, True), ("cicak.", 0.50, False)]),
    (1.62, [("Tengok.", 1.10, False)]),
    (2.94, [("Sekali", 1.66, False), ("dapat", 2.14, False), ("banyak", 2.54, True)]),
    (4.30, [("terus.", 2.94, False), ("10", 3.24, True), ("pieces.", 3.48, False)]),
    (5.95, [("Nah,", 4.36, False), ("ini", 4.56, False), ("umpan", 4.82, True), ("dia.", 5.40, False)]),
    (7.20, [("Bukan", 6.16, False), ("setakat", 6.30, False), ("cicak,", 6.58, True)]),
    (8.45, [("lipas", 7.24, True), ("pun", 7.64, False), ("boleh.", 7.94, False)]),
    (9.70, [("Dia", 8.50, False), ("sangat", 8.68, False), ("berkesan.", 8.98, True)]),
    (10.45, [("Nak", 9.76, False), ("tahu,", 9.86, False)]),
]
HOOK = dict(end=3.20, x=40, y=1250, kicker="Cicak · lipas", title="Perangkap.", title_at=0.0,
            sub=[(G(("Untuk ", False), ("cicak", True)), 0.50),
                 (G((" · dapat ", False), ("banyak", True)), 2.54)])
LABELS = [  # (mula, tamat, teks)
    (3.24, 5.95, "dalam pek"),
    (6.16, 8.45, "tangkap"),
]
HEADLINES = [
    (3.24, 4.30, G(("10 ", True), ("pieces.", False))),
    (4.36, 5.95, G(("Ada ", False), ("umpan.", True))),
    (6.16, 7.20, G(("Cicak", True), (" ✓", False))),
    (7.24, 8.45, G(("Lipas", True), (" ✓", False))),
]
PANELS = [
    dict(start=8.50, end=10.45, label="perangkap cicak", title=("Sangat", "berkesan."),
         items=[(8.60, "01", G(("Tangkap ", False), ("cicak", True))),
                (9.10, "02", G(("Lipas ", False), ("pun boleh", True))),
                (9.60, "03", G(("10 ", True), ("pieces", False)))]),
]
CTA = dict(at=10.48, y=1150, kicker="CICAK · LIPAS", name=[G(("Perangkap", False)), G(("Cicak", True))],
           desc=G(("Ada umpan. ", False), ("10 pieces", True), (".", False)),
           button="Tekan beg kuning", button_at=10.60)
COVERS = [  # at = masa ASAL
    dict(at=14.8, label="cicak · lipas", kicker="Sangat berkesan", name=[G(("Perangkap", False)), G(("Cicak", True))],
         points=[G(("10 ", True), ("pieces", False)), G(("Ada ", False), ("umpan", True))]),
    dict(at=9.8, label="perangkap cicak", kicker="Lipas pun boleh", name=[G(("Perangkap", False)), G(("Cicak", True))],
         points=[G(("Sangat ", False), ("berkesan", True))]),
]
