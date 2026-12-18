# Pisau lipat (Drive 1-aeSap6DgAFJeuQ5yVieTG2FsS4XSDXe) — Style 1. Bina: python3 -I styles/style-1/build.py work/v1/raw.mp4 styles/style-1/projects/pisau_lipat.py work/v1/hf
REMOVE = [
    (0.00, 0.66),    # senyap awal
    (2.35, 2.63),    # "haa"
    (7.95, 8.62),    # "semua," (ulangan) -> "… botol ke apa, semua boleh"
    (10.60, 11.55),  # "Okay?"
    (13.55, 13.97),  # "tengok dia" (ulangan) -> "… pemegang, melengkung macam itu"
    (14.90, 18.67),  # "Sejadinya… ah… yes… haa" (tak jelas)
]
SRC_END = 25.55
TAIL = 0.0
PUNCH_Y = 0.3

END = 17.67
CAPTION_Y = 900       # duduk, muka tinggi dalam frame
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = None      # YAVG 108 — dah cukup terang (auto memudarkan dinding kuning)
CAPTION_ACCENT = (255, 212, 59, 255)   # baju corak warna-warni — kuning lebih jelas

CAPTIONS = [
    (1.30, [("Pisau", 0.00, False), ("ni", 0.36, False), ("sangat", 0.54, False)]),
    (1.90, [("tajam", 0.86, True), ("tau.", 1.30, False)]),
    (3.10, [("Macam-macam", 2.02, False), ("boleh", 2.42, False), ("buat.", 2.62, True)]),
    (4.40, [("Nak", 3.50, False), ("kupas", 3.62, True)]),
    (4.90, [("buah,", 4.48, True), ("nak", 4.72, False)]),
    (6.20, [("buka", 4.92, True), ("tudung", 5.28, False), ("botol,", 5.60, False)]),
    (6.95, [("semua", 6.28, False), ("boleh.", 6.56, True)]),
    (7.74, [("Nak", 7.02, False), ("potong", 7.16, True), ("buah", 7.54, False)]),
    (8.28, [("pun", 7.74, False), ("boleh.", 7.86, False)]),
    (9.15, [("Sangat", 8.30, False), ("tajam.", 8.58, True)]),
    (9.80, [("Tengok", 9.22, False), ("dia", 9.46, False), ("punya", 9.58, False)]),
    (10.72, [("pemegang", 9.80, True), ("melengkung", 10.20, False)]),
    (11.30, [("macam", 10.72, False), ("tu.", 10.98, False)]),
    (12.90, [("Pegang", 11.40, False), ("lagi", 11.86, False), ("selesa.", 12.14, True)]),
    (14.20, [("Harga", 13.10, False), ("sangat", 13.32, False), ("murah.", 13.62, True)]),
    (14.95, [("Besi", 14.38, False), ("dia", 14.70, False)]),
    (15.75, [("tak", 15.04, False), ("berkarat.", 15.06, True)]),
    (16.50, [("Stainless", 15.82, True), ("steel.", 16.18, True)]),
    (17.30, [("Berminat,", 16.60, False), ("klik", 17.22, False)]),
    (17.67, [("beg", 17.32, True), ("kuning", 17.50, True)]),
]
HOOK = dict(end=8.25, y=100,
            kicker="pisau lipat", title="serbaguna",
            options=[("Kupas buah", "01"), ("Buka botol", "02"), ("Potong buah", "03")],
            select_at=[3.50, 4.92, 7.02])
SECTIONS = [
    (8.30, 12.90, "kelebihan", "1 / 2", "tajam · pemegang selesa"),
    (13.10, 16.55, "kelebihan", "2 / 2", "murah · tak berkarat"),
]
STICKERS = [
    (8.58, 12.90, "sangat tajam ✓", 50, 260, 2),
    (9.80, 12.90, "pemegang melengkung ✓", 80, 340, -1.5),
    (12.14, 12.90, "lagi selesa ✓", 110, 420, 1.5),
    (13.62, 16.55, "harga murah ✓", 50, 260, 2),
    (15.06, 16.55, "tak berkarat ✓", 80, 340, -1.5),
    (15.82, 16.55, "stainless steel ✓", 110, 420, 1.5),
]
CIRCLES = []
COVERS = []
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="murah", title_at=16.60, title_y=190, card_at=16.60, card_y=1460,
           card_label="Pisau lipat", name="Pisau lipat", tags="Tajam · Selesa · Stainless",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
