# Perfume Pocket v3 (Drive 1wbTaK7VCDC3ppG8syUCxXoomATuTdeKr) — duduk di tepi sawah, dua tangan pegang paket; bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.76, 4.00),    # "haa" melekat pada "ini"
    (7.20, 7.92),    # "okay" + "haa" sebelum "setiap"
    (10.46, 10.92),  # "okay" sebelum "sangat segar"
    (20.00, 20.36),  # "haa" sebelum "sangat menenangkan"
]
SRC_END = 27.98
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 23.08
CAPTION_Y = 1280      # muka rendah (dagu ~1010) + paket di dua tangan y 560–1220 → kapsyen di bawah paket
CARD_Y = 1450
ZOOM = 0.04
BRIGHTEN = {"exposure": 0.1, "shadows": 0.3, "blacks": 0.05}  # langit terang, muka agak gelap (YAVG 120)
CAPTION_ACCENT = (255, 212, 59, 255)

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.12, [("Pegang", 0.00, False), ("macam", 0.50, False), ("ni", 0.82, False)]),
    (2.06, [("pun dah", 1.14, False), ("bau", 1.36, False), ("harum", 1.54, True)]),
    (3.18, [("Belum", 2.16, True), ("buka", 2.42, True), ("lagi", 2.76, False)]),
    (4.70, [("Ini", 3.22, False), ("perfume", 3.74, True), ("pocket", 4.16, True)]),
    (6.40, [("Ada", 4.90, False), ("6 perisa", 5.12, True), ("semua", 5.86, False)]),
    (7.30, [("Setiap", 6.50, False), ("perisa", 6.84, False)]),
    (8.44, [("bau", 7.32, True), ("berlainan", 7.66, True)]),
    (9.28, [("Sangat", 8.54, False), ("segar", 8.88, True)]),
    (10.58, [("Tak", 9.36, True), ("menyakitkan", 9.50, True), ("kepala", 10.08, False)]),
    (12.24, [("Letak", 10.66, False), ("dalam", 10.92, False), ("bilik tidur", 11.16, True)]),
    (13.40, [("Letak", 12.28, False), ("dalam", 12.54, False), ("kereta", 12.78, True)]),
    (14.76, [("Bawa", 13.46, False), ("ke", 13.74, False), ("tempat kerja", 13.92, True)]),
    (16.22, [("Letak", 14.82, False), ("di", 15.16, False), ("meja ofis", 15.30, True)]),
    (17.48, [("Sangat", 16.28, False), ("menenangkan", 16.62, True)]),
    (18.86, [("Harga", 17.56, False), ("sangat", 18.10, False), ("murah", 18.44, True)]),
    (19.86, [("Senang", 18.92, True), ("dibawa", 19.18, True)]),
    (20.74, [("Berminat", 19.98, False), ("dengan", 20.40, False)]),
    (21.76, [("perfume", 20.76, True), ("pocket", 21.12, True), ("ni", 21.48, False)]),
    (23.08, [("dapatkan", 21.82, False), ("di beg", 22.18, True), ("kuning", 22.42, True)]),
]
HOOK = dict(end=3.18, y=60, kicker="perfume pocket, bau", title="harum",
            options=[("Pegang dah harum", "01"), ("Belum buka lagi", "02")], select_at=[0.50, 2.16])
SECTIONS = [
    (4.86, 8.46, "kelebihan", "1 / 3", "6 perisa berlainan"),
    (8.50, 10.62, "kelebihan", "2 / 3", "bau yang segar"),
    (10.66, 19.86, "kelebihan", "3 / 3", "letak di mana-mana"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut) – muka kiri/tengah → sticker kanan
    (5.12, 8.40, "6 perisa ✓", 720, 260, 2.0),
    (7.32, 8.40, "bau berlainan ✓", 750, 340, -1.5),
    (8.88, 10.56, "sangat segar ✓", 50, 260, 2.0),
    (9.36, 10.60, "tak sakit kepala ✓", 40, 340, -1.5),
    (11.16, 16.20, "bilik tidur ✓", 730, 260, 2.0),
    (12.78, 16.20, "dalam kereta ✓", 700, 340, -1.5),
    (13.92, 16.20, "tempat kerja ✓", 720, 420, 1.5),
    (15.30, 16.20, "meja ofis ✓", 750, 500, -1.5),
    (16.62, 17.50, "menenangkan ✓", 690, 260, 2.0),
    (18.10, 19.84, "harga murah ✓", 700, 260, 2.0),
    (18.92, 19.84, "senang dibawa ✓", 670, 340, -1.5),
]
CIRCLES = []
PHOTOS = [  # guna semula gambar owner dari pewangi_poket (v1) – produk & bungkusan sama; atas seluar, bawah kapsyen
    (5.12, 6.44, "pewangi_poket_assets/6_perisa.jpg", 540, 1430, 440, 2.5),       # "6 perisa"
    (6.84, 7.30, "pewangi_poket_assets/rose_blossom.jpg", 620, 1410, 370, -3.0),  # "setiap
    (7.32, 7.84, "pewangi_poket_assets/lavender_bloom.jpg", 620, 1410, 370, 3.0), #  perisa bau
    (7.86, 8.44, "pewangi_poket_assets/lemon_tangy.jpg", 620, 1410, 370, -3.0),   #  berlainan"
    (8.88, 10.56, "pewangi_poket_assets/sea_breeze.jpg", 620, 1410, 370, 3.0),    # "sangat segar"
    (16.62, 17.50, "pewangi_poket_assets/jasmine_floral.jpg", 620, 1410, 370, -3.0), # "menenangkan"
]
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=4.5, name="Perfume Pocket", points=["6 perisa", "sangat segar", "harga murah"], text_up=-240),
    dict(at=26.0, name="Perfume Pocket", points=["bilik tidur", "dalam kereta", "meja ofis"], text_up=-560),
]
CTA = dict(title="murah", title_at=19.98, title_y=235, card_at=20.40, card_y=1460,
           card_label="Perfume Pocket", name="Perfume Pocket", tags="6 perisa · segar · murah",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
