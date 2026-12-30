# Pelekat Cicak & Lipas + umpan (Drive 1HhMtYDKEjgo7mvXOuBpJ4IIhaSIMBkqf) – diluluskan, render akhir siap
REMOVE = [
    (3.78, 4.32),    # jeda + "haa"
    (5.66, 6.44),    # "okay" + "haa"
    (7.60, 7.78),    # jeda
    (9.90, 10.97),   # "dan" tergantung + bunyi klik
    (15.10, 15.58),  # "okay"
    (29.42, 29.93),  # jeda + bunyi klik
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25
END = 0.0

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 29.11
HEAD_Y = 165          # langit di atas kepala
CAPTION_Y = 1510      # atas seluar gelap, bawah produk
LABEL_Y = 46
PHOTO = dict(at=9.0, crop=(0, 840, 825, 620))   # kipas pelekat + paket umpan
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (0.98, [("Pelekat", 0.05, True), ("cicak", 0.54, True)]),
    (1.70, [("dan", 0.98, False), ("lipas,", 1.16, True)]),
    (2.66, [("ataupun", 1.70, False), ("serangga", 2.12, True)]),
    (3.52, [("apa-apa", 2.66, False), ("jenis.", 3.04, False)]),
    (4.95, [("Siap", 3.64, False), ("bagi", 3.84, False), ("umpan", 4.08, True), ("lagi.", 4.52, False)]),
    (6.10, [("Cara", 5.00, False), ("guna,", 5.52, True)]),
    (7.05, [("kita", 6.18, False), ("buka", 6.30, True), ("ni,", 6.68, False)]),
    (8.25, [("kita", 7.12, False), ("tabur", 7.36, True), ("umpan.", 7.62, True)]),
    (9.30, [("Cicak", 8.36, True), ("atau", 8.66, False), ("lipas", 8.82, True)]),
    (9.98, [("yang", 9.32, False), ("akan", 9.46, False), ("datang", 9.64, False)]),
    (10.94, [("dia", 9.98, False), ("makan", 10.12, False), ("umpan", 10.36, True), ("ni,", 10.78, False)]),
    (12.20, [("dia", 10.96, False), ("akan", 11.10, False), ("melekat", 11.30, True), ("kat", 11.66, False), ("sini.", 11.86, False)]),
    (13.80, [("Letak", 12.44, False), ("bawah", 12.74, False), ("dapur", 13.06, True), ("boleh,", 13.42, False)]),
    (15.10, [("bawah", 13.94, False), ("katil", 14.40, True), ("boleh,", 14.74, False)]),
    (16.45, [("atas", 15.36, False), ("almari", 15.66, True), ("boleh,", 16.16, False)]),
    (17.75, [("belakang", 16.56, False), ("almari", 16.80, True), ("boleh.", 17.32, False)]),
    (18.70, [("Mana-mana", 17.96, True), ("tempat", 18.28, True)]),
    (19.80, [("yang", 18.70, False), ("kita", 18.94, False), ("jangka", 19.26, False)]),
    (21.05, [("cicak", 19.80, True), ("akan", 20.30, False), ("datang.", 20.48, False)]),
    (22.55, [("Harga", 21.08, False), ("memang", 21.58, False), ("sangat", 21.86, False), ("murah.", 22.16, True)]),
    (23.55, [("Tengok,", 22.60, False), ("satu", 22.84, False), ("kotak", 23.18, True)]),
    (24.46, [("terus", 23.55, False), ("aku", 23.72, False), ("beli", 24.02, False)]),
    (25.28, [("10", 24.48, True), ("pieces.", 24.74, True)]),
]
HOOK = dict(end=3.55, x=40, y=60, kicker="Siap dengan umpan", title="Pelekat.", title_at=0.10,
            sub=[(G(("Cicak", True), (" ·", False)), 0.60), (G(("lipas", True), (" ·", False)), 1.16), (G(("serangga", False)), 2.12)])
LABELS = [  # (mula, tamat, teks)
    (5.00, 8.25, "cara guna"),
    (12.44, 17.75, "boleh letak"),
]
HEADLINES = [
    (3.66, 4.95, G(("Siap ", False), ("umpan.", True))),
    (6.22, 7.08, G(("Kita ", False), ("buka.", True))),
    (7.14, 8.25, G(("Tabur ", False), ("umpan", True), (" ✓", False))),
    (12.70, 13.85, G(("Bawah ", False), ("dapur", True), (" ✓", False))),
    (13.94, 15.28, G(("Bawah ", False), ("katil", True), (" ✓", False))),
    (15.36, 16.50, G(("Atas ", False), ("almari", True), (" ✓", False))),
    (16.56, 17.75, G(("Belakang ", False), ("almari", True), (" ✓", False))),
    (17.96, 19.75, G(("Mana-mana ", False), ("tempat.", True))),
    (21.58, 22.55, G(("Sangat ", False), ("murah.", True))),
    (24.02, 25.30, G(("Beli ", False), ("10 pieces.", True))),
]
PANELS = [
    dict(start=8.30, end=12.25, label="cicak · lipas", title=("Dia akan", "melekat."),
         items=[(8.60, "01", G(("Cicak atau ", False), ("lipas", True))),
                (9.46, "02", G(("Akan ", False), ("datang", True))),
                (10.12, "03", G(("Makan ", False), ("umpan ni", True)))]),
]
CTA = dict(at=25.36, y=1250, photo_y=400, kicker="CICAK · LIPAS", name=[G(("Pelekat", False)), G(("Cicak", True))],
           desc=G(("Siap umpan. ", False), ("Lipas pun boleh", True), (".", False)),
           button="Tekan beg kuning", button_at=26.60)
COVERS = [  # at = masa ASAL
    dict(at=5.0, y=1190, label="cicak · lipas", kicker="Siap dengan umpan", name=[G(("Pelekat", False)), G(("Cicak", True))],
         points=[G(("Lipas ", True), ("pun boleh", False))]),
    dict(at=31.5, y=1290, label="pelekat cicak", kicker="Siap dengan umpan", name=[G(("Pelekat", False)), G(("Cicak", True))],
         points=[G(("Bawah dapur · ", False), ("belakang almari", True))]),
]
