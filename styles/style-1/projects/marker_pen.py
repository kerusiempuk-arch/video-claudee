# Acrylic Marker Pen 60 pieces (Drive 1N1mJHSTCiSzqVjiy7ZMTg4oeweDtwjU6)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.90, 2.68),    # "Okay, aa"
    (7.34, 16.08),   # "Okay, ia spesienya. Okay, aku cuba tes dulu" (cubaan pertama) + "Okay"
    (18.52, 18.94),  # "Haa"
    (22.30, 24.28),  # "Okay. Ha, tengok"
    (24.92, 28.00),  # "bersinar" (cubaan pertama) + bunyi pendek – kekal "Warna dia | bersinar dan nampak lebih kemas"
    (35.04, 35.70),  # "Ok"
    (36.04, 39.42),  # "bahagian belakang, nah" (cubaan pertama)
    (44.62, 48.62),  # "ha, kalau acrylic paint berbanding ni" – kekal "Berbanding | akrilik yang lain"
]
SRC_END = 66.5
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 37.60
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

C_ = lambda end, *ws: (end, [(w, t, h) for w, t, h in ws])
CAPTIONS = [
    C_(1.50, ("Acrylic", 0.00, True), ("marker", 0.66, True), ("pen", 1.24, True)),
    C_(2.42, ("Dalam", 1.52, False), ("ni", 1.82, False), ("tengok", 2.00, False)),
    C_(3.32, ("60", 2.44, True), ("pieces", 2.74, True)),
    C_(4.56, ("Pelbagai", 3.34, False), ("warna", 3.84, True)),
    C_(5.98, ("Sangat", 4.58, False), ("banyak", 4.76, False), ("pilihan", 5.12, True)),
    C_(7.06, ("Aku", 6.02, False), ("cuba", 6.16, False), ("test", 6.52, True)),
    C_(8.32, ("Aku", 7.08, False), ("nak", 7.20, False), ("warna", 7.36, False)),
    C_(9.02, ("kertas", 8.34, False), ("mewarna", 8.50, True)),
    C_(9.98, ("anak", 9.04, False), ("aku", 9.20, False), ("ni", 9.48, False)),
    C_(11.20, ("Warnanya", 10.00, False), ("bersinar", 10.60, True)),
    C_(12.94, ("dan", 11.22, False), ("nampak", 11.78, False), ("lebih", 12.14, False)),
    C_(13.96, ("kemas", 12.38, True), ("berbanding", 12.96, False)),
    C_(15.04, ("pensel", 13.98, False), ("warna", 14.48, False)),
    C_(16.86, ("akrilik", 15.06, False), ("yang", 15.96, False), ("lain", 16.28, False)),
    C_(19.14, ("Tengok", 16.88, False), ("bahagian", 17.60, False), ("belakang", 17.88, True)),
    C_(19.80, ("dia", 19.16, False), ("tak", 19.32, True), ("tembus", 19.52, True)),
    C_(21.74, ("warna", 19.82, False), ("dia", 20.36, False), ("ke", 20.64, False), ("belakang", 20.86, False)),
    C_(23.60, ("Berbanding", 21.76, False), ("akrilik", 22.36, False), ("lain", 23.16, False)),
    C_(24.04, ("dia", 23.62, False), ("tembus", 23.80, True)),
    C_(25.30, ("sampai", 24.06, False), ("ke", 24.38, False), ("belakang", 24.60, False)),
    C_(26.52, ("Jadinya", 25.32, False), ("ini", 26.00, False)),
    C_(27.58, ("lebih", 26.54, False), ("kemas", 27.04, True)),
    C_(28.30, ("lebih", 27.60, False), ("menarik", 27.74, True)),
    C_(29.28, ("dengan", 28.32, False), ("pelbagai", 28.80, False)),
    C_(30.28, ("warna", 29.30, True), ("macam", 29.74, False), ("ni", 29.98, False)),
    C_(31.26, ("dah", 30.30, False), ("siap", 30.54, False), ("bagi", 30.78, False)),
    C_(31.90, ("dia", 31.16, False), ("punya", 31.28, False), ("case", 31.60, True)),
    C_(33.34, ("Jadinya", 31.92, False), ("lebih", 32.56, False), ("kemas", 32.86, True)),
    C_(34.32, ("Berminat", 33.36, False), ("dengan", 33.88, False)),
    C_(35.78, ("akrilik", 34.34, True), ("marker", 35.02, True), ("pen", 35.26, True)),
    C_(36.76, ("dapatkan", 35.80, False), ("di", 36.16, False), ("beg", 36.26, True), ("kuning", 36.50, True)),
]
HOOK = dict(end=5.98, y=100, kicker="acrylic marker pen, banyak", title="pilihan",
            options=[("60 pieces", "01"), ("Pelbagai warna", "02")], select_at=[2.44, 3.34])
SECTIONS = [
    (9.98, 16.86, "kelebihan", "1 / 3", "warna bersinar"),
    (16.86, 25.30, "kelebihan", "2 / 3", "tak tembus"),
    (25.30, 33.20, "kelebihan", "3 / 3", "siap case"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (10.60, 16.76, "warna bersinar", 50, 250, 2.0),
    (12.38, 16.76, "lebih kemas", 80, 320, -1.5),
    (13.98, 16.76, "vs akrilik lain", 110, 390, 1.5),
    (19.32, 25.20, "tak tembus ke belakang ✓", 50, 250, 2.0),
    (23.62, 25.20, "akrilik lain tembus ✗", 80, 320, -1.5),
    (27.04, 33.10, "lebih kemas", 50, 250, 2.0),
    (27.74, 33.10, "lebih menarik", 80, 320, -1.5),
    (31.60, 33.10, "siap case", 110, 390, 1.5),
]
CIRCLES = []
BIG_WORDS = [  # perkataan besar sekejap – tiada sticker masa ni
]
COVERS = [  # at = masa video ASAL
    dict(at=62.0, name="Acrylic Marker Pen", points=["60 warna", "tak tembus", "siap case"]),
    dict(at=6.0, name="Acrylic Marker Pen", points=["60 warna", "tak tembus", "siap case"]),
]
YELLOW = (255, 200, 40, 255)
CTA = dict(title="kemas", title_at=33.36, title_y=230, card_at=33.60, card_y=1180,
           card_label="Acrylic Marker Pen", name="Acrylic Marker Pen",
           tags="60 warna · tak tembus · siap case",
           button="Tekan beg kuning ↓", button_color=YELLOW, button_text_color=(22, 22, 26, 255))
