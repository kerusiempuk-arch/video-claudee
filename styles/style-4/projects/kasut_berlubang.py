# Kasut Berlubang (Drive 18YrGZ7ihj98xQMXh2sJjSi_hOrZN5bnv)
REMOVE = [
    (0.00, 0.70),    # "Haa," (kasut @0.82)
    (2.16, 2.48),    # "Haa,"
    (6.95, 7.52),    # "Haa,"
    (11.10, 12.18),  # "Okay. Haa,"
    (14.32, 14.76),  # "Haa,"
    (18.85, 19.36),  # "Haa,"
    (20.70, 21.10),  # "Haa,"
]
SRC_END = 30.90     # bunyi sampah selepas 31.0
TAIL = 1.0
PUNCH_Y = 0.5         # tiada muka (badan + kasut)

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.30
HEAD_Y = 165          # tiada muka; tajuk panjang bertindih pil label → turun sedikit
LABEL_Y = 46
PHOTO = dict(at=2.0, crop=(0, 760, 1080, 820))   # dua kasut penuh
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.50, [("Kasut", 0.00, False), ("lain", 0.60, False), ("daripada", 0.82, False), ("lain", 1.10, False)]),
    (2.30, [("dia", 1.56, False), ("berlubang", 1.64, True)]),
    (3.80, [("Kalau", 2.32, False), ("pakai", 2.72, False), ("lama-lama", 3.14, False)]),
    (5.30, [("pun", 3.80, False), ("tetap", 4.14, False), ("rasa", 4.40, False), ("selesa", 4.66, True)]),
    (6.80, [("Angin,", 5.44, True), ("udara", 6.08, True)]),
    (8.30, [("dia", 6.86, False), ("dapat", 7.24, False), ("masuk", 7.36, False), ("ke", 7.70, False), ("dalam", 7.92, False)]),
    (9.95, [("Bagi", 8.36, False), ("tapak", 8.68, False), ("dia", 8.90, False), ("ni", 9.10, False), ("dalam", 9.30, False)]),
    (10.25, [("span", 9.98, True)]),
    (11.85, [("Kalau", 10.28, False), ("kotor", 10.70, True), ("dah", 11.16, False), ("berbau", 11.32, True)]),
    (12.90, [("kita", 11.90, False), ("boleh", 12.04, False), ("keluar", 12.26, True)]),
    (13.95, [("kita", 12.96, False), ("boleh", 13.10, False), ("cuci", 13.30, True)]),
]
HOOK = dict(end=5.30, x=40, y=110, kicker="Kasut lain daripada lain", title="Berlubang.", title_at=0.90,
            sub=[(G(("Pakai lama pun ", False), ("selesa", True)), 4.40)])
LABELS = [  # (mula, tamat, teks)
    (5.40, 8.30, "angin masuk"),
    (8.36, 13.95, "tapak dalam"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.44, 8.30, G(("Udara ", False), ("masuk", True), (" ✓", False))),
    (8.68, 10.25, G(("Tapak ", False), ("span.", True))),
    (10.28, 11.85, G(("Kotor? ", False), ("Berbau?", True))),
    (11.90, 13.95, G(("Boleh ", False), ("cuci", True), (" ✓", False))),
]
PANELS = [
    dict(start=14.04, end=18.25, label="tapak luar", title=("Memang", "anti-slip."),
         items=[(14.96, "01", G(("Anti-", False), ("slip", True))), (16.44, "02", "Lantai basah"),
                (17.50, "03", G(("Lebih ", False), ("selamat", True)))]),
]
CAPTIONS += [
    (15.90, [("Tapak", 14.04, False), ("dia", 14.22, False), ("tengok", 14.40, False), ("memang", 14.68, False), ("anti-slip", 14.96, True)]),
    (17.40, [("Jalan", 15.94, False), ("kat", 16.22, False), ("lantai", 16.44, False), ("basah", 16.86, True)]),
    (18.25, [("lebih", 17.50, False), ("selamat", 17.60, True)]),
]
CTA = dict(at=18.34, y=1150, kicker="LAIN DARIPADA LAIN", name=[G(("Kasut", False)), G(("Berlubang", True))],
           desc=G(("Udara masuk. ", False), ("Tapak span", True), (" · anti-slip.", False)),
           button="Tekan beg kuning", button_at=19.00)
COVERS = [  # at = masa video ASAL
    dict(at=2.0, label="kasut ni", kicker="Lain daripada lain", name=[G(("Kasut", False)), G(("Berlubang", True))],
         points=[G(("Udara ", False), ("masuk", True)), G(("Tapak ", False), ("span", True))]),
    dict(at=20.5, label="tapak luar", kicker="Lantai basah lebih selamat", name=[G(("Kasut", False)), G(("Berlubang", True))],
         points=[G(("Memang ", False), ("anti-slip", True))]),
]
