# Perancah lipat – cat rumah (Drive 1rMN0YqyiTJAqf0bajzNK1XVQSf3mBCfB) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.60, 6.62),    # "okey" + bunyi tak jelas sebelum "anak-anak"
    (9.10, 9.42),    # "okey"
    (12.05, 12.48),  # "okey"
    (32.60, 33.32),  # bunyi pendek / mula tersekat sebelum "selepas"
    (29.12, 29.68),  # "dawai ini," (ulang -> simpan "dawai besi")
]
SRC_END = 44.6        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 35.88
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.62, W_(("Aku", 0.00, False), ("guna", 0.84, False), ("benda ni", 1.20, False))),
    (2.54, W_(("untuk", 1.62, False), ("nak", 1.94, False), ("mengecat", 2.18, True))),
    (3.40, W_(("rumah", 2.54, True), ("aku", 2.84, False))),
    (4.34, W_(("Sekarang", 3.48, False), ("ni", 4.04, False))),
    (5.02, W_(("anak-anak", 4.34, True), ("aku", 4.78, False))),
    (5.66, W_(("semua", 5.02, False), ("tengah", 5.36, False))),
    (6.55, W_(("mengecat", 5.66, True), ("rumah", 6.12, False))),
    (7.22, W_(("Aku", 6.60, False), ("ambil", 6.72, False), ("peluang", 6.92, False))),
    (8.32, W_(("masa", 7.22, False), ("tengah", 7.62, False), ("cuti", 7.94, True))),
    (9.00, W_(("sekarang", 8.32, False), ("ni", 8.68, False))),
    (10.66, W_(("Yang", 9.10, False), ("spesialnya", 9.20, True), ("benda ni", 9.76, False))),
    (11.74, W_(("senang", 10.66, True), ("dibawa", 11.30, False))),
    (12.80, W_(("ke", 11.74, False), ("mana-mana", 11.96, True))),
    (13.94, W_(("Nak", 13.00, False), ("angkat", 13.16, True), ("nak pindah", 13.34, False))),
    (15.10, W_(("ke", 13.94, False), ("penjuru", 14.10, False), ("mana-mana", 14.46, False))),
    (15.80, W_(("senang", 15.24, True))),
    (17.30, W_(("Sebabnya", 15.88, False), ("dia", 16.54, False), ("ringan", 16.70, True))),
    (18.76, W_(("Bagi", 17.36, False), ("yang", 17.60, False), ("kaki dia ni", 17.88, True))),
    (19.80, W_(("kita", 18.82, False), ("boleh", 19.02, False), ("laras", 19.24, True))),
    (20.62, W_(("nak", 19.86, False), ("tinggi", 20.02, True))),
    (21.60, W_(("nak", 20.64, False), ("rendah", 20.80, True))),
    (22.56, W_(("Ini", 21.88, False), ("dia", 22.12, False), ("ada", 22.30, False))),
    (23.40, W_(("dawai", 22.56, True), ("besi", 22.84, True))),
    (24.18, W_(("untuk", 23.40, False), ("nak", 23.88, False))),
    (25.20, W_(("lebih", 24.18, False), ("stabil", 24.50, True))),
    (25.96, W_(("Selepas", 25.26, False), ("tu", 25.64, False))),
    (27.10, W_(("kalau", 25.96, False), ("tak nak", 26.22, False), ("guna", 26.58, False))),
    (28.20, W_(("kita", 27.22, False), ("boleh", 27.36, False), ("lipat", 27.58, True))),
    (29.30, W_(("dan", 28.20, False), ("simpan", 28.50, True), ("dia", 29.08, False))),
    (30.10, W_(("Dia", 29.30, False), ("pun", 29.88, False))),
    (31.10, W_(("sangat", 30.10, False), ("ringan", 30.32, True))),
    (32.26, W_(("bahkan", 31.22, False), ("heavy duty", 31.48, True))),
    (33.30, W_(("Berminat", 32.28, False), ("dengan", 32.74, False))),
    (34.16, W_(("scaffolding", 33.42, True), ("ni", 33.82, False))),
    (35.88, W_(("dapatkan", 34.16, False), ("di beg", 34.58, True), ("kuning", 34.80, True))),
]
HOOK = dict(end=9.00, y=100, kicker="perancah lipat untuk", title="cat rumah",
            options=[("Rumah sendiri", "01"), ("Masa cuti", "02")], select_at=[2.54, 7.94])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (9.00, 17.30, "kelebihan", "1 / 3", "senang dibawa"),
    (17.30, 21.60, "kelebihan", "2 / 3", "boleh laras tinggi"),
    (21.60, 29.30, "kelebihan", "3 / 3", "stabil & boleh lipat"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (13.16, 17.20, "senang angkat ✓", 50, 260, 2.0),
    (13.52, 17.20, "senang pindah ✓", 80, 340, -1.5),
    (16.70, 17.20, "ringan ✓", 110, 420, 1.5),
    (20.02, 21.50, "tinggi ✓", 50, 260, 2.0),
    (20.80, 21.50, "rendah ✓", 80, 340, -1.5),
    (22.56, 29.20, "dawai besi ✓", 50, 260, 2.0),
    (24.50, 29.20, "lebih stabil ✓", 80, 340, -1.5),
    (27.58, 29.20, "lipat & simpan ✓", 110, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = []  # "ringan." di atas tutup muka -> guna tajuk CTA sahaja
COVERS = [  # at = masa video ASAL
    dict(at=2.5, name="Perancah Lipat", points=["Senang dibawa", "Boleh laras", "Boleh lipat"]),
    dict(at=30.0, name="Perancah Lipat", points=["Dawai besi", "Lebih stabil", "Ringan"]),
]
CTA = dict(title="ringan", title_at=32.28, title_y=840, card_at=32.60, card_y=1180,
           card_label="Perancah Lipat", name="Perancah Lipat (Scaffolding)", tags="ringan · boleh laras · boleh lipat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
