# Pelekat tikus (Drive 1w2h-CYmPLRhIhCXeP0q-KktrQvOuGigF)
REMOVE = [
    (0.00, 0.95),    # "Okay,"
    (7.91, 8.21),    # bunyi pendek "aa" antara ayat
    (11.45, 11.67),  # "Okay,"
]
SRC_END = 17.40
TAIL = 1.2
PUNCH_Y = 0.25

END = 15.21
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

C_ = lambda end, *ws: (end, [(w, t, h) for w, t, h in ws])
CAPTIONS = [
    C_(0.48, ("Ini", 0.00, False), ("pelekat", 0.20, False)),
    C_(1.20, ("tikus", 0.48, True)),
    C_(2.46, ("Mana", 1.20, False), ("yang", 1.74, False)),
    C_(3.42, ("tak", 2.46, False), ("selesa", 2.70, True), ("sangat", 3.08, False)),
    C_(4.34, ("tikus", 3.66, True), ("banyak", 3.84, False), ("kat", 4.16, False)),
    C_(5.50, ("kawasan", 4.34, False), ("dia", 4.80, False), ("tu", 5.08, False)),
    C_(6.40, ("beli", 5.50, True), ("ini", 5.98, False)),
    C_(7.36, ("Dengan", 6.70, False), ("satu", 7.14, False)),
    C_(7.92, ("harga", 7.36, True)),
    C_(8.70, ("10", 7.92, True), ("pieces", 8.10, True)),
    C_(9.40, ("dia", 8.70, False), ("bagi", 8.88, False)),
    C_(10.40, ("Sangat", 9.50, False), ("murah", 9.72, True)),
    C_(11.12, ("Barang", 10.48, False), ("sangat", 10.80, False)),
    C_(12.05, ("berkualiti", 11.12, True)),
    C_(13.10, ("Berminat", 12.14, False), ("dengan", 12.48, False)),
    C_(14.20, ("pelekat", 13.10, False), ("tikus", 13.48, True), ("ni", 13.90, False)),
    C_(14.70, ("dapatkan", 14.30, False), ("di", 14.60, False)),
    C_(15.21, ("beg", 14.70, True), ("kuning", 14.86, True)),
]
HOOK = dict(end=6.40, y=100, kicker="rumah banyak", title="tikus",
            options=[("Tak selesa", "01"), ("Tikus banyak", "02"), ("Beli ini", "03")],
            select_at=[2.46, 3.66, 5.50])
SECTIONS = [
    (6.70, 9.45, "kelebihan", "1 / 3", "10 pieces satu harga"),
    (9.45, 10.45, "kelebihan", "2 / 3", "sangat murah"),
    (10.45, 12.10, "kelebihan", "3 / 3", "barang berkualiti"),
]
STICKERS = [
    (7.36, 9.35, "satu harga", 80, 260, 2.0),
    (8.10, 9.35, "10 pieces ✓", 130, 340, -1.5),
    (11.12, 12.05, "berkualiti ✓", 80, 260, 2.0),
]
CIRCLES = []
BIG_WORDS = [(9.72, 10.42, "murah", True)]
CTA = dict(title="murah", title_at=12.12, title_y=230, card_at=12.28, card_y=1180,
           card_label="Pelekat Tikus", name="Pelekat Tikus", tags="10 pieces · murah · berkualiti",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
COVERS = [  # at = masa video ASAL
    dict(at=15.8, name="Pelekat Tikus", points=["10 pieces", "satu harga", "berkualiti"]),
    dict(at=5.5, name="Pelekat Tikus", points=["10 pieces", "sangat murah", "berkualiti"]),
]
