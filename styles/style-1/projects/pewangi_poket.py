# Pewangi poket (Drive 1okjo_BM62fhH9sewjRYGKJV9T-BiuMlO). Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.36),    # "nah, tengok"
    (3.42, 7.36),    # "ada pelbagai perisa" pertama (ulang di 14.0) + "okay" + "haa, ini adalah" pertama
    (8.68, 9.12),    # "okay"
    (13.38, 13.98),  # "okay"
    (15.24, 16.16),  # "haa, dah"
    (17.76, 19.80),  # "dah, okay" + jeda + "haa"
    (29.52, 29.93),  # "dengan" meleret
    (22.12, 22.94),  # "okay"
]
SRC_END = 31.95        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 20.74
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

CAPTIONS = [
    (1.30, [("Baru", 0.00, False), ("unboxing", 0.46, True), ("pun", 0.84, False)]),
    (2.08, [("dah", 1.32, False), ("bau", 1.50, False), ("wangi", 1.68, True)]),
    (2.98, [("Ini", 2.10, False), ("adalah", 2.38, False)]),
    (3.56, [("perfume", 3.00, True)]),
    (4.64, [("Letak", 3.58, False), ("dalam", 3.82, False), ("bilik", 4.06, True)]),
    (5.68, [("ruang", 4.76, True), ("tamu", 4.98, True)]),
    (6.90, [("dalam", 5.82, False), ("bilik", 6.10, True), ("air", 6.40, True)]),
    (7.78, [("sangat", 6.94, False), ("sesuai", 7.14, True)]),
    (9.00, [("Ada", 7.80, False), ("pelbagai", 7.96, True), ("perisa", 8.36, True)]),
    (9.94, [("Tercampur", 9.02, False), ("macam-macam", 9.50, False)]),
    (10.56, [("perisa", 9.96, True)]),
    (11.56, [("Letak", 10.58, False), ("dalam", 10.74, False), ("poket", 11.02, True)]),
    (12.55, [("dalam", 11.66, False), ("kereta", 11.92, True)]),
    (12.88, [("boleh", 12.57, False)]),
    (14.12, [("Dia", 12.90, False), ("ketahanan", 13.38, False)]),
    (14.62, [("bau", 14.14, True), ("dia", 14.44, False)]),
    (15.86, [("30", 14.64, True), ("hari", 15.14, True)]),
    (16.68, [("Sangat", 15.88, False), ("lama", 16.14, True)]),
    (17.16, [("Harga", 16.70, False), ("pun", 17.06, False)]),
    (17.92, [("sangat", 17.18, False), ("murah", 17.46, True)]),
    (18.86, [("Berminat", 17.94, False), ("dengan", 18.38, False)]),
    (19.98, [("pewangi", 18.88, True), ("poket", 19.32, True), ("ni", 19.66, False)]),
    (20.38, [("dapatkan", 20.00, False), ("di", 20.28, False)]),
    (20.74, [("beg", 20.40, True), ("kuning", 20.58, True)]),
]
HOOK = dict(end=7.66, y=100, kicker="pewangi poket", title="serbaguna",
            options=[("Bilik", "01"), ("Ruang tamu", "02"), ("Bilik air", "03")], select_at=[4.06, 4.76, 6.10])
SECTIONS = [
    (7.66, 10.44, "kelebihan", "1 / 3", "pelbagai perisa"),
    (10.44, 12.88, "kelebihan", "2 / 3", "bawa ke mana-mana"),
    (12.88, 16.62, "kelebihan", "3 / 3", "wangi tahan lama"),
]
STICKERS = [  # (start, end, text, x, y, angle)
    (7.96, 10.40, "pelbagai perisa ✓", 680, 260, 2.0),
    (11.02, 12.84, "dalam poket ✓", 720, 260, 2.0),
    (11.92, 12.84, "dalam kereta ✓", 760, 340, -1.5),
    (14.64, 16.58, "tahan 30 hari ✓", 720, 260, 2.0),
]
CIRCLES = []
COVERS = [
    dict(at=30.3, name="Pewangi Poket", points=["pelbagai perisa", "tahan 30 hari", "harga murah"], text_up=-380),
    dict(at=25.0, name="Pewangi Poket", points=["dalam poket", "dalam kereta", "bilik air"], text_up=-540),
]
PHOTOS = [  # gambar listing owner (pewangi_poket_assets/, asal penuh dalam pewangi_poket_assets/asal/)
    (6.10, 7.64, "pewangi_poket_assets/sea_breeze.jpg", 580, 770, 400, 3.0),       # "dalam bilik air"
    (7.80, 9.00, "pewangi_poket_assets/6_perisa.jpg", 520, 770, 500, -2.5),        # "ada pelbagai perisa"
    (9.02, 9.50, "pewangi_poket_assets/rose_blossom.jpg", 580, 770, 400, 3.0),     # "tercampur
    (9.50, 9.96, "pewangi_poket_assets/lavender_bloom.jpg", 580, 770, 400, -3.0),  #  macam-macam
    (9.96, 10.42, "pewangi_poket_assets/berry_rush.jpg", 580, 770, 400, 3.0),      #  perisa"
    (11.02, 12.84, "pewangi_poket_assets/jasmine_floral.jpg", 580, 770, 400, -3.0),# "letak dalam poket / kereta"
    (14.64, 16.58, "pewangi_poket_assets/lemon_tangy.jpg", 580, 770, 400, 3.0),    # "tahan 30 hari"
]
BIG_WORDS = []  # "murah." tutup mata (muka tinggi) – digugurkan
CTA = dict(title="murah", title_at=17.92, title_y=200, card_at=18.10, card_y=1460,
           card_label="Pewangi Poket", name="Pewangi Poket", tags="pelbagai perisa · tahan 30 hari · murah",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
