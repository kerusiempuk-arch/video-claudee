# Pelapik mesin basuh / peti sejuk beroda boleh laras (Drive 1Rz9cv3iEPVks5Rz5CnYd5-qFLwpLR2-D)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.30, 4.98),    # "nah"
    (5.64, 5.86),    # jeda
    (9.30, 10.33),   # jeda + "ha"
    (14.36, 14.78),  # jeda
    (17.62, 18.72),  # "Barang sangat…" (mula ayat tergantung) → simpan "harga, sangat murah"
]
SRC_END = 21.25      # buang bunyi pendek selepas CTA
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.52
HEAD_Y = 800          # berdiri, kepala di atas frame (shot lebar + close-up) → paras dada
LABEL_Y = 46
PHOTO = dict(at=9.5, crop=(0, 1000, 1000, 760))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.90, [("Pelapik", 0.32, True), ("untuk", 0.92, False)]),
    (2.00, [("mesin", 1.18, False), ("basuh", 1.44, True)]),
    (3.30, [("Nak", 2.46, False), ("lapik", 2.70, False), ("untuk", 3.14, False)]),
    (4.30, [("peti", 3.34, True), ("sejuk", 3.56, True), ("pun", 3.78, False), ("boleh", 4.00, False)]),
    (5.10, [("Tengok", 4.52, False), ("di", 5.04, False)]),
    (6.60, [("bawah", 5.14, False), ("dia", 5.66, False), ("ada", 5.84, False), ("roda", 5.98, True)]),
    (8.35, [("Ada", 6.74, False), ("banyak", 7.16, False), ("roda", 7.62, True), ("dia", 8.12, False)]),
    (9.55, [("Kita", 8.54, False), ("boleh", 8.68, False), ("nak", 8.88, False), ("laras", 9.08, True)]),
    (10.60, [("nak", 9.70, False), ("panjang", 9.82, True)]),
    (11.40, [("nak", 10.70, False), ("pendek", 10.84, True)]),
    (12.35, [("Yang", 11.56, False), ("ini", 11.82, False), ("pun", 11.90, False), ("sama", 11.94, False)]),
    (13.62, [("Ikut", 12.60, False), ("kesesuaian", 12.84, True)]),
    (14.30, [("barang", 13.64, True), ("yang", 13.92, False), ("kita", 14.00, False)]),
    (15.10, [("nak", 14.22, False), ("letak", 14.34, False)]),
    (16.15, [("Harga", 15.28, False), ("sangat", 15.48, False), ("murah", 15.72, True)]),
]
HOOK = dict(end=4.35, x=40, y=620, kicker="Mesin basuh · peti sejuk", title="Pelapik.", title_at=0.32,
            sub=[(G(("Untuk ", False), ("mesin basuh", True), (",", False)), 1.18),
                 (G(("peti sejuk", True), (" pun boleh.", False)), 3.34)])
LABELS = [  # (mula, tamat, teks)
    (4.52, 8.40, "bawah dia"),
    (12.55, 15.10, "ikut barang"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.98, 7.10, G(("Ada ", False), ("roda.", True))),
    (7.16, 8.45, G(("Banyak ", False), ("roda.", True))),
    (12.84, 13.62, G(("Ikut ", False), ("kesesuaian.", True))),
    (13.64, 15.15, G(("Ikut ", False), ("barang.", True))),
    (15.28, 16.18, G(("Harga ", False), ("murah.", True))),
]
PANELS = [
    dict(start=8.50, end=12.40, label="boleh laras", title=("Boleh", "laras."),
         items=[(9.08, "01", "Boleh laras"), (9.82, "02", G(("Nak ", False), ("panjang", True))), (10.84, "03", G(("Nak ", False), ("pendek", True)))]),
]
CTA = dict(at=16.14, y=1150, kicker="MESIN BASUH · PETI SEJUK", name=[G(("Pelapik", False)), G(("Beroda", True))],
           desc=G(("Banyak roda. ", False), ("Boleh laras", True), (".", False)),
           button="Tekan beg kuning", button_at=16.30, photo_y=800)
COVERS = [  # at = masa video ASAL
    dict(at=19.5, y=560, label="mesin basuh", kicker="Peti sejuk pun boleh", name=[G(("Pelapik", False)), G(("Beroda", True))],
         points=[G(("Banyak ", False), ("roda", True)), G(("Boleh ", False), ("laras", True), (" panjang · pendek", False))]),
    dict(at=13.0, label="boleh laras", kicker="Mesin basuh · peti sejuk", name=[G(("Pelapik", False)), G(("Beroda", True))],
         points=[G(("Boleh ", False), ("laras", True)), G(("Harga ", False), ("murah", True))]),
]
