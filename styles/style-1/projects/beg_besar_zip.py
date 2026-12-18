# Beg toto transparent (beg besar lutsinar berzip) (Drive 1OXVAoOr18CHzhYR-CxmgZuWau_G7oZg0)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.10, 6.70),    # "okey"
    (17.80, 21.36),  # "Kita tengok dia punya..." tak habis (ambil "Dia punya zip pula")
    (12.58, 14.65),  # bunyi "aa" selepas "besar"
    (35.40, 43.90),  # "ok" + "Jadinya, dengan ada beg besar seperti ini" (cubaan pertama)
    (32.72, 33.00),  # "okay"
    (48.06, 48.34),  # "haa"
]
SRC_END = 53.28
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 34.02
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.04, W_(("Beg", 0.00, False), ("ni", 0.70, False))),
    (1.96, W_(("yang", 1.04, False), ("saiz", 1.26, False), ("besar", 1.44, True))),
    (3.46, W_(("Kalau", 2.04, False), ("kat", 2.38, False), ("rumah", 2.62, True))),
    (4.04, W_(("barang", 3.48, True), ("dah", 3.88, False))),
    (5.00, W_(("terlalu", 4.04, False), ("banyak", 4.40, True))),
    (6.10, W_(("Toto,", 5.12, True))),
    (7.62, W_(("apa semua", 6.12, False), ("dah", 6.54, False), ("terlalu banyak", 6.74, True))),
    (9.10, W_(("Simpan", 7.80, True), ("dalam", 8.28, False), ("ni", 8.50, False))),
    (10.50, W_(("Saiz", 9.36, False), ("dia", 9.66, False), ("besar", 9.94, True))),
    (11.90, W_(("Dia", 10.72, False), ("lutsinar", 10.94, True), ("macam ni", 11.46, False))),
    (12.68, W_(("kita", 11.94, False), ("boleh", 12.14, False), ("nampak", 12.28, False))),
    (13.60, W_(("bahagian", 12.68, False), ("dalam", 13.02, True))),
    (14.95, W_(("Dia punya", 13.70, False), ("zip", 14.26, True), ("pula", 14.50, False))),
    (16.80, W_(("Tengok", 15.02, False), ("daripada", 15.40, False), ("bawah", 15.80, True))),
    (18.30, W_(("Dia", 17.06, False), ("dibuka", 17.30, True), ("sini", 17.76, False))),
    (19.90, W_(("sampai", 18.50, False), ("ke bawah", 18.80, True), ("juga", 19.34, False))),
    (21.00, W_(("Jadinya", 20.12, False), ("nak", 20.40, False), ("simpan", 20.66, True))),
    (22.00, W_(("barang-barang", 21.02, False), ("besar", 21.56, True))),
    (23.40, W_(("kita", 22.08, False), ("buka", 22.22, True), ("macam ni saja", 22.62, False))),
    (24.06, W_(("Letak", 23.46, True))),
    (25.50, W_(("kemudian", 24.08, False), ("baru kita", 24.44, False), ("zip balik", 25.02, True))),
    (26.16, W_(("Dengan", 25.52, False), ("adanya", 25.82, False))),
    (27.50, W_(("beg", 26.16, False), ("besar", 26.36, True), ("macam ni", 26.62, False))),
    (28.72, W_(("barang", 27.54, False), ("yang", 27.92, False), ("besar-besar", 28.14, True))),
    (29.40, W_(("kat", 28.72, False), ("rumah", 28.86, False), ("tu", 29.22, False))),
    (30.40, W_(("letak", 29.40, False), ("dalam ni", 29.78, True))),
    (31.60, W_(("dia akan", 30.42, False), ("lagi", 30.68, False), ("kemas", 30.92, True))),
    (32.54, W_(("lagi", 31.68, False), ("tersusun", 31.74, True))),
    (33.36, W_(("Berminat", 32.54, False))),
    (34.02, W_(("Klik", 33.40, False), ("beg", 33.54, True), ("kuning", 33.68, True))),
]
HOOK = dict(end=8.9, y=100, kicker="beg toto, saiz", title="besar",
            options=[("Barang banyak", "01"), ("Simpan semua", "02")], select_at=[3.48, 7.80])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (8.9, 13.62, "kelebihan", "1 / 3", "lutsinar, nampak dalam"),
    (13.62, 20.0, "kelebihan", "2 / 3", "zip sampai bawah"),
    (20.0, 25.52, "kelebihan", "3 / 3", "senang simpan"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (9.94, 13.58, "saiz besar ✓", 50, 250, 2.0),
    (12.28, 13.58, "nampak dalam ✓", 80, 320, -1.5),
    (14.26, 19.96, "zip ✓", 50, 250, 2.0),
    (18.50, 19.96, "buka sampai bawah ✓", 80, 320, -1.5),
    (22.22, 25.48, "buka", 50, 260, 2.0),
    (23.46, 25.48, "letak", 80, 340, -1.5),
    (25.02, 25.48, "zip balik ✓", 110, 420, 1.5),
]
CIRCLES = []
PHOTOS = [  # gambar listing dari owner – (mula, tamat, fail, x, y, lebar, sudut), masa SELEPAS potong
    (5.12, 8.84, "beg_besar_zip_assets/selimut.jpg", 560, 770, 460, 3.0),   # "Toto … simpan dalam ni"
    (9.36, 10.70, "beg_besar_zip_assets/utama.jpg", 540, 770, 480, -2.5),   # "saiz dia besar"
    (14.26, 16.80, "beg_besar_zip_assets/zip.jpg", 640, 770, 380, 3.0),     # "dia punya zip"
    (23.46, 25.48, "beg_besar_zip_assets/simpan.jpg", 540, 770, 480, -2.5), # "letak … zip balik"
    (30.42, 31.70, "beg_besar_zip_assets/kemas.jpg", 540, 770, 480, 3.0),   # "lagi kemas, lagi tersusun"
]
BIG_WORDS = []  # "kemas." @30.92 tutup muka (muka tinggi) -> dibuang
COVERS = [  # at = masa video ASAL
    dict(at=1.5, name="Beg Toto Transparent", points=["saiz besar", "lutsinar", "zip sampai bawah"]),
    dict(at=23.0, name="Beg Toto Transparent", points=["zip sampai bawah", "nampak dalam", "lagi kemas"]),
]
CTA = dict(title="besar", title_at=31.74, title_y=840, card_at=32.0, card_y=1460,
           card_label="Beg Toto", name="Beg Toto Transparent", tags="saiz besar · lutsinar · zip",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
