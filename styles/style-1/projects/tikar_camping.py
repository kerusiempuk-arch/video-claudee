# Tikar Kemping (Drive 1MrPrfSFtJ1hPFw57r6OcfyKK5ktCmPmb)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (6.56, 7.17),    # "okay" sebelum "tengok aku buka"
    (8.55, 8.86),    # bunyi pendek
    (11.46, 12.12),  # "okay" sebelum "pergi kemping"
    (17.42, 17.72),  # "okay" sebelum "jadinya"
    (23.36, 25.30),  # "okay" + jeda sebelum "desain"
    (29.56, 29.92),  # jeda selepas "sebabnya"
]
SRC_END = 34.92       # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 29.27
CAPTION_Y = 680
CARD_Y = 1500        # beg tikar dipegang sampai y ~1500
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # biru tenggelam pada kain hijau
BRIGHTEN = {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}   # dinding kuning: auto buat pudar

CAPTIONS = [
    (0.92, [("Camping", 0.00, True), ("mat", 0.74, True)]),
    (2.40, [("ataupun", 0.94, False), ("tikar", 1.38, True), ("kemping,", 1.68, True)]),
    (3.30, [("sekali", 2.62, False), ("aku", 2.88, False), ("dapat", 3.10, False)]),
    (4.12, [("dua", 3.48, True), ("terus.", 3.76, True)]),
    (5.12, [("Warna", 4.16, False), ("hijau", 4.36, True), ("satu,", 4.76, False)]),
    (6.34, [("warna", 5.34, False), ("kuning", 5.60, True), ("satu.", 5.96, False)]),
    (7.60, [("Tengok", 6.36, False), ("aku", 6.94, False), ("buka,", 7.14, True)]),
    (8.98, [("plekat", 8.00, True), ("terus", 8.46, False)]),
    (10.10, [("terbuka", 9.00, True), ("macam", 9.50, False), ("ni.", 9.86, False)]),
    (11.36, [("Pergi", 10.20, False), ("kemping,", 10.74, True)]),
    (12.66, [("kat", 11.80, False), ("tepi", 11.98, False), ("sungai,", 12.20, True)]),
    (13.56, [("kat", 12.74, False), ("tepi", 12.92, False), ("pantai", 13.12, True)]),
    (14.14, [("apa", 13.58, False), ("semua,", 13.72, False)]),
    (15.20, [("hampar", 14.20, True), ("benda", 14.72, False), ("ni.", 14.90, False)]),
    (16.26, [("Jadinya", 15.50, False), ("untuk", 15.96, False)]),
    (17.04, [("satu", 16.28, True), ("keluarga,", 16.54, True)]),
    (18.00, [("tak ada", 17.10, False), ("masalah.", 17.40, False)]),
    (19.46, [("Sangat", 18.16, False), ("besar", 18.46, True), ("sahaja.", 18.84, False)]),
    (20.94, [("Ada lagi", 19.60, False), ("buka", 20.10, True), ("ni.", 20.48, False)]),
    (22.36, [("Desain pun", 21.08, False), ("sangat", 21.64, False), ("menarik.", 21.90, True)]),
    (23.60, [("Nak", 22.45, False), ("kemas,", 22.88, True)]),
    (24.24, [("senang,", 23.68, True)]),
    (25.08, [("sebabnya", 24.28, False)]),
    (26.32, [("dia ada", 25.10, False), ("plekat", 25.42, True), ("dia.", 25.88, False)]),
    (27.18, [("Berminat", 26.38, False), ("dengan", 26.86, False)]),
    (28.40, [("tikar", 27.20, True), ("kemping", 27.60, True), ("ini,", 28.00, False)]),
    (29.27, [("dapatkan", 28.46, False), ("di beg", 28.76, True), ("kuning", 28.96, True)]),
]
HOOK = dict(end=6.34, y=70, kicker="sekali dapat dua, tikar", title="kemping",
            options=[("Warna hijau", "01"), ("Warna kuning", "02")], select_at=[4.36, 5.60])
SECTIONS = [
    (6.40, 15.40, "kelebihan", "1 / 3", "senang buka, terus hampar"),
    (15.46, 21.00, "kelebihan", "2 / 3", "besar untuk satu keluarga"),
    (21.06, 26.34, "kelebihan", "3 / 3", "cantik, senang kemas"),
]
STICKERS = [
    (9.00, 11.70, "terus terbuka ✓", 50, 260, 2),
    (12.20, 15.38, "tepi sungai ✓", 50, 260, 2),
    (13.12, 15.38, "tepi pantai ✓", 80, 340, -1.5),
    (16.54, 20.96, "satu keluarga ✓", 700, 260, 2),
    (18.46, 20.96, "sangat besar ✓", 720, 340, -1.5),
    (21.90, 26.32, "desain menarik ✓", 50, 260, 2),
    (23.68, 26.32, "senang kemas ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=4.4, text_up=-600, name="Tikar Kemping", points=["sekali dapat dua", "hijau & kuning", "senang kemas"]),
    dict(at=34.2, text_up=-380, name="Tikar Kemping", points=["sangat besar", "satu keluarga", "senang kemas"]),
]
CTA = dict(title="kemping", title_at=27.65, title_y=840, card_at=27.16, card_y=1460,
           card_label="Tikar kemping", name="Tikar Kemping", tags="besar · menarik · senang kemas",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
