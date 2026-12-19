# Tisu Gantung (Drive 1bwL6VnmRDM8iIrhN2mNxUkXMnvW6RBd1)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.54, 2.30),    # "okay"
    (7.22, 8.20),    # "okay"
    (10.30, 11.05),  # "okay"
    (15.70, 16.60),  # "okay. Ha"
    (26.00, 26.30),  # nafas lepas "boleh"
]
SRC_END = 31.48
TAIL = 0.0
PUNCH_Y = 0.25
END = 25.01
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.60, W_(("Tisu", 0.00, False), ("gantung", 0.78, True))),
    (2.62, W_(("Satu", 1.66, False), ("kotak", 1.90, False), ("ni", 2.28, False))),
    (3.60, W_(("6 pek", 2.62, True))),
    (4.40, W_(("Satu", 3.72, False), ("pek", 4.02, False))),
    (6.04, W_(("1,500", 4.40, True), ("pieces", 5.06, False))),
    (6.78, W_(("Tisu", 6.14, False), ("tebal", 6.34, True))),
    (7.54, W_(("harga", 6.78, False), ("murah", 7.16, True))),
    (8.32, W_(("Biasa", 7.54, False))),
    (9.30, W_(("kalau", 8.32, False), ("satu pek", 8.36, False), ("ni", 8.92, False))),
    (10.40, W_(("1,000", 9.30, True), ("pieces", 9.68, False), ("saja", 9.98, False))),
    (12.10, W_(("Ini", 10.50, False), ("1,500", 10.68, True), ("pieces", 11.50, False))),
    (13.40, W_(("Tengok", 12.16, False), ("sangat", 12.40, False), ("banyak", 12.66, True))),
    (14.50, W_(("Letak", 13.52, False), ("kat", 13.78, False), ("rumah", 13.96, True))),
    (15.10, W_(("nak", 14.54, False), ("ambil", 14.58, False))),
    (16.30, W_(("tarik", 15.12, True), ("saja", 15.36, False), ("satu", 15.60, False))),
    (17.40, W_(("Nak lap", 16.42, False), ("muka", 16.90, True))),
    (18.40, W_(("nak lap", 17.44, False), ("tangan", 17.80, True))),
    (19.80, W_(("ataupun", 18.42, False), ("nak lap", 18.86, False), ("meja", 19.18, True))),
    (20.60, W_(("Semua", 19.90, False), ("boleh", 20.18, True))),
    (21.60, W_(("Harga", 20.64, False), ("memang", 21.12, False))),
    (22.40, W_(("sangat", 21.36, False), ("berbaloi", 21.60, True))),
    (23.24, W_(("Berminat", 22.46, False), ("dengan", 22.82, False))),
    (24.24, W_(("tisu", 23.24, False), ("gantung", 23.52, True), ("ni", 23.96, False))),
    (25.01, W_(("dapatkan", 24.28, False), ("di beg", 24.58, True), ("kuning", 24.84, True))),
]
HOOK = dict(end=6.78, y=100, kicker="tisu", title="gantung",
            options=[("6 pek sekotak", "01"), ("1,500 pieces", "02"), ("Tisu tebal", "03")],
            select_at=[2.62, 4.40, 6.34])
SECTIONS = [
    (6.78, 13.40, "kelebihan", "1 / 3", "murah & lebih banyak"),
    (13.40, 16.30, "kelebihan", "2 / 3", "tarik satu-satu"),
    (16.30, 22.40, "kelebihan", "3 / 3", "muka · tangan · meja"),
]
STICKERS = [
    # muka di kiri/atas -> sticker ke kanan
    (7.16, 12.30, "harga murah ✓", 680, 260, 2.0),
    (9.30, 12.30, "biasa 1,000 pcs ✗", 700, 340, -1.5),
    (10.68, 12.30, "ini 1,500 pcs ✓", 720, 420, 1.5),
    (15.12, 16.25, "tarik satu ✓", 720, 300, -1.5),
    (16.90, 20.55, "lap muka ✓", 700, 260, 2.0),
    (17.80, 20.55, "lap tangan ✓", 720, 340, -1.5),
    (19.18, 20.55, "lap meja ✓", 740, 420, 1.5),
]
CIRCLES = []
PHOTOS = [  # gambar listing owner (asal penuh dalam tisu_gantung_assets/asal/)
    (1.66, 3.70, "tisu_gantung_assets/enam_pek.jpg", 600, 770, 400, 2.5),       # "satu kotak ni 6 pek"
    (3.72, 6.10, "tisu_gantung_assets/kuning_1500.jpg", 620, 770, 360, -2.5),   # "satu pek 1,500 pieces"
    (13.52, 16.25, "tisu_gantung_assets/gantung_tarik.jpg", 580, 770, 440, 2.5), # "letak kat rumah … tarik saja satu"
]
BIG_WORDS = []  # "banyak." tutup muka (muka tinggi) -> buang
COVERS = [  # produk di paras dada, muka di atas -> teks di bawah produk
    dict(at=28.0, name="Tisu Gantung", points=["6 pek", "1,500 pieces", "tisu tebal"], text_up=-380),
    dict(at=14.0, name="Tisu Gantung", points=["harga murah", "tarik satu", "muka · tangan · meja"], text_up=-540),
]
CTA = dict(title="berbaloi", title_at=22.46, title_y=780, card_at=22.82, card_y=1460,
           card_label="Tisu Gantung", name="Tisu Gantung", tags="6 pek · 1,500 pcs · tebal",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
