# Pisau pengupas (Drive 1-aeSap6DgAFJeuQ5yVieTG2FsS4XSDXe) — Style 1. Bina: python3 -I styles/style-1/build.py work/v1/raw.mp4 styles/style-1/projects/pisau_lipat.py work/v1/hf
REMOVE = [
    (0.00, 0.66),    # senyap awal
    (2.35, 2.63),    # "haa"
    (3.95, 6.20),    # "Nak kupas buah" (owner: sama dgn "potong buah")
    (7.95, 8.62),    # "semua," (ulangan) -> "… botol ke apa, semua boleh"
    (10.60, 11.55),  # "Okay?"
    (13.55, 13.97),  # "tengok dia" (ulangan) -> "… pemegang, melengkung macam itu"
    (14.90, 18.67),  # "Sejadinya… ah… yes… haa" (tak jelas)
]
SRC_END = 25.55
TAIL = 0.0
PUNCH_Y = 0.3

END = 16.02
CAPTION_Y = 900       # duduk, muka tinggi dalam frame
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = None      # YAVG 108 — dah cukup terang (auto memudarkan dinding kuning)
CAPTION_ACCENT = (255, 212, 59, 255)   # baju corak warna-warni — kuning lebih jelas

CAPTIONS = [
    (1.30, [("Pisau", 0.00, False), ("ni", 0.36, False), ("sangat", 0.54, False)]),
    (1.90, [("tajam", 0.86, True), ("tau.", 1.30, False)]),
    (3.10, [("Macam-macam", 2.02, False), ("boleh", 2.42, False), ("buat.", 2.62, True)]),
    (3.62, [("Nak", 3.14, False), ("buka", 3.28, True)]),
    (4.55, [("tudung", 3.63, False), ("botol,", 3.95, False)]),
    (5.30, [("semua", 4.63, False), ("boleh.", 4.91, True)]),
    (6.06, [("Nak", 5.38, False), ("potong", 5.51, True), ("buah", 5.89, False)]),
    (6.63, [("pun", 6.09, False), ("boleh.", 6.21, False)]),
    (7.50, [("Sangat", 6.65, False), ("tajam.", 6.93, True)]),
    (8.15, [("Tengok", 7.57, False), ("dia", 7.81, False), ("punya", 7.93, False)]),
    (9.07, [("pemegang", 8.15, True), ("melengkung", 8.55, False)]),
    (9.65, [("macam", 9.07, False), ("tu.", 9.33, False)]),
    (11.25, [("Pegang", 9.75, False), ("lagi", 10.21, False), ("selesa.", 10.49, True)]),
    (12.55, [("Harga", 11.45, False), ("sangat", 11.67, False), ("murah.", 11.97, True)]),
    (13.30, [("Besi", 12.73, False), ("dia", 13.05, False)]),
    (14.10, [("tak", 13.24, False), ("berkarat.", 13.40, True)]),
    (14.85, [("Stainless", 14.17, True), ("steel.", 14.53, True)]),
    (15.65, [("Berminat,", 14.95, False), ("klik", 15.60, False)]),
    (16.02, [("beg", 15.66, True), ("kuning", 15.80, True)]),
]
HOOK = dict(end=6.60, y=100,
            kicker="pisau pengupas", title="serbaguna",
            options=[("Buka botol", "01"), ("Potong buah", "02")],
            select_at=[3.28, 5.37])
SECTIONS = [
    (6.65, 11.25, "kelebihan", "1 / 2", "tajam · pemegang selesa"),
    (11.45, 14.90, "kelebihan", "2 / 2", "murah · tak berkarat"),
]
STICKERS = [
    (6.93, 11.25, "sangat tajam ✓", 50, 260, 2),
    (8.15, 11.25, "pemegang melengkung ✓", 80, 340, -1.5),
    (10.49, 11.25, "lagi selesa ✓", 110, 420, 1.5),
    (11.97, 14.90, "harga murah ✓", 50, 260, 2),
    (13.41, 14.90, "tak berkarat ✓", 80, 340, -1.5),
    (14.17, 14.90, "stainless steel ✓", 110, 420, 1.5),
]
CIRCLES = []
COVERS = [  # produk di dada + muka di atas -> teks di bawah produk
    dict(at=24.3, name="Pisau Pengupas", points=["Sangat tajam", "Pemegang selesa", "Stainless steel"], text_up=-380),
    dict(at=19.0, name="Pisau Pengupas", points=["Harga murah", "Tak berkarat", "Serbaguna"], text_up=-380),
]
PHOTOS = [  # gambar listing owner (asal penuh dalam pisau_lipat_assets/asal/)
    (5.38, 6.60, "pisau_lipat_assets/kupas.jpg", 70, 990, 380, -3.0),        # "nak potong buah pun boleh"
    (6.93, 9.00, "pisau_lipat_assets/tajam.jpg", 70, 990, 340, -2.5),        # "sangat tajam"
    (9.75, 11.25, "pisau_lipat_assets/pegang.jpg", 70, 990, 340, 3.0),       # "pegang lagi selesa"
    (12.73, 14.90, "pisau_lipat_assets/stainless.jpg", 70, 990, 400, -2.5),  # "besi tak berkarat, stainless steel"
]
BIG_WORDS = []
CTA = dict(title="murah", title_at=14.95, title_y=165, card_at=14.95, card_y=1460,
           card_label="Pisau pengupas", name="Pisau pengupas", tags="Tajam · Selesa · Stainless",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
