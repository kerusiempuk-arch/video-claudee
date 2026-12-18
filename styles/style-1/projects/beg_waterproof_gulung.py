# Beg waterproof (dry bag gulung) (Drive 1St5GTXJpzusdGVm5nq41-3UH90eQQ0q4)
# Bina: python3 -I styles/style-1/build.py work/v1/raw.mp4 styles/style-1/projects/beg_waterproof_gulung.py work/v1/hf
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.90),    # "Ya,"
    (9.80, 10.28),   # "okay"
    (13.15, 13.57),  # "Ha,"
    (17.10, 17.32),  # "Ha,"
    (20.70, 21.08),  # "Okay,"
    (22.55, 23.02),  # "Ha,"
    (24.20, 25.20),  # "Okay. Ha,"
    (26.34, 26.62),  # "Okay,"
    (6.12, 6.34),    # "okay" pendek
    (29.08, 29.86),  # "Okay,"
    (36.25, 38.92),  # bunyi + "oke, nah" sebelum CTA
]
SRC_END = 42.78
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 28.81
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
SFX_WHOOSH = "drop"
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.92, W_(("Kaki", 0.00, False), ("kemping", 0.20, True))),
    (1.92, W_(("kaki", 0.92, False), ("memancing", 1.10, True))),
    (2.56, W_(("semua", 1.92, False), ("itu", 2.24, False))),
    (3.52, W_(("Beg", 2.56, False), ("ni", 2.76, False), ("sangat", 3.16, False))),
    (5.46, W_(("sesuai", 3.52, True), ("untuk", 4.00, False), ("anda", 4.32, False))),
    (6.68, W_(("Ini", 5.46, False), ("penutup", 5.60, True), ("dia", 6.10, False))),
    (8.02, W_(("dia", 6.68, False), ("berpelekat", 6.86, True))),
    (9.26, W_(("Kita", 8.02, False), ("lekat", 8.22, True), ("macam tu", 8.62, False))),
    (10.64, W_(("lepas tu", 9.26, False), ("kita", 9.40, False), ("gulung saja", 9.72, True))),
    (12.00, W_(("Sangat", 10.64, False), ("senang", 10.92, True), ("caranya", 11.32, False))),
    (12.96, W_(("Gulung", 12.00, True), ("lepas tu", 12.40, False))),
    (14.00, W_(("kita", 12.96, False), ("sambungkan", 13.22, True))),
    (15.02, W_(("kedua-dua", 14.00, False), ("hujung", 14.44, True))),
    (16.10, W_(("Kita", 15.02, False), ("sambung", 15.20, False), ("saja", 15.68, True))),
    (17.22, W_(("Boleh", 16.10, False), ("pegang", 16.28, True), ("macam ni", 16.68, False))),
    (18.24, W_(("Kalau", 17.22, False), ("menggelembung", 17.36, True))),
    (19.14, W_(("dia", 18.24, False), ("boleh", 18.42, False), ("buang", 18.64, True))),
    (20.28, W_(("angin", 19.14, True), ("dia", 19.54, False))),
    (20.90, W_(("Buka", 20.28, False), ("ni", 20.44, False))),
    (22.08, W_(("dan", 20.90, False), ("kita", 20.94, False), ("tekan saja", 21.14, True))),
    (23.22, W_(("angin", 22.08, False), ("dia", 22.26, False), ("akan keluar", 22.40, True))),
    (24.34, W_(("Jadinya", 23.22, False), ("saiz", 24.14, True))),
    (25.32, W_(("dia", 24.34, False), ("akan", 24.58, False), ("jadi", 24.86, False))),
    (26.02, W_(("lebih", 25.06, False), ("kecil", 25.32, True))),
    (27.16, W_(("Berminat", 26.02, False), ("dengan", 26.30, False), ("beg", 26.90, False))),
    (28.04, W_(("waterproof", 27.16, True), ("ni", 27.62, False))),
    (28.81, W_(("dapatkan", 28.04, False), ("di beg", 28.32, True), ("kuning", 28.52, True))),
]
HOOK = dict(end=4.90, y=100, kicker="beg", title="waterproof",
            options=[("Kemping", "01"), ("Memancing", "02")], select_at=[0.20, 1.10])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (4.90, 10.60, "kelebihan", "1 / 3", "penutup berpelekat"),
    (10.60, 17.20, "kelebihan", "2 / 3", "sangat senang tutup"),
    (17.20, 26.00, "kelebihan", "3 / 3", "boleh buang angin"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.86, 10.50, "berpelekat ✓", 50, 260, 2.0),
    (9.72, 10.50, "gulung saja ✓", 80, 340, -1.5),
    (13.22, 17.10, "sambung hujung ✓", 50, 260, 2.0),
    (16.28, 17.10, "boleh pegang ✓", 80, 340, -1.5),
    (18.64, 25.25, "buang angin ✓", 50, 260, 2.0),
    (21.14, 25.25, "tekan saja ✓", 80, 340, -1.5),
]
CIRCLES = []
COVERS = []
PHOTOS = []
BIG_WORDS = [(25.32, 26.00, "kecil", True)]
CTA = dict(title="waterproof", title_at=26.02, title_y=230, card_at=26.30, card_y=1180,
           card_label="Beg Waterproof", name="Beg Waterproof", tags="berpelekat · senang gulung · buang angin",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
