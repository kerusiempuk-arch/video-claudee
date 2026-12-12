# Scaffolding lipat (Drive 1nyeJ4fTBZ_6arIb9MjlFK_KiDoDuM6gH)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (11.58, 11.86),  # bunyi pendek selepas "sesuai"
    (14.38, 14.72),  # bunyi pendek selepas "staging"
]
SRC_END = 26.15
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 22.28
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.30, W_(("Dengan", 0.00, False), ("adanya", 0.50, False), ("benda ni", 0.72, False))),
    (2.06, W_(("macam-macam", 1.36, True))),
    (2.94, W_(("kita", 2.06, False), ("boleh", 2.32, False), ("buat", 2.56, False))),
    (3.94, W_(("Nak", 2.94, False), ("mengecat", 3.10, True), ("rumah", 3.46, False))),
    (5.20, W_(("nak", 4.02, False), ("ikat", 4.28, True), ("bata", 4.42, True))),
    (6.30, W_(("nak", 5.44, False), ("panjat", 5.74, True), ("kat", 6.16, False))),
    (7.40, W_(("tempat", 6.30, False), ("tinggi", 6.54, True))),
    (8.56, W_(("ataupun", 7.56, False), ("apa-apa", 7.98, False))),
    (10.10, W_(("kerja", 8.56, False), ("yang", 9.06, False), ("sesuai", 9.28, True))),
    (11.36, W_(("Ini", 10.20, False), ("scaffolding", 10.44, True))),
    (12.70, W_(("ataupun", 11.36, False), ("staging", 11.86, True))),
    (14.34, W_(("Dia", 12.76, False), ("foldable", 13.26, True))),
    (15.70, W_(("Senang", 14.34, False), ("boleh", 14.72, False), ("lipat", 14.94, True))),
    (17.30, W_(("nak", 15.70, False), ("buka", 15.88, True), ("nak", 16.48, False), ("tutup", 16.64, True))),
    (18.50, W_(("Dia", 17.34, False), ("lebih", 17.48, False), ("stabil", 17.72, True))),
    (19.60, W_(("dia", 18.52, False), ("ringan", 18.64, True), ("saja", 18.98, False))),
    (20.40, W_(("Berminat", 19.66, False), ("dengan", 20.00, False))),
    (21.46, W_(("scaffolding", 20.38, True), ("ni", 21.00, False))),
    (22.28, W_(("dapatkan", 21.48, False), ("di beg", 21.80, True), ("kuning", 22.02, True))),
]
HOOK = dict(end=10.10, y=100, kicker="scaffolding lipat", title="serbaguna",
            options=[("Cat rumah", "01"), ("Ikat bata", "02"), ("Tempat tinggi", "03")], select_at=[3.10, 4.28, 5.74])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (10.10, 14.30, "kelebihan", "1 / 3", "boleh dilipat"),
    (14.30, 17.30, "kelebihan", "2 / 3", "senang buka & tutup"),
    (17.30, 19.60, "kelebihan", "3 / 3", "lebih stabil"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (11.86, 13.20, "scaffolding / staging", 50, 250, 2.0),
    (14.94, 17.25, "boleh lipat", 50, 260, 2.0),
    (15.88, 17.25, "nak buka", 80, 340, -1.5),
    (16.64, 17.25, "nak tutup ✓", 110, 420, 1.5),
    (17.72, 19.55, "lebih stabil ✓", 50, 260, 2.0),
    (18.64, 19.55, "ringan ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = [(13.26, 14.30, "foldable", True)]
COVERS = [  # at = masa video ASAL
    dict(at=24.5, name="Scaffolding Lipat", points=["Boleh lipat", "Lebih stabil", "Serbaguna"]),
    dict(at=19.0, name="Scaffolding Lipat", points=["Senang buka tutup", "Ringan", "Kerja tinggi"]),
]
CTA = dict(title="serbaguna", title_at=19.66, title_y=840, card_at=19.90, card_y=1180,
           card_label="Scaffolding Lipat", name="Scaffolding Lipat", tags="boleh lipat · stabil · serbaguna",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
