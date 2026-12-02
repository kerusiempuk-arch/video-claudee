# Mainan blok Ninjago Block Series (Drive 18XNhbfb1_o3PnOde_TTvHPbnDqQPTYHo)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 4.90),    # "jangan awak bunyi kerusi" (cakap kat orang lain) + senyap
    (10.32, 10.58),  # bunyi pendek
    (11.55, 13.86),  # "okay" + "dengan bagi benda," (tersalah mula)
    (16.28, 17.20),  # "okey"
    (22.05, 22.51),  # "okay"
    (27.22, 28.22),  # "air ini" (tak jelas)
    (29.08, 30.64),  # "ke pentah ok" (tak jelas + filler)
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 19.65
HEAD_Y = 640          # kepala tinggi dalam frame (tiada ruang atas) → tajuk di paras dada
LABEL_Y = 46
CAPTION_Y = 1640      # produk dipegang di 840–1410 → kapsyen di bawah produk
PHOTO = dict(at=21.0, crop=(150, 780, 900, 700))
G = lambda *p: list(p)
CAPTIONS = [
    (1.55, [("Ninjago", 0.00, True), ("Block", 0.74, False), ("Series", 1.02, False)]),
    (3.40, [("Tengok", 1.66, False), ("hari", 2.18, False), ("ini", 2.84, False)]),
    (4.40, [("anak", 3.50, False), ("aku", 3.56, False), ("buat apa", 3.76, True)]),
    (4.90, [("Entah", 4.52, False)]),
    (5.80, [("Aku", 4.94, False), ("pun", 5.02, False), ("tak pasti", 5.16, True)]),
    (7.02, [("Dengan", 5.86, False), ("beli", 6.10, False), ("mainan", 6.42, True)]),
    (8.25, [("Ninjago", 7.06, True), ("Block", 7.54, False), ("Series", 7.76, False)]),
    (9.30, [("dapat", 8.30, False), ("memupuk", 8.44, True)]),
    (10.20, [("minat", 9.34, True), ("anak", 9.60, False), ("untuk", 9.92, False)]),
    (11.00, [("belajar", 10.24, True)]),
    (11.70, [("lebih", 11.02, False), ("fokus", 11.10, True)]),
    (12.50, [("lebih", 11.74, False), ("kreatif", 11.92, True)]),
    (13.74, [("Macam-macam", 12.72, False), ("boleh", 13.18, False), ("buat", 13.42, True)]),
    (14.48, [("Buat", 13.76, False), ("robot", 13.94, True)]),
    (15.42, [("buat", 14.52, False), ("bangunan", 14.68, True)]),
    (16.05, [("buat", 15.46, False), ("rumah", 15.58, True)]),
    (16.64, [("buat", 16.08, False), ("kapal", 16.22, True)]),
    (17.50, [("buat", 16.68, False), ("menara", 16.88, True)]),
]
HOOK = dict(end=4.45, x=40, y=420, kicker="Mainan blok anak", title="Ninjago.", title_at=0.0,
            sub=[(G(("Block ", True), ("Series.", False)), 0.74),
                 (G(("Anak aku buat ", False), ("apa?", True)), 3.50)])
LABELS = [
    (5.86, 8.40, "mainan ni"),
    (12.72, 17.45, "boleh buat"),
]
HEADLINES = [
    (4.52, 5.80, G(("Entah, ", False), ("tak pasti.", True))),
    (5.86, 8.40, G(("Mainan ", False), ("blok", True))),
    (12.72, 13.74, G(("Macam-", False), ("macam.", True))),
    (13.76, 14.50, G(("Robot", True), (" ✓", False))),
    (14.52, 15.44, G(("Bangunan", True), (" ✓", False))),
    (15.46, 16.06, G(("Rumah", True), (" ✓", False))),
    (16.08, 16.66, G(("Kapal", True), (" ✓", False))),
    (16.68, 17.46, G(("Menara", True), (" ✓", False))),
]
PANELS = [
    dict(start=8.40, end=12.55, label="dapat memupuk", title=("Minat", "belajar"),
         items=[(9.34, "01", "Minat belajar"), (11.02, "02", "Lebih fokus"),
                (11.74, "03", G(("Lebih ", False), ("kreatif", True)))]),
]
CTA = dict(at=17.50, y=1150, kicker="MAINAN BLOK", name=[G(("Ninjago", False)), G(("Block Series", True))],
           desc=G(("Lebih fokus. ", False), ("Lebih kreatif", True), (".", False)),
           button="Tekan beg kuning", button_at=17.54)
COVERS = [  # at = masa video ASAL
    dict(at=21.0, label="mainan blok", kicker="Lebih kreatif", name=[G(("Ninjago", False)), G(("Block Series", True))],
         points=[G(("Fokus · ", False), ("kreatif", True))]),
    dict(at=25.5, label="boleh buat", kicker="Macam-macam boleh buat", name=[G(("Ninjago", False)), G(("Block Series", True))],
         points=[G(("Robot · ", False), ("bangunan", True)), G(("Rumah · ", False), ("menara", True))]),
]
