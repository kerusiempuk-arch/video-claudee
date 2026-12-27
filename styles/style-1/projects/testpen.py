# Test pen (penguji voltan) (Drive 1Q8WUHQzPfEZoNMOlUKaQCnM4K35VlfKF). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
REMOVE = [
    (9.72, 10.30),   # "okay"
    (22.62, 23.45),  # "okay"
    (35.85, 36.50),  # "okay"
    (38.74, 42.55),  # take pertama "berminat dengan test pen untuk menguji"
]
SRC_END = 46.80   # potong terus selepas "ni" (CTA)
TAIL = 0.0
PUNCH_Y = 0.25
END = 35.56
CAPTION_Y = 890       # 790 kena mulut masa dia rapat ke kamera (11 s); 890 juga di bawah lampu pen (7 s)
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.06, W_(("Test", 0.10, True), ("pen", 0.50, True))),
    (1.86, W_(("Ini", 1.06, False), ("lain", 1.62, False))),
    (2.58, W_(("daripada", 1.86, False), ("lain", 2.10, False))),
    (3.58, W_(("Dia", 2.58, False), ("spesial", 2.78, True), ("sikit", 3.20, False))),
    (5.08, W_(("Test pen", 3.58, False), ("ni,", 4.02, False), ("tengok", 4.42, False))),
    (5.62, W_(("Aku", 5.08, False), ("sentuh", 5.22, True))),
    (6.76, W_(("bahagian", 5.62, False), ("luar", 5.98, True), ("saja", 6.32, False))),
    (7.70, W_(("dia", 6.76, False), ("dah", 6.92, False), ("menyala", 7.08, True))),
    (8.52, W_(("Ini", 7.74, False), ("pun", 7.84, False), ("sama", 8.00, False))),
    (9.88, W_(("Sentuh", 8.58, False), ("bahagian luar", 8.86, True), ("saja", 9.52, False))),
    (10.80, W_(("dah", 9.92, False), ("menyala", 10.20, True))),
    (12.02, W_(("Kalau", 10.80, False), ("test pen", 11.00, False), ("biasa", 11.44, True))),
    (12.74, W_(("kita", 12.06, False), ("kena", 12.22, False), ("sentuh", 12.38, False))),
    (13.22, W_(("dekat", 12.74, False), ("wire", 12.98, True))),
    (14.26, W_(("baru", 13.22, False), ("dia", 13.40, False), ("menyala", 13.56, False))),
    (15.14, W_(("Test pen", 14.32, False), ("ni", 14.70, False))),
    (16.18, W_(("untuk", 15.14, False), ("nak", 15.42, False), ("menguji", 15.64, False))),
    (17.44, W_(("voltage", 16.18, True), ("elektrik", 16.74, True))),
    (18.36, W_(("Lebih", 17.46, False), ("selamat", 17.68, True))),
    (19.62, W_(("Kalau", 18.40, False), ("kita", 18.56, False), ("nak", 19.42, False))),
    (20.92, W_(("kesan", 19.62, False), ("wire putus", 19.92, True), ("pun", 20.56, False))),
    (21.52, W_(("boleh", 20.96, True))),
    (22.88, W_(("Contoh,", 21.58, False), ("kalau", 22.22, False), ("kat sini", 22.36, False))),
    (24.00, W_(("dia", 22.92, False), ("menyala", 23.24, True))),
    (25.34, W_(("kita", 24.04, False), ("gerak-gerak", 24.28, False))),
    (26.88, W_(("sampai dia", 25.38, False), ("tak menyala", 26.12, True))),
    (27.92, W_(("bermakna", 26.92, False), ("wire tu", 27.44, False))),
    (28.40, W_(("putus", 27.92, True))),
    (29.44, W_(("ataupun", 28.40, False), ("something wrong", 28.80, True))),
    (30.54, W_(("Pemegang", 29.44, True), ("dia", 30.08, False), ("pun", 30.26, False))),
    (31.64, W_(("dia", 30.58, False), ("grip", 30.88, True), ("macam ni", 31.18, False))),
    (32.56, W_(("Berminat", 31.64, False), ("dengan", 32.18, False))),
    (33.18, W_(("test", 32.56, True), ("pen", 32.86, True))),
    (33.90, W_(("untuk", 33.18, False), ("menguji", 33.52, False))),
    (34.66, W_(("voltage", 33.90, False), ("ni", 34.32, False))),
    (35.56, W_(("dapatkan", 34.68, False), ("di", 35.06, False), ("beg kuning", 35.16, True))),
]
HOOK = dict(end=7.70, y=100, kicker="test pen yang", title="spesial",
            options=[("Lain daripada lain", "01"), ("Sentuh luar saja", "02")], select_at=[1.06, 5.22])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (7.70, 14.28, "kelebihan", "1 / 3", "sentuh luar, dah menyala"),
    (14.28, 18.38, "kelebihan", "2 / 3", "lebih selamat"),
    (18.38, 31.60, "kelebihan", "3 / 3", "kesan wire putus"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.86, 10.76, "sentuh luar saja ✓", 50, 250, 2.0),
    (11.30, 14.20, "test pen biasa:", 50, 250, 2.0),
    (12.38, 14.20, "kena sentuh wire ✗", 80, 320, -1.5),
    (16.18, 18.30, "uji voltage ✓", 50, 250, 2.0),
    (17.68, 18.30, "lebih selamat ✓", 80, 320, -1.5),
    (19.92, 22.80, "kesan wire putus ✓", 50, 250, 2.0),
    (23.24, 29.30, "menyala ✓", 50, 250, 2.0),
    (26.92, 29.30, "tak menyala = putus", 80, 320, -1.5),
    (30.70, 31.55, "pemegang grip ✓", 50, 250, 2.0),
]
CIRCLES = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL; teks di bawah produk
    dict(at=3.6, name="Test Pen", points=["Sentuh luar saja", "Lebih selamat", "Kesan wire putus"], text_up=-420),
    dict(at=13.7, name="Test Pen", points=["Sentuh luar saja", "Terus menyala", "Uji voltage"], text_up=-420),
]
PHOTOS = []
CTA = dict(title="spesial", title_at=31.64, title_y=195, card_at=31.90, card_y=1460,
           card_label="Test Pen", name="Test Pen", tags="uji voltage · wire putus · grip",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
