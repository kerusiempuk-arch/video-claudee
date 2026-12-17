# Atap hiasan (Drive 1KE2tkMYpfdry6aFFkcxrEvHPLnTs0RjI)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.66, 1.86),    # "Ha,"
    (3.50, 3.96),    # "Ha,"
    (4.86, 5.24),    # "Okay,"
    (9.08, 9.64),    # "Okay,"
    (10.58, 11.18),  # "Okay,"
    (13.26, 13.64),  # "Ha,"
    (22.25, 25.46),  # ambilan pertama "Berminat dengan atap hiasan" (simpan ambilan lengkap ke beg kuning)
]
SRC_END = 28.85     # bunyi hujung selepas "ni"
TAIL = 1.5
PUNCH_Y = 0.25
# ---------- overlay – masa ikut video SELEPAS dipotong
END = 20.92
HEAD_Y = 1450         # kepala dekat atas + atap dipegang di dada → tajuk di bawah atap
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=7.0, crop=(0, 540, 1080, 560))   # atap penuh di pagar
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.20, [("Atap", 0.00, True), ("hiasan", 0.50, True)]),
    (1.96, [("Tengok", 1.22, False), ("aku", 1.46, False), ("gantung", 1.64, False)]),
    (2.90, [("pada", 1.98, False), ("pagar", 2.24, True), ("ni", 2.60, False)]),
    (3.54, [("sampai", 2.92, False), ("ke", 3.12, False), ("sini", 3.30, False)]),
    (4.14, [("Panjang", 3.56, False), ("ni", 3.94, False)]),
    (5.00, [("3", 4.18, True), ("meter", 4.44, True)]),
    (5.76, [("lebar", 5.16, False), ("dia", 5.44, False)]),
    (6.88, [("0.5", 5.78, True), ("meter", 6.44, True)]),
    (7.50, [("atas", 6.88, False), ("bawah", 7.16, False)]),
    (8.26, [("Atap", 7.60, True), ("ni", 7.74, False), ("dia", 8.08, False)]),
    (8.92, [("tahan", 8.28, False), ("panas", 8.48, True)]),
    (9.50, [("dan", 8.94, False), ("hujan", 9.16, True)]),
    (10.50, [("Buat", 9.54, False), ("hiasan", 9.70, True)]),
    (11.30, [("sangat", 10.52, False), ("cantik", 10.80, True)]),
    # 11.44–12.48 "Buat deku ke" – perkataan tak jelas, tiada kapsyen
    (13.50, [("nak", 12.90, False), ("gantung", 13.06, False)]),
    (14.96, [("pada", 13.52, False), ("gazebo", 14.06, True), ("ke", 14.72, False)]),
    (16.26, [("pada", 15.18, False), ("serambi", 15.30, True), ("rumah", 15.66, False), ("ke", 16.02, False)]),
    (17.12, [("ataupun", 16.42, False), ("mana-mana", 16.70, False)]),
    (17.95, [("tempat", 17.12, False), ("yang", 17.34, False), ("sesuai", 17.46, True)]),
]
HOOK = dict(end=3.54, x=40, y=1250, kicker="Hiasan rumah", title="Atap.", title_at=0.05,
            sub=[(G(("Atap ", False), ("hiasan", True), (".", False)), 0.50)])
LABELS = [  # (mula, tamat, teks)
    (3.56, 7.55, "saiz"),
    (12.90, 17.95, "sesuai untuk"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.56, 5.12, G(("Panjang ", False), ("3 m", True))),
    (5.16, 7.55, G(("Lebar ", False), ("0.5 m", True))),
    (10.52, 12.88, G(("Sangat ", False), ("cantik.", True))),
    (12.90, 15.12, G(("Gazebo", True), (" ✓", False))),
    (15.18, 16.40, G(("Serambi", True), (" rumah ✓", False))),
    (16.42, 17.95, G(("Tempat ", False), ("sesuai", True), (" ✓", False))),
]
PANELS = [
    dict(start=7.60, end=10.50, label="atap ni", title=("Tahan", "panas & hujan."),
         items=[(8.48, "01", G(("Tahan ", False), ("panas", True))),
                (9.16, "02", G(("Tahan ", False), ("hujan", True))),
                (9.70, "03", G(("Buat ", False), ("hiasan", True)))]),
]
CTA = dict(at=17.98, y=1150, kicker="HIASAN RUMAH", name=[G(("Atap", False)), G(("Hiasan", True))],
           desc=G(("Panjang 3 m · lebar 0.5 m. ", False), ("Tahan panas & hujan", True), (".", False)),
           button="Tekan beg kuning", button_at=18.10)
COVERS = [  # at = masa ASAL
    dict(at=7.0, label="hiasan rumah", kicker="Tahan panas & hujan", name=[G(("Atap", False)), G(("Hiasan", True))],
         points=[G(("Panjang ", False), ("3 meter", True))]),
    dict(at=16.0, label="sesuai untuk", kicker="Sangat cantik", name=[G(("Atap", False)), G(("Hiasan", True))],
         points=[G(("Pagar · ", False), ("gazebo", True)), G(("Serambi ", False), ("rumah", True))]),
]
