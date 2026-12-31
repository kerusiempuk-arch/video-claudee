# Stand Roller boleh laras – peti ais & mesin basuh (Drive 16kO9ZdqGYYTwDlskgxDBE5r-1qbL9npd)
# Produk sama pernah diedit: styles/style-2/projects/stand_roller.py (video lain)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.95, 6.04),    # "Kalau tak nak," (owner minta buang)
    (9.02, 9.29),    # "aa" melekat pada "boleh bergerak"
    (18.50, 19.68),  # bunyi barang + "okay, haa"
    (21.16, 24.42),  # bunyi klik semasa laras
    (25.08, 25.27),  # "haa" sebelum "kita"
    (27.78, 29.99),  # bunyi barang + "Barang," ambilan pertama (diulang) + "aa"
    (33.34, 35.62),  # "Berminat dengan stand…" tergantung (diulang penuh)
]
TAIL = 1.0
PAD = 0.12
MIN_SILENCE = 0.36
PUNCH_Y = 0.25
CAPTION_PILL = True   # lantai cerah + tangan di belakang kapsyen
CTA_DARK = True       # lantai cerah di belakang teks CTA

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 29.17
HEAD_Y = 720          # duduk di lantai, kepala dekat atas → tajuk di dada (baju maroon)
CAPTION_Y = 1080      # atas seluar gelap, di atas produk (produk di lantai ~1230–1800)
PHOTO = dict(at=32.7, crop=(0, 950, 1080, 830))
G = lambda *p: list(p)
CAPTIONS = [
    (1.10, [("Stand", 0.00, False), ("roller,", 0.40, True)]),
    (2.30, [("aku", 1.16, False), ("nak", 1.40, False), ("letak", 1.54, False)]),
    (3.50, [("bawah", 2.34, False), ("peti", 2.84, True), ("ais", 3.20, True)]),
    (4.48, [("rumah", 3.50, False), ("aku.", 3.92, False)]),
    (5.29, [("kita", 4.61, False), ("nak", 4.83, False), ("guna", 4.99, False)]),
    (6.13, [("untuk", 5.29, False), ("letak", 5.57, False)]),
    (7.47, [("mesin", 6.15, True), ("basuh", 6.47, True), ("pun boleh,", 6.83, False)]),
    (8.32, [("boleh", 7.54, False), ("bergerak", 7.68, True)]),
    (9.41, [("depan", 8.32, True), ("belakang.", 8.76, True)]),
    (10.07, [("Lepas", 9.46, False), ("tu,", 9.62, False), ("saiz", 9.74, True)]),
    (10.68, [("kita", 10.08, False), ("boleh", 10.38, False)]),
    (11.47, [("nak", 10.68, False), ("adjust,", 10.98, True)]),
    (12.72, [("nak", 11.82, False), ("panjang,", 12.02, True)]),
    (13.63, [("nak", 12.76, False), ("pendek,", 12.94, True)]),
    (14.54, [("ikut", 13.68, False), ("kesesuaian", 13.98, False)]),
    (15.57, [("saiz", 14.84, True), ("barang", 15.14, True)]),
    (16.39, [("yang kita", 15.58, False), ("nak", 15.78, False), ("letak.", 15.94, False)]),
    (17.30, [("Bila", 16.44, False), ("dah", 16.64, False), ("sesuai,", 16.82, True)]),
    (18.02, [("dah", 17.34, False), ("ngam,", 17.48, True)]),
    (18.47, [("roller", 18.03, False), ("ni", 18.28, False)]),
    (19.23, [("kita", 18.50, False), ("boleh", 18.78, False), ("lock", 19.00, True)]),
    (19.89, [("macam", 19.24, False), ("tu.", 19.56, False)]),
    (20.37, [("Jadinya", 19.96, False), ("dia", 20.18, False)]),
    (21.15, [("tak", 20.38, True), ("bergerak.", 20.54, True)]),
    (21.75, [("Barang", 20.93, False), ("simple", 21.27, True)]),
    (22.42, [("saja,", 21.75, False), ("tapi", 22.05, False)]),
    (23.18, [("sangat", 22.43, False), ("kuat,", 22.75, True)]),
    (24.25, [("sangat", 23.21, False), ("berguna.", 23.53, True)]),
]
HOOK = dict(end=4.45, x=560, y=60, kicker="Aku nak letak", title="Roller.", title_at=0.25,
            sub=[(G(("Bawah ", False), ("peti ais", True)), 2.34)])
LABELS = [  # close-up sahaja (shot muka: kepala di kiri atas)
    (18.07, 21.12, "boleh lock"),
]
HEADLINES = [
    (6.15, 7.47, G(("Mesin ", False), ("basuh", True), (" ✓", True))),
    (7.68, 9.39, G(("Boleh ", False), ("gerak.", True))),
    (22.43, 23.18, G(("Sangat ", False), ("kuat.", True))),
    (23.22, 24.25, G(("Sangat ", False), ("berguna.", True))),
]
PANELS = [
    dict(start=10.82, end=16.37, label="saiz", title=("Boleh", "adjust."),
         items=[(12.02, "01", G(("Nak ", False), ("panjang", True))),
                (12.94, "02", G(("Nak ", False), ("pendek", True))),
                (14.84, "03", G(("Ikut ", False), ("saiz barang", True)))]),
]
CTA = dict(at=24.40, y=1230, photo_y=330, kicker="ADJUSTABLE", name=[G(("Stand", False)), G(("Roller", True))],
           desc=G(("Peti ais & mesin basuh. ", False), ("Boleh lock", True), (".", False)),
           button="Tekan beg kuning", button_at=25.90)
COVERS = [  # at = masa video ASAL
    dict(at=32.7, y=640, label="boleh adjust", kicker="Peti ais & mesin basuh", name=[G(("Stand", False)), G(("Roller", True))],
         points=[]),
    dict(at=19.2, y=1380, label="boleh lock", kicker="Simple tapi kuat", name=[G(("Stand", False)), G(("Roller", True))],
         points=[]),
]
