# Atap hiasan (Drive 1Go12kf2DF8_KVy6Y--fNOLkLnC2gk9pM)
REMOVE = [
    (3.02, 3.52),    # "okey"
    (11.70, 12.06),  # "okey"
    (19.45, 20.12),  # "okey"
    (23.00, 23.93),  # "okey" + nafas
]
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 29.18
# kepala di bucu atas (shot dekat) + atap dipegang di dada → tajuk di bawah produk
HEAD_Y = 1450
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=9.0, crop=(100, 480, 960, 720))   # atap penuh terbentang
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.56, [("Aku", 0.00, False)]),
    (1.04, [("gantung", 0.56, True)]),
    (2.22, [("pada", 1.04, False), ("pagar", 1.80, True)]),
    (3.20, [("kat", 2.22, False), ("rumah", 2.48, False), ("aku", 2.72, False)]),
    (4.70, [("Nampak", 3.34, False), ("lagi", 3.68, False), ("cantik", 3.92, True)]),
    (5.70, [("Tambah", 4.86, False), ("pula", 5.20, False), ("nanti", 5.44, False)]),
    (6.48, [("waktu", 5.70, False), ("malam", 5.92, True)]),
    (8.30, [("lampu", 7.46, True), ("ni", 8.00, False)]),
    (9.30, [("Dia", 8.38, False), ("akan", 8.52, False), ("hidup", 8.70, True)]),
    (9.94, [("Lagi", 9.38, False), ("meriah", 9.58, True)]),
    (10.70, [("rumah", 9.94, False), ("aku", 10.26, False)]),
    (12.20, [("Atap", 10.95, False), ("hiasan", 11.32, True)]),
    (12.94, [("panjangnya", 12.20, False)]),
    (13.50, [("dari", 12.94, False), ("sini", 13.12, False)]),
    (14.04, [("ke", 13.50, False), ("sana", 13.70, False)]),
    (15.20, [("3", 14.04, True), ("meter", 14.54, True)]),
    (15.78, [("Lebar", 15.28, True), ("dia", 15.60, False)]),
    (16.42, [("atas", 15.78, False), ("ke", 16.00, False), ("bawah", 16.16, False)]),
    (17.50, [("0.5", 16.42, True), ("meter", 17.04, True)]),
    (18.60, [("Dia", 17.58, False), ("tahan", 17.78, False), ("panas", 18.08, True)]),
    (19.25, [("tahan", 18.70, False), ("hujan", 18.80, True)]),
    (20.30, [("Susah", 19.34, False), ("nak", 19.64, False), ("reput", 19.76, True)]),
    (21.34, [("Nak", 20.44, False), ("buat", 20.66, False), ("hiasan", 20.84, False)]),
    (22.60, [("gantung", 21.38, False), ("pada", 21.64, False), ("pagar", 21.84, True)]),
    (23.20, [("Gantung", 22.68, False), ("pada", 22.98, False)]),
    (23.95, [("serambi", 23.20, True), ("rumah", 23.64, False)]),
    (24.95, [("pada", 23.98, False), ("gazebo", 24.16, True)]),
    (25.72, [("sangat", 25.00, False), ("sesuai", 25.18, True)]),
]
HOOK = dict(end=4.70, x=40, y=110, kicker="Hiasan rumah", title="Atap.", title_at=0.30,
            sub=[(G(("Gantung pada ", False), ("pagar", True), (",", False)), 0.56),
                 (G(("nampak lagi ", False), ("cantik", True), (".", False)), 3.34)])
LABELS = [  # (mula, tamat, teks)
    (4.86, 10.70, "tambah pula"),
    (10.95, 17.50, "saiz"),
    (20.44, 25.72, "sesuai untuk"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.70, 7.42, G(("Waktu ", False), ("malam", True))),
    (7.46, 8.34, G(("Tambah ", False), ("lampu", True))),
    (8.38, 10.70, G(("Lagi ", False), ("meriah.", True))),
    (12.20, 15.24, G(("Panjang ", False), ("3 meter", True))),
    (15.28, 17.52, G(("Lebar ", False), ("0.5 meter", True))),
    (20.44, 22.64, G(("Pada ", False), ("pagar", True), (" ✓", False))),
    (22.68, 23.95, G(("Serambi", True), (" rumah ✓", False))),
    (23.98, 24.97, G(("Pada ", False), ("gazebo", True), (" ✓", False))),
    (25.00, 25.72, G(("Sangat ", False), ("sesuai.", True))),
]
PANELS = [
    dict(start=17.58, end=20.38, label="tahan lasak", title=("Tahan", "panas."),
         items=[(17.78, "01", "Tahan panas"), (18.70, "02", "Tahan hujan"), (19.34, "03", G(("Susah ", False), ("reput", True)))]),
]
CTA = dict(at=25.74, y=1150, kicker="HIASAN RUMAH", name=[G(("Atap", False)), G(("Hiasan", True))],
           desc=G(("Panjang 3 meter. ", False), ("Tahan panas & hujan", True), (".", False)),
           button="Tekan beg kuning", button_at=26.00)
COVERS = [  # at = masa video ASAL
    dict(at=9.0, label="hiasan rumah", kicker="Panjang 3 meter", name=[G(("Atap", False)), G(("Hiasan", True))],
         points=[G(("Tahan ", False), ("panas & hujan", True))]),
    dict(at=26.0, label="sesuai untuk", kicker="Pagar · serambi · gazebo", name=[G(("Atap", False)), G(("Hiasan", True))],
         points=[G(("Susah ", False), ("reput", True))]),
]
