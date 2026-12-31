# Drum housing mesin rumput (Drive 1MoJ2LmUt_ejRyUvX_yQhRfDPhomkdCBJ) — muka 2 s pertama sahaja, lepas tu tangan + produk
REMOVE = [
    (2.21, 3.60),    # "yang menghadapi…" (ayat tak habis, disambung semula "yang dah rosak tu")
    (11.93, 12.62),  # "okay"
    (13.78, 14.14),  # jeda + bunyi latar
    (15.84, 16.44),  # geseran tangan pada logam
    (17.50, 18.16),  # jeda + bunyi latar
    (21.36, 22.42),  # bunyi pendek + jeda
]
SRC_END = 25.30
TAIL = 0.45
PUNCH_Y = 0.4

END = 19.41
CAPTION_Y = 760       # dagu ~y 700 di awal
CARD_Y = 1450
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju biru-hijau

CAPTIONS = [
    (0.96, [("Drum", 0.00, True), ("housing", 0.46, True)]),
    (2.24, [("untuk", 0.98, False), ("mesin", 1.48, False), ("rumput", 1.78, True)]),
    (3.34, [("yang dah", 2.28, False), ("rosak", 2.75, True), ("tu,", 3.12, False)]),
    (4.24, [("klac", 3.36, False), ("pecah", 3.65, True), ("ke", 4.12, False)]),
    (4.75, [("apa", 4.26, False), ("semua.", 4.42, False)]),
    (6.45, [("Ini", 4.79, False), ("kat luar", 5.55, False), ("ni,", 6.05, False)]),
    (7.21, [("kadang-kadang", 6.55, False)]),
    (7.93, [("pergi", 7.23, False), ("kedai", 7.59, False)]),
    (8.31, [("nak", 7.95, False), ("repair,", 8.08, True)]),
    (8.95, [("nak", 8.33, False), ("buka", 8.63, False)]),
    (9.71, [("dah", 8.97, False), ("tak boleh", 9.09, True), ("dah.", 9.55, False)]),
    (10.87, [("Ini", 9.74, False), ("jawapan", 10.10, True), ("dia.", 10.62, False)]),
    (12.57, [("Barang", 10.93, False), ("sangat", 11.57, False), ("berkualiti.", 11.80, True)]),
    (13.63, [("Tengok", 12.59, False), ("barang", 13.03, False), ("dia.", 13.43, False)]),
    (14.58, [("Belah", 13.67, False), ("dalam", 13.94, True), ("dia,", 14.32, False)]),
    (15.45, [("ini", 14.62, False), ("apa", 14.92, False), ("semua.", 15.11, False)]),
    (16.53, [("Ini dia", 15.53, False), ("tak berkarat.", 15.89, True)]),
    (17.62, [("Sangat", 16.56, False), ("padu", 16.86, True), ("barang.", 17.21, False)]),
    (18.50, [("Berminat", 17.66, False), ("dapatkan", 18.16, False)]),
    (19.41, [("di beg", 18.55, True), ("kuning", 18.80, True)]),
]
HOOK = dict(end=4.75, y=1235, title_color=(255, 255, 255), kicker="mesin rumput dah", title="rosak",
            options=[("Drum housing", "01"), ("Mesin rumput", "02")], select_at=[0.46, 1.48])
SECTIONS = [
    (10.93, 13.67, "kelebihan", "1 / 2", "sangat berkualiti"),
    (13.67, 17.62, "kelebihan", "2 / 2", "tak berkarat"),
]
STICKERS = [
    (7.23, 9.70, "pergi kedai nak repair", 50, 260, 2.0),
    (8.63, 9.70, "tak boleh buka ✗", 80, 340, -1.5),
    (10.10, 10.90, "ini jawapan dia ✓", 50, 260, 2.0),
    (11.80, 13.63, "berkualiti ✓", 50, 260, 2.0),
    (15.89, 17.60, "tak berkarat ✓", 50, 260, 2.0),
    (16.86, 17.60, "sangat padu ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=1.4, name="Drum Housing", points=["Mesin rumput", "Tak berkarat", "Sangat padu"], text_up=-480),
    dict(at=18.0, name="Drum Housing", points=["Mesin rumput", "Tak berkarat", "Berkualiti"], text_up=-480),
]
CTA = dict(title="padu", title_at=17.62, title_y=230, card_at=17.90, card_y=1460,
           card_label="Drum Housing", name="Drum Housing", tags="mesin rumput · tak berkarat · padu",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
