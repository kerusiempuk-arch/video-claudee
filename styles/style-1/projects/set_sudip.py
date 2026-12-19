# Set sudip 5 pieces (Drive 1NDQnr5Q7xQ-p7RPsJGSHXt6MOOHskcGZ). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.08, 3.96),    # "okey"
    (12.30, 13.15),  # "okey"
    (18.32, 19.92),  # "okey" + jeda
]
SRC_END = 25.65
TAIL = 0.0
PUNCH_Y = 0.25

END = 19.57
CAPTION_Y = 900       # duduk di belakang meja, muka rendah (760 kena mulut)
CARD_Y = 1420
ZOOM = 0.04
SFX_WHOOSH = "drop"   # produk dapur

CAPTIONS = [
    (1.04, [("Set", 0.00, False), ("sudip", 0.58, True)]),
    (1.96, [("5", 1.04, True), ("pieces", 1.34, True)]),
    (3.10, [("tak", 1.96, True), ("berkarat", 2.30, True)]),
    (3.68, [("Untuk", 3.10, False), ("nak", 3.40, False)]),
    (4.82, [("sudip", 3.68, False), ("nasi", 3.92, True)]),
    (6.04, [("untuk", 4.82, False), ("menggoreng", 4.88, True)]),
    (6.70, [("untuk", 6.04, False), ("nak", 6.16, False)]),
    (8.02, [("masak", 6.70, False), ("sayur", 6.94, True)]),
    (8.80, [("masak", 8.02, False), ("sup", 8.28, True)]),
    (9.56, [("buat", 8.80, False), ("gulai", 8.90, True)]),
    (10.16, [("5", 9.56, True), ("pieces", 9.70, True)]),
    (10.78, [("dalam", 10.16, False), ("satu", 10.50, False)]),
    (11.42, [("harga", 10.78, True)]),
    (12.32, [("Pemegang", 11.42, False), ("dia", 11.90, False), ("pun", 12.12, False)]),
    (13.44, [("sangat", 12.32, False), ("cantik", 12.66, True)]),
    (14.30, [("sangat", 13.44, False), ("selesa", 13.62, True)]),
    (15.22, [("Dengan", 14.30, False), ("beli", 14.74, False), ("satu", 14.98, False)]),
    (16.52, [("set", 15.22, False), ("macam", 15.40, False), ("ni", 15.66, False)]),
    (17.20, [("lengkap", 16.52, True), ("untuk", 16.72, False), ("nak", 17.04, False)]),
    (18.12, [("buat", 17.20, False), ("kerja", 17.32, False), ("dapur", 17.58, True)]),
    (18.76, [("Berminat?", 18.12, False)]),
    (19.04, [("dapatkan", 18.76, False)]),
    (19.57, [("di", 19.04, True), ("beg", 19.12, True), ("kuning", 19.24, True)]),
]
HOOK = dict(end=3.10, y=100, kicker="set", title="sudip",
            options=[("5 pieces", "01"), ("Tak berkarat", "02")], select_at=[1.04, 1.96])
SECTIONS = [
    (3.10, 9.48, "kelebihan", "1 / 3", "pelbagai guna"),
    (9.48, 14.20, "kelebihan", "2 / 3", "satu harga, selesa"),
    (14.20, 18.10, "kelebihan", "3 / 3", "lengkap kerja dapur"),
]
STICKERS = [  # (start, end, text, x, y, angle)
    (3.68, 9.40, "sudip nasi ✓", 50, 260, 2.0),
    (4.88, 9.40, "menggoreng ✓", 80, 340, -1.5),
    (6.94, 9.40, "sayur · sup · gulai ✓", 50, 420, 1.5),
    (9.56, 14.14, "5 pieces 1 harga ✓", 50, 260, 2.0),
    (12.66, 14.14, "pemegang cantik ✓", 80, 340, -1.5),
    (13.62, 14.14, "sangat selesa ✓", 50, 420, 1.5),
    (16.52, 18.08, "lengkap ✓", 50, 260, 2.0),
]
CIRCLES = []
COVERS = [
    dict(at=25.0, name="Set Sudip", points=["5 pieces", "tak berkarat", "pemegang selesa"], text_up=-560),
    dict(at=11.0, name="Set Sudip", points=["sudip nasi", "menggoreng", "masak sup"], text_up=-380),
]
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="lengkap", title_at=18.12, title_y=230, card_at=18.28, card_y=1460,
           card_label="Set Sudip", name="Set Sudip 5 pieces", tags="tak berkarat · pelbagai guna · selesa",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
