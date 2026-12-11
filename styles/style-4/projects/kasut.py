# Kasut Slip-On (Drive 1BJiYpAy0H9doAjcUhrVb9TXhIPk_eUdl)
REMOVE = [
    (3.38, 3.66),     # "Haa" sebelum "kalau"
    (13.95, 14.40),   # "Okay."
    (19.22, 23.70),   # "Nak tahu berapa?" (ambilan pertama) + "Ada ke abah lah pula." → simpan ambilan terakhir
]
TAIL = 1.0
PUNCH_Y = 0.5         # kebanyakan tiada muka (tangan + kasut)

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.55
HEAD_Y = 105          # tiada kepala dalam frame sehingga CTA
LABEL_Y = 46
PHOTO = dict(at=18.0, crop=(60, 620, 960, 1000))   # sepasang kasut dipegang (kad panel + CTA)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.98, [("Nah,", 0.00, False), ("guys.", 0.84, False)]),
    (1.92, [("Tengok", 1.04, False), ("pakai", 1.40, False), ("kasut", 1.58, True)]),
    (3.00, [("ni", 1.92, False), ("lagi", 2.18, False), ("smart.", 2.54, True)]),
    (4.15, [("Kalau", 3.16, False), ("dah", 3.30, False), ("pudar,", 3.56, False)]),
    (5.00, [("kita", 4.32, False), ("boleh", 4.42, False), ("polish", 4.66, True)]),
    (5.80, [("kasut", 5.00, False), ("ni.", 5.44, False)]),
    (6.80, [("Nah,", 5.98, False), ("tengok", 6.20, False), ("tapak", 6.36, True)]),
    (7.26, [("dia", 6.80, False), ("pun.", 7.02, False)]),
    (8.00, [("Anti-slip.", 7.32, True)]),
    (9.05, [("Jalan", 8.04, False), ("tempat", 8.30, False), ("basah,", 8.58, True)]),
    (9.85, [("lantai", 9.18, False), ("basah,", 9.40, True)]),
    (10.95, [("dia", 9.88, False), ("tak", 10.04, False), ("licin.", 10.20, True)]),
    (12.25, [("Pakai", 11.18, False), ("sangat", 11.34, False), ("selesa,", 11.64, True)]),
    (13.55, [("nampak", 12.46, False), ("simple", 12.68, True), ("saja.", 13.18, False)]),
    (14.56, [("Harga", 13.82, False), ("memang", 14.24, False)]),
    (15.25, [("sangat", 14.56, False), ("murah.", 14.84, True)]),
]
HOOK = dict(end=2.98, x=40, y=110, kicker="Kasut slip-on", title="Smart.", title_at=0.30,
            sub=[(G(("Pakai ", False), ("kasut", True), (" ni", False)), 1.40), (G((" lagi ", False), ("smart", True)), 2.18)])
LABELS = [  # (mula, tamat, teks)
    (3.16, 5.85, "kasut ni"),
    (5.98, 10.95, "tapak dia"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.16, 4.30, G(("Dah ", False), ("pudar?", True))),
    (4.32, 5.85, G(("Boleh ", False), ("polish.", True))),
    (5.98, 7.30, G(("Tengok ", False), ("tapak.", True))),
    (7.32, 8.02, G(("Anti-", False), ("slip.", True))),
    (8.04, 9.15, G(("Tempat ", False), ("basah", True), (" ✓", False))),
    (9.18, 9.86, G(("Lantai ", False), ("basah", True), (" ✓", False))),
    (9.88, 10.98, G(("Tak ", False), ("licin.", True))),
]
PANELS = [
    dict(start=11.10, end=15.25, label="kasut ni", title=("Pakai", "selesa."),
         items=[(11.64, "01", G(("Sangat ", False), ("selesa", True))), (12.68, "02", "Nampak simple"),
                (14.84, "03", G(("Harga ", False), ("murah", True)))]),
]
CTA = dict(at=15.36, y=1150, kicker="NAK TAHU BERAPA?", name=[G(("Kasut", False)), G(("Slip-On", True))],
           desc=G(("Tapak ", False), ("anti-slip", True), (". Boleh polish · harga murah.", False)),
           button="Tekan beg kuning", button_at=15.50)
COVERS = [  # at = masa video ASAL
    dict(at=25.5, label="kasut slip-on", kicker="Pakai lagi smart", name=[G(("Kasut", False)), G(("Slip-On", True))],
         points=[G(("Tapak ", False), ("anti-slip", True))]),
    dict(at=9.0, label="tapak dia", kicker="Lantai basah tak licin", name=[G(("Kasut", False)), G(("Slip-On", True))],
         points=[G(("Boleh ", False), ("polish", True)), G(("Harga ", False), ("murah", True))]),
]
