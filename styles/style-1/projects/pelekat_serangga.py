# Pelekat serangga kuning (Drive 1_1miIkhm00gw2BR16NPiIgkmEfzk6Zik)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (12.41, 12.95),  # "okay" selepas "berbahaya"
    (17.52, 17.71),  # "okay" selepas "saja"
    (20.50, 20.80),  # "okay" sebelum CTA
]
SRC_END = 24.50
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 21.09
CAPTION_Y = 750   # berdiri + kerap tunduk lihat produk (muka turun)
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = None   # YAVG 133 – tak gelap; dicerahkan nampak pudar (dinding kuning)
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.30, W_(("Pelekat", 0.00, False), ("serangga", 0.54, True))),
    (2.10, W_(("Gantung", 1.56, False), ("pada", 1.86, False))),
    (2.92, W_(("ranting", 2.10, True), ("pokok", 2.50, False))),
    (4.14, W_(("pada", 3.16, False), ("dahan", 3.24, True), ("pokok", 3.54, False))),
    (5.40, W_(("Serangga", 4.36, False), ("buah", 4.78, True), ("ke", 5.16, False))),
    (6.26, W_(("ataupun", 5.40, False), ("serangga", 5.78, False))),
    (6.82, W_(("yang", 6.26, False), ("mengganggu", 6.44, False))),
    (7.92, W_(("pokok", 6.82, False), ("bunga", 7.16, True), ("tu", 7.56, False))),
    (8.90, W_(("sangat", 7.92, False), ("sesuai", 8.38, True))),
    (9.50, W_(("Dia", 8.98, False), ("tanpa", 9.16, False))),
    (10.20, W_(("bahan", 9.50, False), ("kimia", 9.66, True))),
    (11.44, W_(("tanpa", 10.20, False), ("racun", 10.44, True), ("berbahaya", 10.78, True))),
    (12.44, W_(("Serangga", 11.66, False), ("datang", 12.00, False))),
    (13.24, W_(("dia", 12.60, False), ("akan", 12.62, False), ("tertarik", 12.76, True))),
    (14.68, W_(("dia", 13.64, False), ("melekat", 14.22, True))),
    (15.46, W_(("kat", 14.68, False), ("sini", 14.88, False), ("saja", 15.14, False))),
    (16.56, W_(("Siap", 15.70, False), ("bagi", 15.86, False), ("talinya", 16.08, True))),
    (17.26, W_(("lagi", 16.56, False), ("untuk", 16.92, False))),
    (18.20, W_(("kita", 17.26, False), ("nak", 17.46, False), ("gantung", 17.60, True))),
    (19.10, W_(("Berminat", 18.32, False), ("dengan", 18.70, False))),
    (20.26, W_(("pelekat", 19.10, True), ("serangga", 19.50, True), ("ni", 20.02, False))),
    (21.09, W_(("dapatkan", 20.36, False), ("di beg", 20.64, True), ("kuning", 20.74, True))),
]
HOOK = dict(end=4.30, y=100, kicker="pelekat", title="serangga",
            options=[("Ranting pokok", "01"), ("Dahan pokok", "02")], select_at=[2.10, 3.24])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (4.30, 8.94, "kelebihan", "1 / 3", "serangga buah & bunga"),
    (8.94, 11.55, "kelebihan", "2 / 3", "tanpa racun"),
    (11.55, 18.25, "kelebihan", "3 / 3", "serangga terus melekat"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut) — muka di kiri atas -> sticker di kanan
    (4.78, 8.90, "serangga buah ✓", 720, 260, 2.0),
    (7.16, 8.90, "pokok bunga ✓", 760, 340, -1.5),
    (9.66, 11.50, "tanpa kimia ✓", 720, 260, 2.0),
    (10.44, 11.50, "tanpa racun ✓", 760, 340, -1.5),
    (12.76, 15.50, "tertarik ✓", 720, 260, 2.0),
    (14.22, 15.50, "terus melekat ✓", 760, 340, -1.5),
    (16.08, 18.20, "siap tali ✓", 720, 260, 2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=23.5, name="Pelekat Serangga", points=["Tanpa racun", "Siap tali", "Gantung di pokok"]),
    dict(at=6.0, name="Pelekat Serangga", points=["Serangga buah", "Pokok bunga", "Tanpa kimia"], text_up=-380),
]
CTA = dict(title="serangga", title_at=18.32, title_y=880, card_at=18.60, card_y=1460,
           card_label="Pelekat Serangga", name="Pelekat Serangga", tags="tanpa racun · siap tali · pokok buah",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
