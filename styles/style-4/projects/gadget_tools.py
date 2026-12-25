# Gadget Tools (Drive 1urvRq5pNBFP7rz6sf313SygvUuyEYhUh)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.42, 2.34),    # "okay" + "nah"
    (9.62, 11.28),   # "nah" + jeda
    (13.42, 16.42),  # "ini…" tergantung + "nah" + "nah"
    (17.98, 19.14),  # bunyi klik + "nah"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.43
HEAD_Y = 880          # duduk di meja, kepala dekat atas → tajuk di dada, atas produk
LABEL_Y = 46
CAPTION_Y = 1640      # atas meja, bawah produk
SHADE = True          # baju & meja cerah
PHOTO = dict(at=9.0, crop=(400, 1110, 660, 500))
G = lambda *p: list(p)
CAPTIONS = [
    (1.45, [("Gadget", 0.30, False), ("Tools", 0.92, True)]),
    (2.90, [("Untuk", 1.62, False), ("screwdriver", 1.88, True), ("ada", 2.40, False)]),
    (3.74, [("yang", 2.98, False), ("leper", 3.14, True), ("ada", 3.48, False)]),
    (4.60, [("yang", 3.78, False), ("bunga", 3.96, True), ("ada", 4.28, False)]),
    (6.05, [("yang", 4.78, False), ("L-key", 4.96, True), ("ada", 5.66, False)]),
    (7.22, [("Spana", 6.22, False), ("boleh", 6.50, False), ("laras", 6.76, True)]),
    (8.55, [("ataupun", 7.28, False), ("spana", 7.60, False), ("hidup", 7.96, True)]),
    (9.70, [("Ini", 8.54, False), ("pencukil", 8.80, True), ("ke?", 9.36, False)]),
    (10.46, [("Semua", 9.82, False), ("ada", 10.14, True)]),
    (11.98, [("Kepala", 10.56, False), ("untuk", 10.92, False), ("buka", 11.32, False), ("nat", 11.60, True)]),
    (13.45, [("Macam-macam", 12.20, True), ("boleh", 12.70, False), ("guna", 12.92, False)]),
    (14.70, [("Letak", 13.54, False), ("dalam", 13.78, False), ("motor", 14.04, True)]),
    (15.45, [("Mana", 14.82, False), ("tahu", 14.98, False)]),
    (16.48, [("tiba-tiba", 15.54, False), ("ada", 16.20, False)]),
    (17.46, [("emergency", 16.52, True), ("ke", 17.04, False)]),
    (18.32, [("Boleh", 17.54, False), ("guna", 17.68, True)]),
    (19.55, [("Ataupun", 18.40, False), ("letak", 18.68, False), ("dalam", 18.90, False), ("beg", 19.20, True)]),
]
HOOK = dict(end=2.92, x=40, y=885, kicker="Semua dalam satu", title="Gadget Tools.", title_at=0.30,
            sub=[(G(("Untuk ", False), ("screwdriver", True), (" ada.", False)), 1.62)])
LABELS = [
    (13.60, 15.45, "dalam motor"),   # produk diangkat ke dada → pil sahaja, tiada tajuk
]
HEADLINES = [
    (3.00, 3.74, G(("Leper", True), (" ✓", False))),
    (3.80, 4.70, G(("Bunga", True), (" ✓", False))),
    (4.90, 6.06, G(("L-key", True), (" ✓", False))),
    (10.60, 12.05, G(("Buka ", False), ("nat", True), (" ✓", False))),
    (12.20, 13.45, G(("Macam-", False), ("macam.", True))),
    (16.20, 17.46, G(("Emergency?", True))),
    (17.54, 18.36, G(("Boleh ", False), ("guna.", True))),
    (18.68, 19.52, G(("Dalam ", False), ("beg", True), (" ✓", False))),
]
PANELS = [
    dict(start=6.14, end=10.50, label="dalam satu alat", title=("Semua", "ada."),
         items=[(6.50, "01", G(("Spana boleh ", False), ("laras", True))),
                (7.60, "02", G(("Spana ", False), ("hidup", True))),
                (8.80, "03", G(("Pencukil", True)))]),
]
CTA = dict(at=19.60, y=1150, kicker="SEMUA ADA", name=[G(("Gadget", False)), G(("Tools", True))],
           desc=G(("Letak dalam ", False), ("motor", True), (" atau ", False), ("beg", True), (".", False)),
           button="Tekan beg kuning", button_at=20.40, photo_y=950)   # muka di kanan → gambar turun bawah dagu
COVERS = [  # at = masa ASAL
    dict(at=30.2, label="semua ada", kicker="Semua dalam satu", name=[G(("Gadget", False)), G(("Tools", True))],
         points=[G(("Screwdriver · L-key · ", False), ("spana", True))]),
    dict(at=22.0, y=1230, label="macam-macam guna", kicker="Letak dalam motor", name=[G(("Gadget", False)), G(("Tools", True))],
         points=[G(("Sesuai masa ", False), ("emergency", True))]),
]
