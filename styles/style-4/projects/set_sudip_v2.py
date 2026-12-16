# Set Sudip 5 in 1 – video ke-2 (Drive 1KeN-U7LA_rzlA3zRGyp1G3QniKSGAJU_)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.90, 2.16),   # jeda
    (3.72, 4.16),   # jeda
    (6.86, 7.06),   # jeda
    (7.82, 9.30),   # "okey" + jeda
]
TAIL = 1.5            # video pendek → butang CTA ≥ 2 s
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 16.28
HEAD_Y = 165          # ada ruang atas kepala
LABEL_Y = 46
PHOTO = dict(at=17.0, crop=(280, 1100, 760, 570))
G = lambda *p: list(p)
CAPTIONS = [
    (1.06, [("Set", 0.00, False), ("Sudip", 0.62, True)]),
    (1.78, [("5", 1.06, True), ("pieces.", 1.32, True)]),
    (2.64, [("Untuk", 1.78, False), ("nak", 2.16, False), ("masak", 2.46, False)]),
    (3.40, [("nasi", 2.64, True), ("boleh,", 3.02, False)]),
    (4.30, [("gulai", 3.52, True), ("boleh,", 3.78, False)]),
    (5.30, [("boleh,", 4.76, False)]),
    (6.20, [("sayur", 5.38, True), ("boleh.", 5.76, False)]),
    (6.80, [("Semua", 6.32, False), ("boleh.", 6.42, True)]),
    (7.56, [("Stainless", 6.84, True), ("steel,", 7.14, True)]),
    (8.36, [("tak", 7.56, False), ("berkarat", 7.64, True)]),
    (9.58, [("dengan", 8.36, False), ("satu", 8.90, False), ("set", 9.30, False)]),
    (10.30, [("5", 9.58, True), ("pieces", 9.96, True)]),
    (11.16, [("macam", 10.30, False), ("ni,", 10.60, False)]),
    (11.78, [("dapat", 11.16, False), ("dalam", 11.28, False), ("satu", 11.54, False)]),
    (12.44, [("harga.", 11.78, True)]),
    (13.10, [("Sangat", 12.44, False)]),
    (13.90, [("berbaloi.", 13.10, True)]),
]
HOOK = dict(end=1.78, x=300, y=30, kicker="Set dapur", title="Sudip.", title_at=0.3,
            sub=[(G(("5 ", True), ("pieces", True)), 1.06)])
LABELS = [
    (1.78, 6.80, "kegunaan"),
]
HEADLINES = [
    (1.78, 3.40, G(("Masak ", False), ("nasi", True), (" ✓", False))),
    (3.52, 4.30, G(("Gulai", True), (" ✓", False))),
    (5.38, 6.20, G(("Sayur", True), (" ✓", False))),
    (6.32, 6.80, G(("Semua ", False), ("boleh.", True))),
    (12.44, 13.90, G(("Sangat ", False), ("berbaloi.", True))),
]
PANELS = [
    dict(start=6.84, end=12.40, label="kelebihan", title=("Stainless", "steel."),
         items=[(7.56, "01", G(("Tak ", False), ("berkarat", True))),
                (9.58, "02", G(("5 ", True), ("pieces", True))),
                (11.28, "03", G(("Satu ", False), ("harga", True)))]),
]
CTA = dict(at=13.95, y=1150, kicker="5 PIECES", name=[G(("Set", False)), G(("Sudip", True))],
           desc=G(("Stainless steel. ", False), ("Tak berkarat", True), (".", False)),
           button="Tekan beg kuning", button_at=14.30, photo_y=880)
COVERS = [  # at = masa ASAL
    dict(at=17.0, label="5 pieces", kicker="Satu harga", name=[G(("Set", False)), G(("Sudip", True))],
         points=[G(("Stainless ", False), ("steel", True)), G(("Tak ", False), ("berkarat", True))]),
    dict(at=3.0, label="kegunaan", kicker="Semua boleh", name=[G(("Set", False)), G(("Sudip", True))],
         points=[G(("Sangat ", False), ("berbaloi", True))]),
]
