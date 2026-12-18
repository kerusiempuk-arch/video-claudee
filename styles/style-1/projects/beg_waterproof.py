# Beg waterproof / dry bag (Drive 1St5GTXJpzusdGVm5nq41-3UH90eQQ0q4) — berdiri, pegang beg
REMOVE = [
    (0.00, 0.90),    # "Ya"
    (6.08, 6.62),    # "okay"
    (9.80, 10.28),   # "okay"
    (13.10, 13.74),  # "Ha"
    (17.05, 17.30),  # "Ha"
    (20.60, 21.06),  # "Okay"
    (22.45, 23.00),  # "Ha"
    (24.22, 25.18),  # "Okay" + "Ha"
    (26.34, 26.60),  # "Okay"
    (28.30, 29.47),  # "Okay"
    (36.25, 38.92),  # bunyi/"aa" selepas "lebih kecil"
]
SRC_END = 42.78
TAIL = 0.0
PUNCH_Y = 0.25
END = 28.34
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

CAPTIONS = [
    (0.92, [("Kaki", 0.00, False), ("kemping", 0.20, True)]),
    (1.86, [("kaki", 0.94, False), ("memancing", 1.10, True)]),
    (2.60, [("apa", 1.88, False), ("semua", 1.92, False), ("itu", 2.24, False)]),
    (3.48, [("Beg", 2.62, False), ("ni", 2.76, False), ("sangat", 3.14, False)]),
    (5.10, [("sesuai", 3.50, True), ("untuk", 4.02, False), ("anda", 4.32, False)]),
    (6.22, [("Ini", 5.14, False), ("penutup", 5.28, True), ("dia", 5.78, False)]),
    (7.68, [("Dia", 6.24, False), ("berpelekat", 6.54, True), ("macam tu", 7.24, False)]),
    (9.00, [("Kita", 7.70, False), ("lekat", 7.90, True), ("macam tu", 8.30, False)]),
    (9.38, [("Lepas tu", 9.02, False), ("kita", 9.14, False)]),
    (10.30, [("gulung", 9.40, True), ("saja", 9.80, False)]),
    (11.34, [("Sangat", 10.32, False), ("senang", 10.38, True), ("cara dia", 10.78, False)]),
    (12.68, [("gulung", 11.36, True), ("Lepas", 11.86, False), ("tu", 12.12, False)]),
    (13.44, [("kita", 12.46, False), ("sambungkan", 12.70, True)]),
    (14.48, [("kedua-dua", 13.46, False), ("hujung", 13.90, True), ("ni", 14.28, False)]),
    (15.64, [("Kita", 14.50, False), ("sambung", 14.70, True), ("saja", 15.20, False)]),
    (16.60, [("Boleh", 15.66, False), ("pegang", 15.80, True), ("macam ni", 16.20, False)]),
    (17.76, [("Kalau", 16.62, False), ("menggelembung", 16.90, True)]),
    (18.70, [("dia", 17.78, False), ("boleh", 17.98, False), ("buang", 18.20, True)]),
    (19.40, [("angin", 18.72, True), ("dia", 19.10, False)]),
    (20.36, [("Kita", 19.42, False), ("buka", 19.56, True), ("ni", 19.96, False)]),
    (21.60, [("Dan", 20.38, False), ("kita", 20.48, False), ("tekan", 20.70, True), ("saja", 21.06, False)]),
    (22.76, [("angin", 21.62, True), ("dia", 21.78, False), ("akan", 21.96, False), ("keluar", 22.12, True)]),
    (23.88, [("Jadinya", 22.78, False), ("dia", 23.16, False), ("saiz", 23.68, True)]),
    (24.82, [("dia", 23.90, False), ("akan", 24.10, False), ("jadi", 24.38, False), ("lebih", 24.60, False)]),
    (25.48, [("kecil", 24.84, True)]),
    (26.68, [("Berminat", 25.50, False), ("dengan", 25.82, False), ("beg", 26.42, False)]),
    (27.52, [("waterproof", 26.70, True), ("ni", 27.16, False)]),
    (28.34, [("dapatkan", 27.54, False), ("di beg", 27.86, True), ("kuning", 28.04, True)]),
]
HOOK = dict(end=4.90, y=100, kicker="beg waterproof", title="serbaguna",
            options=[("Kemping", "01"), ("Memancing", "02")], select_at=[0.20, 1.10])
SECTIONS = [
    (4.90, 11.84, "kelebihan", "1 / 3", "tutup pelekat"),
    (11.84, 16.60, "kelebihan", "2 / 3", "sambung hujung"),
    (16.60, 25.48, "kelebihan", "3 / 3", "buang angin"),
]
STICKERS = [
    (6.54, 11.82, "berpelekat ✓", 50, 260, 2.0),
    (9.40, 11.82, "gulung saja ✓", 80, 340, -1.5),
    (10.38, 11.82, "senang ✓", 110, 420, 1.5),
    (12.70, 16.58, "sambung hujung ✓", 50, 260, 2.0),
    (15.80, 16.58, "boleh pegang ✓", 80, 340, -1.5),
    (18.20, 25.48, "buang angin ✓", 700, 260, 2.0),   # muka di kiri -> sticker kanan
    (20.70, 25.48, "tekan saja ✓", 730, 340, -1.5),
    (24.84, 25.48, "saiz kecil ✓", 760, 420, 1.5),
]
CIRCLES = []
COVERS = []
PHOTOS = [  # gambar listing owner (salinan penuh: assets/products/beg_waterproof_yinpin/)
    (0.20, 1.86, "beg_waterproof_assets/kemping.jpg", 560, 770, 440, 3.0),    # "kaki kemping"
    (2.62, 4.86, "beg_waterproof_assets/pantai.jpg", 640, 770, 360, -2.5),    # "beg ni sangat sesuai untuk anda"
    (6.54, 8.84, "beg_waterproof_assets/penutup.jpg", 640, 770, 360, 3.0),    # "dia berpelekat"
    (9.40, 11.82, "beg_waterproof_assets/gulung.jpg", 660, 770, 340, -2.5),   # "kita gulung saja"
    (14.70, 16.58, "beg_waterproof_assets/pegang.jpg", 560, 770, 440, 3.0),   # "sambung saja, boleh pegang"
    (20.70, 22.76, "beg_waterproof_assets/injap.jpg", 580, 770, 420, -2.5),   # "kita tekan saja, angin keluar"
    (23.68, 25.48, "beg_waterproof_assets/kecil.jpg", 520, 770, 500, 3.0),    # "saiz dia akan jadi lebih kecil"
]
BIG_WORDS = []  # "kecil." tutup cermin mata (muka tinggi) -> jadi sticker
YELLOW = (255, 200, 40, 255)
CTA = dict(title="serbaguna", title_at=25.50, title_y=230, card_at=25.80, card_y=1180,
           card_label="Beg Waterproof", name="Beg Waterproof",
           tags="tutup gulung · buang angin · saiz kecil",
           button="Tekan beg kuning ↓", button_color=YELLOW, button_text_color=(22, 22, 26, 255))
