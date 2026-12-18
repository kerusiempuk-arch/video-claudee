# Beg waterproof (Drive 1St5GTXJpzusdGVm5nq41-3UH90eQQ0q4) — produk sama pernah: styles/style-2/projects/beg_waterproof.py
# Bina: python3 -I styles/style-1/build.py work/v1st5/raw.mp4 styles/style-1/projects/beg_waterproof.py work/v1st5/hf
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.90),    # "Ya/ayah" pembuka
    (9.80, 10.22),   # "okay"
    (13.20, 13.64),  # "haa" sebelum "sangat senang"
    (6.05, 6.40),    # "okay" sebelum "ini penutup"
    (28.40, 29.58),  # "okay" sebelum "kita buka"
    (17.10, 17.32),  # "ha"
    (20.70, 21.08),  # "okay"
    (22.52, 23.02),  # "ha"
    (24.22, 25.20),  # "okay ... ha"
    (26.34, 26.62),  # "okay"
    (36.18, 39.05),  # "okay" + bunyi sebelum CTA
]
SRC_END = 42.85
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 28.32
CAPTION_Y = 740       # berdiri + kerap tunduk lihat beg
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.92, W_(("Kaki", 0.00, False), ("kamping", 0.20, True))),
    (1.70, W_(("kaki", 0.92, False), ("memancing", 1.10, True))),
    (2.70, W_(("apa", 1.70, False), ("semua", 1.94, False), ("tu", 2.24, False))),
    (3.52, W_(("Beg ni", 2.70, False), ("sangat", 3.16, False))),
    (5.34, W_(("sesuai", 3.52, True), ("untuk", 4.02, False), ("anda", 4.32, False))),
    (6.56, W_(("Ini", 5.34, False), ("penutup", 5.48, True), ("dia ni", 5.98, False))),
    (7.42, W_(("Dia", 6.56, False), ("berpelekat", 6.76, True))),
    (7.90, W_(("macam tu", 7.42, False))),
    (9.08, W_(("Kita", 7.90, False), ("lekat", 8.10, True), ("macam tu", 8.50, False))),
    (9.58, W_(("Lepas tu", 9.08, False), ("kita", 9.30, False))),
    (10.56, W_(("gulung", 9.58, True), ("saja", 10.00, False))),
    (11.16, W_(("Sangat", 10.56, False), ("senang", 10.78, True))),
    (11.78, W_(("cara dia", 11.16, False))),
    (12.26, W_(("gulung", 11.78, True))),
    (13.06, W_(("Lepas tu", 12.26, False), ("ni", 12.56, False), ("kita", 12.80, False))),
    (14.34, W_(("sambungkan", 13.06, True), ("kedua-dua", 13.86, False))),
    (14.86, W_(("hujung", 14.34, True), ("ni", 14.66, False))),
    (15.98, W_(("Kita", 14.86, False), ("sambung", 15.04, True), ("saja", 15.54, False))),
    (17.00, W_(("Boleh", 15.98, False), ("pegang", 16.14, True), ("macam ni", 16.54, False))),
    (18.10, W_(("Kalau", 17.00, False), ("menggelembung", 17.24, True))),
    (19.00, W_(("dia", 18.10, False), ("boleh", 18.26, False), ("buang", 18.48, True))),
    (19.60, W_(("angin", 19.00, True), ("dia", 19.38, False))),
    (20.58, W_(("Kita", 19.60, False), ("buka", 19.74, True), ("ni", 20.14, False))),
    (21.80, W_(("dan kita", 20.58, False), ("tekan", 20.86, True), ("saja", 21.24, False))),
    (22.96, W_(("angin", 21.80, False), ("dia akan", 21.98, False), ("keluar", 22.30, True))),
    (24.06, W_(("Jadinya", 22.96, False), ("dia", 23.36, False), ("saiz", 23.86, True))),
    (25.48, W_(("dia akan", 24.06, False), ("jadi", 24.56, False), ("lebih kecil", 24.78, True))),
    (26.18, W_(("Berminat", 25.48, False), ("dengan", 25.82, False))),
    (27.54, W_(("beg", 26.18, False), ("waterproof", 26.68, True), ("ni", 27.14, False))),
    (28.32, W_(("dapatkan", 27.54, False), ("di beg", 27.84, True), ("kuning", 28.02, True))),
]
HOOK = dict(end=5.34, y=100, kicker="beg waterproof", title="sesuai",
            options=[("Kaki kamping", "01"), ("Kaki memancing", "02")], select_at=[0.20, 1.10])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (5.34, 12.26, "kelebihan", "1 / 3", "penutup berpelekat"),
    (12.26, 17.00, "kelebihan", "2 / 3", "sambung kedua-dua hujung"),
    (17.00, 25.48, "kelebihan", "3 / 3", "boleh buang angin"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.10, 12.16, "lekat ✓", 50, 260, 2.0),
    (9.58, 12.16, "gulung saja ✓", 80, 340, -1.5),
    (10.78, 12.16, "sangat senang ✓", 110, 420, 1.5),
    (13.06, 16.90, "sambung hujung ✓", 50, 260, 2.0),
    (16.14, 16.90, "boleh pegang ✓", 80, 340, -1.5),
    (19.74, 25.40, "buka & tekan", 720, 260, 2.0),
    (22.30, 25.40, "angin keluar ✓", 700, 340, -1.5),
]
CIRCLES = []
PHOTOS = [  # gambar listing owner – (mula, tamat, fail, x, y, lebar, sudut), y 830 sebab CAPTION_Y 740
    (0.20, 0.92, "beg_waterproof_assets/kemping.jpg", 560, 830, 440, 3.0),   # "kaki kamping"
    (9.58, 12.16, "beg_waterproof_assets/gulung.jpg", 640, 830, 360, -2.5),  # "gulung saja"
    (19.74, 22.20, "beg_waterproof_assets/injap.jpg", 600, 830, 420, 3.0),   # "kita buka ni ... tekan"
    (23.86, 25.40, "beg_waterproof_assets/mampat.jpg", 520, 830, 500, -2.5), # "saiz dia jadi lebih kecil"
]
BIG_WORDS = []  # "kecil." kena cermin mata – buang
COVERS = [  # at = masa video ASAL
    dict(at=17.4, name="Beg Waterproof", points=["Penutup berpelekat", "Boleh buang angin", "Sangat senang"]),
    dict(at=27.0, name="Beg Waterproof", points=["Kaki kamping", "Kaki memancing", "Saiz jadi kecil"]),
]
CTA = dict(title="sesuai", title_at=25.48, title_y=230, card_at=25.80, card_y=1180,
           card_label="Beg Waterproof", name="Beg Waterproof", tags="berpelekat · boleh pegang · buang angin",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
