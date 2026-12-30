# Stand Roller boleh laras – peti ais & mesin basuh (Drive 16kO9ZdqGYYTwDlskgxDBE5r-1qbL9npd)
# Produk sama pernah diedit: styles/style-2/projects/stand_roller.py (video lain)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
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
END = 29.90
HEAD_Y = 720          # duduk di lantai, kepala dekat atas → tajuk di dada (baju maroon)
CAPTION_Y = 1080      # atas seluar gelap, di atas produk (produk di lantai ~1230–1800)
PHOTO = dict(at=32.7, crop=(0, 950, 1080, 830))
G = lambda *p: list(p)
CAPTIONS = [
    (1.10, [("Stand", 0.00, False), ("roller,", 0.40, True)]),
    (2.30, [("aku", 1.16, False), ("nak", 1.40, False), ("letak", 1.54, False)]),
    (3.50, [("bawah", 2.34, False), ("peti", 2.84, True), ("ais", 3.20, True)]),
    (4.48, [("rumah", 3.50, False), ("aku.", 3.92, False)]),
    (5.30, [("Kalau", 4.52, False), ("tak", 4.72, False), ("nak,", 5.00, False)]),
    (6.02, [("kita", 5.34, False), ("nak", 5.56, False), ("guna", 5.72, False)]),
    (6.86, [("untuk", 6.02, False), ("letak", 6.30, False)]),
    (8.20, [("mesin", 6.88, True), ("basuh", 7.20, True), ("pun boleh,", 7.56, False)]),
    (9.05, [("boleh", 8.27, False), ("bergerak", 8.41, True)]),
    (10.14, [("depan", 9.05, True), ("belakang.", 9.49, True)]),
    (10.80, [("Lepas", 10.19, False), ("tu,", 10.35, False), ("saiz", 10.47, True)]),
    (11.41, [("kita", 10.81, False), ("boleh", 11.11, False)]),
    (12.20, [("nak", 11.41, False), ("adjust,", 11.71, True)]),
    (13.45, [("nak", 12.55, False), ("panjang,", 12.75, True)]),
    (14.36, [("nak", 13.49, False), ("pendek,", 13.67, True)]),
    (15.27, [("ikut", 14.41, False), ("kesesuaian", 14.71, False)]),
    (16.30, [("saiz", 15.57, True), ("barang", 15.87, True)]),
    (17.12, [("yang kita", 16.31, False), ("nak", 16.51, False), ("letak.", 16.67, False)]),
    (18.03, [("Bila", 17.17, False), ("dah", 17.37, False), ("sesuai,", 17.55, True)]),
    (18.75, [("dah", 18.07, False), ("ngam,", 18.21, True)]),
    (19.20, [("roller", 18.76, False), ("ni", 19.01, False)]),
    (19.96, [("kita", 19.23, False), ("boleh", 19.51, False), ("lock", 19.73, True)]),
    (20.62, [("macam", 19.97, False), ("tu.", 20.29, False)]),
    (21.10, [("Jadinya", 20.69, False), ("dia", 20.91, False)]),
    (21.88, [("tak", 21.11, True), ("bergerak.", 21.27, True)]),
    (22.48, [("Barang", 21.66, False), ("simple", 22.00, True)]),
    (23.15, [("saja,", 22.48, False), ("tapi", 22.78, False)]),
    (23.91, [("sangat", 23.16, False), ("kuat,", 23.48, True)]),
    (24.98, [("sangat", 23.94, False), ("berguna.", 24.26, True)]),
]
HOOK = dict(end=4.45, x=560, y=60, kicker="Aku nak letak", title="Roller.", title_at=0.25,
            sub=[(G(("Bawah ", False), ("peti ais", True)), 2.34)])
LABELS = [  # close-up sahaja (shot muka: kepala di kiri atas)
    (18.80, 21.85, "boleh lock"),
]
HEADLINES = [
    (6.88, 8.20, G(("Mesin ", False), ("basuh", True), (" ✓", True))),
    (8.41, 10.12, G(("Boleh ", False), ("gerak.", True))),
    (23.16, 23.91, G(("Sangat ", False), ("kuat.", True))),
    (23.95, 24.98, G(("Sangat ", False), ("berguna.", True))),
]
PANELS = [
    dict(start=11.55, end=17.10, label="saiz", title=("Boleh", "adjust."),
         items=[(12.75, "01", G(("Nak ", False), ("panjang", True))),
                (13.67, "02", G(("Nak ", False), ("pendek", True))),
                (15.57, "03", G(("Ikut ", False), ("saiz barang", True)))]),
]
CTA = dict(at=25.13, y=1230, photo_y=330, kicker="ADJUSTABLE", name=[G(("Stand", False)), G(("Roller", True))],
           desc=G(("Peti ais & mesin basuh. ", False), ("Boleh lock", True), (".", False)),
           button="Tekan beg kuning", button_at=26.63)
COVERS = [  # at = masa video ASAL
    dict(at=32.7, y=640, label="boleh adjust", kicker="Peti ais & mesin basuh", name=[G(("Stand", False)), G(("Roller", True))],
         points=[]),
    dict(at=19.2, y=1380, label="boleh lock", kicker="Simple tapi kuat", name=[G(("Stand", False)), G(("Roller", True))],
         points=[]),
]
