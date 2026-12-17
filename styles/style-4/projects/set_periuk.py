# Set Periuk 5 in 1 (Drive 1KPDHVuP3Du-Xi4rysMKulO0CV_ooJecM)
REMOVE = [
    (0.00, 0.76),    # "Ha"
    (3.86, 4.44),    # "okey"
    (6.90, 7.90),    # "Ha" + jeda
    (12.96, 14.08),  # "okey"
]
SRC_END = 19.20      # bunyi barang selepas "beg kuning"
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 15.06
HEAD_Y = 650          # kepala di atas frame + timbunan periuk di dada → tajuk di dada (bawah dagu, atas periuk)
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=15.0, crop=(200, 840, 880, 960))   # timbunan periuk (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [
    (0.94, [("Set", 0.00, False), ("periuk", 0.46, True)]),
    (1.84, [("5", 0.94, True), ("in", 1.24, True), ("1", 1.48, True)]),
    (3.06, [("dalam", 1.84, False), ("satu", 2.14, False), ("harga", 2.42, True)]),
    (4.40, [("Dia", 3.06, False), ("stainless", 3.48, True), ("steel", 3.82, True)]),
    (5.40, [("tak", 4.46, False), ("berkarat", 4.56, True)]),
    (6.90, [("Nak", 5.48, False), ("buat", 5.64, False), ("bubur", 5.86, True), ("ke", 6.40, False)]),
    (8.25, [("nak", 6.98, False), ("masak", 7.06, False), ("nasi", 7.32, True), ("ke", 7.82, False)]),
    (9.45, [("nak", 8.30, False), ("gulai", 8.46, True), ("ke", 9.02, False)]),
    (10.00, [("semua", 9.48, False), ("boleh", 9.60, True)]),
    (11.28, [("Ada", 10.04, False), ("pelbagai", 10.16, False), ("warna", 10.60, True)]),
]
HOOK = dict(end=3.06, x=40, y=330, kicker="Set periuk stainless steel", title="Periuk.", title_at=0.30,
            sub=[(G(("5 in 1", True), (" dalam ", False), ("satu harga", True), (".", False)), 0.94)])
LABELS = [
    (5.48, 9.95, "boleh masak"),
]
HEADLINES = [
    (5.48, 6.95, G(("Buat ", False), ("bubur", True), (" ✓", False))),
    (6.98, 8.27, G(("Masak ", False), ("nasi", True), (" ✓", False))),
    (8.30, 9.45, G(("Masak ", False), ("gulai", True), (" ✓", False))),
    (9.48, 10.00, G(("Semua ", False), ("boleh.", True))),
    (10.04, 11.26, G(("Pelbagai ", False), ("warna.", True))),
]
PANELS = [
    dict(start=3.06, end=5.44, label="set periuk ni", title=("Stainless", "steel."),
         items=[(3.10, "01", G(("5 in 1", True), (" satu harga", False))), (3.48, "02", "Stainless steel"),
                (4.46, "03", G(("Tak ", False), ("berkarat", True)))]),
]
CTA = dict(at=11.28, y=1150, kicker="STAINLESS STEEL", name=[G(("Set Periuk", False)), G(("5 in 1", True))],
           desc=G(("Tak berkarat. ", False), ("Pelbagai warna", True), (".", False)),
           button="Tekan beg kuning", button_at=11.82)
COVERS = [  # at = masa video ASAL
    dict(at=18.0, label="5 in 1", kicker="Stainless steel", name=[G(("Set Periuk", False)), G(("5 in 1", True))],
         points=[G(("Tak ", False), ("berkarat", True)), G(("Satu ", False), ("harga", True))]),
    dict(at=12.5, label="boleh masak", kicker="Semua boleh", name=[G(("Set Periuk", False)), G(("5 in 1", True))],
         points=[G(("Bubur · nasi · ", False), ("gulai", True))]),
]
