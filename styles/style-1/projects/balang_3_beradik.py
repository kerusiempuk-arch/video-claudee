# Balang 3 beradik (Drive 1HGmQ-jwtuqYUEEEZJ1T6yppQPz0qYQPw) — tangan + produk di lantai, tiada muka
REMOVE = [
    (6.44, 6.965),    # "ha," sebelum "tengok"
    (13.42, 13.765),  # "ha," sebelum "warna"
]
SRC_END = 25.0
TAIL = 0.45
PUNCH_Y = 0.5         # tiada muka → punch-in ke produk

END = 20.51
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # biru tak nampak atas tangan / balang jernih
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.05}   # bilik malap, tangan gelap (YAVG 112)

CAPTIONS = [
    (1.14, [("Balang", 0.00, False), ("3 beradik,", 0.44, True)]),
    (2.50, [("2.3", 1.14, True), ("litre,", 1.90, True)]),
    (3.98, [("3.8", 2.54, True), ("litre,", 3.26, True)]),
    (5.18, [("6.5", 4.04, True), ("litre.", 4.62, True)]),
    (6.02, [("Tengok,", 5.24, False), ("nak", 5.56, False), ("letak", 5.82, False)]),
    (6.92, [("gula", 6.04, True), ("ke,", 6.58, False)]),
    (7.86, [("kacang-kacang", 6.98, True), ("ke,", 7.64, False)]),
    (8.48, [("kerepik", 7.90, True), ("ke,", 8.30, False)]),
    (9.34, [("keropok", 8.52, True), ("ke,", 8.98, False)]),
    (10.04, [("semua", 9.40, False), ("boleh.", 9.50, True)]),
    (11.04, [("Sangat", 10.12, False), ("sesuai.", 10.40, True)]),
    (12.48, [("Warna", 11.10, False), ("cerah", 11.56, True), ("macam ni.", 12.02, False)]),
    (13.68, [("Pemegang", 12.54, False), ("pun", 12.96, False), ("cantik.", 13.06, True)]),
    (14.42, [("Desain", 13.76, False), ("pun", 14.08, False)]),
    (15.40, [("sangat", 14.42, False), ("menarik.", 14.72, True)]),
    (17.20, [("Harga", 15.48, False), ("memang", 15.78, False), ("berbaloi.", 16.28, True)]),
    (18.08, [("Berminat", 17.26, False), ("dengan", 17.62, False)]),
    (19.46, [("balang", 18.10, False), ("3 beradik", 18.52, True), ("ni,", 19.26, False)]),
    (20.51, [("klik", 19.48, False), ("beg", 19.64, True), ("kuning.", 19.78, True)]),
]
HOOK = dict(end=5.22, y=100, kicker="balang tiga", title="beradik",
            options=[("2.3 litre", "01"), ("3.8 litre", "02"), ("6.5 litre", "03")],
            select_at=[1.14, 2.54, 4.04])
SECTIONS = [
    (5.22, 11.06, "kelebihan", "1 / 3", "macam-macam boleh letak"),
    (11.06, 13.72, "kelebihan", "2 / 3", "cerah & pemegang cantik"),
    (13.72, 16.28, "kelebihan", "3 / 3", "desain & harga"),
]
STICKERS = [
    (6.04, 10.95, "gula ✓", 50, 260, 2.0),
    (6.98, 10.95, "kacang-kacang ✓", 80, 340, -1.5),
    (7.90, 10.95, "kerepik ✓", 50, 420, 1.5),
    (8.52, 10.95, "keropok ✓", 80, 500, -1.5),
    (11.56, 13.68, "warna cerah ✓", 50, 260, 2.0),
    (13.06, 13.68, "pemegang cantik ✓", 80, 340, -1.5),
    (14.72, 16.20, "desain menarik ✓", 50, 260, 2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=24.4, text_up=130, name="Balang 3 Beradik", points=["2.3 litre", "3.8 litre", "6.5 litre"]),
    dict(at=15.4, name="Balang 3 Beradik", points=["Warna cerah", "Pemegang cantik", "Harga berbaloi"]),
]
CTA = dict(title="berbaloi", title_at=16.28, title_y=230, card_at=17.26, card_y=1460,
           card_label="Balang 3 Beradik", name="Balang 3 Beradik", tags="2.3L · 3.8L · 6.5L",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
