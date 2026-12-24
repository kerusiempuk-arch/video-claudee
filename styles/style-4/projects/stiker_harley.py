# Stiker Harley – helmet & motor (Drive 1B9fBx8W2CYfszkqor4rlTvzagmy4mz9U)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 0.14),     # senyap di awal
    (4.35, 4.52),    # jeda
    (6.02, 6.365),   # jeda + "haa" (sebelum "ni" – "n" bermula 6.37)
    (8.82, 8.88),    # jeda (potongan punch-in ke CTA). Jangan potong jeda 7.40–7.72: "h" dalam "harga" hilang
]
SRC_END = 13.85
PAD = 0.12
MIN_SILENCE = 0.45    # 0.36 memotong jeda kecil dalam "ni | stiker" (segmen 0.2 s)
TAIL = 0.9
PUNCH_Y = 0.02        # kepala di bucu atas frame – jangan terpotong semasa punch-in

# ---------- overlay – masa ikut video SELEPAS dipotong
# jenama disebut sahaja (tak nampak pada stiker) → nama generik di hook/CTA/cover; kapsyen kekal perkataan yang disebut
END = 13.13
HEAD_Y = 690          # dada, antara dagu dan stiker (780 kena tangan pada 5.5 s)
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=12.5, crop=(270, 815, 640, 486))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (0.68, [("Stiker", 0.10, True)]),
    (1.80, [("Harley", 0.70, False), ("Davidson", 1.00, False)]),
    (3.36, [("Tampal", 1.95, False), ("pada", 2.44, False), ("helmet", 2.72, True)]),
    (4.21, [("pada", 3.40, False), ("motor", 3.58, True)]),
    (4.88, [("Mana-mana", 4.32, False)]),
    (5.70, [("geng", 4.90, False), ("Harley", 5.20, False), ("tu", 5.46, False)]),
    (7.04, [("ni", 5.72, False), ("stiker", 6.12, True), ("dia", 6.56, False)]),
    (8.18, [("harga", 7.07, False), ("pun", 7.44, False), ("sangat", 7.60, False), ("murah", 7.84, True)]),
]
HOOK = dict(end=4.10, x=40, y=1150, kicker="Untuk geng motor", title="Stiker.", title_at=0.30,
            sub=[(G(("Tampal ", False), ("helmet", True)), 2.72),
                 (G(("& ", False), ("motor", True), (".", False)), 3.58)])
LABELS = [(4.30, 5.66, "geng motor")]
HEADLINES = [
    (4.32, 5.66, G(("Mana-mana ", False), ("geng.", True))),
]
PANELS = [
    dict(start=5.70, end=8.22, label="ni stiker dia", title=("Sangat", "murah."),
         items=[(5.95, "01", G(("Tampal pada ", False), ("helmet", True))),
                (6.50, "02", G(("Tampal pada ", False), ("motor", True))),
                (7.07, "03", G(("Harga ", False), ("sangat murah", True)))]),
]
CTA = dict(at=8.22, y=1150, kicker="HELMET & MOTOR", name=[G(("Stiker", False)), G(("Motor", True))],
           desc=G(("Tampal pada helmet & motor. ", False), ("Harga murah", True), (".", False)),
           button="Tekan beg kuning", button_at=9.60)
COVERS = [  # at = masa ASAL
    dict(at=1.0, y=1120, label="stiker motor", kicker="Untuk geng motor", name=[G(("Stiker", False)), G(("Motor", True))],
         points=[G(("Tampal pada ", False), ("helmet & motor", True)), G(("Harga ", False), ("sangat murah", True))]),
    dict(at=12.5, y=1120, label="helmet & motor", kicker="Harga sangat murah", name=[G(("Stiker", False)), G(("Motor", True))],
         points=[G(("Tampal pada ", False), ("helmet & motor", True))]),
]
