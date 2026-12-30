# Pelekat Lipas (lipas, cicak, semut) (Drive 1bzLQCrf6oSAlh_eNyxkMGOlWo6gRdJs8) – diluluskan, render akhir siap
REMOVE = [
    (6.14, 6.62),    # "haa" selepas "rumah"
    (9.32, 9.74),    # "nah"
    (10.92, 11.62),  # "okey"
    (13.46, 14.24),  # "okay" sebelum "ni seal dia"
    (22.32, 22.80),  # "okay" sebelum "Berminat"
]
SRC_END = 26.62       # sebelum bunyi klik 26.70
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.5            # butang CTA >= 2 s
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.10
HEAD_Y = 1465         # kepala di bucu atas + produk di dada → semua teks di bawah produk (atas seluar gelap)
LABEL_Y = 1375        # pil di atas tajuk
CAPTION_Y = 1650
PHOTO = dict(at=3.0, crop=(230, 640, 850, 640))   # kipas 10 pek (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (1.60, [("Pelekat", 0.00, True), ("lipas", 0.62, True), ("boleh,", 1.10, False)]),
    (2.62, [("cicak", 1.76, True), ("boleh,", 2.06, False)]),
    (3.42, [("semut", 2.70, True), ("boleh,", 2.94, False)]),
    (4.72, [("ataupun", 3.44, False), ("sebarang", 3.76, False), ("serangga.", 4.14, True)]),
    (5.96, [("Letak", 4.74, False), ("kat", 5.38, False), ("rumah.", 5.54, True)]),
    (7.70, [("Aku", 6.02, False), ("beli", 6.38, False), ("satu", 6.86, False), ("kotak,", 7.20, True)]),
    (8.42, [("10", 7.74, True), ("pieces.", 7.96, False)]),
    (9.85, [("Ini", 8.44, False), ("umpan", 8.66, True), ("dia.", 9.22, False)]),
    (11.55, [("Nak", 10.02, False), ("guna,", 10.18, False), ("kita", 10.50, False), ("buka", 10.72, True), ("ni.", 11.20, False)]),
    (12.12, [("Ni", 11.66, False), ("seal", 11.72, True), ("dia,", 11.90, False)]),
    (12.96, [("kita", 12.14, False), ("buka", 12.30, False), ("seal", 12.62, True)]),
    (14.40, [("dan", 12.98, False), ("tabur", 13.28, False), ("umpan", 13.56, True), ("ni.", 14.02, False)]),
    (15.72, [("Nanti", 14.50, False), ("cicak", 14.76, True), ("ke,", 15.42, False)]),
    (16.50, [("lipas", 15.80, True), ("ke,", 16.16, False)]),
    (17.60, [("atau", 16.52, False), ("apa-apa", 16.64, False), ("serangga,", 16.96, True)]),
    (18.74, [("dia", 17.62, False), ("akan", 17.90, False), ("datang.", 18.04, True)]),
]
HOOK = dict(end=3.40, x=40, y=1290, kicker="Siap dengan umpan", title="Pelekat.", title_at=0.0,
            sub=[(G(("Lipas", True), (" ·", False)), 0.62), (G((" cicak", True), (" ·", False)), 1.76), (G((" semut", True)), 2.70)])
LABELS = [  # (mula, tamat, teks)
    (3.50, 5.95, "boleh untuk"),
    (6.05, 9.85, "satu kotak"),
    (10.05, 12.10, "cara guna"),
]
HEADLINES = [
    (3.50, 4.72, G(("Sebarang ", False), ("serangga.", True))),
    (4.76, 5.95, G(("Letak kat ", False), ("rumah.", True))),
    (7.20, 8.42, G(("10 ", True), ("pieces.", False))),
    (8.46, 9.85, G(("Ada ", False), ("umpan.", True))),
    (10.50, 12.10, G(("Kita ", False), ("buka.", True))),
]
PANELS = [
    dict(start=12.14, end=18.72, label="cara guna", title=("Tabur", "umpan."),
         items=[(12.40, "01", G(("Buka ", False), ("seal", True))),
                (13.28, "02", G(("Tabur ", False), ("umpan ni", True))),
                (14.76, "03", G(("Cicak, lipas ", False), ("akan datang", True)))]),
]
CTA = dict(at=18.78, y=1200, kicker="LIPAS · CICAK · SEMUT", name=[G(("Pelekat", False)), G(("Lipas", True))],
           desc=G(("Siap umpan. ", False), ("Cicak pun boleh", True), (".", False)),
           button="Tekan beg kuning", button_at=19.40)
COVERS = [  # at = masa ASAL
    dict(at=3.0, y=1290, label="lipas · cicak · semut", kicker="Siap dengan umpan", name=[G(("Pelekat", False)), G(("Lipas", True))],
         points=[G(("10 ", True), ("pieces", False)), G(("Cicak ", True), ("pun boleh", False))]),
    dict(at=25.5, y=1290, label="pelekat lipas", kicker="Cicak pun boleh", name=[G(("Pelekat", False)), G(("Lipas", True))],
         points=[G(("Siap ", False), ("umpan", True))]),
]
