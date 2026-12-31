# Minyak gris sintetik – engsel pintu kereta (Drive 1SaFdxiQXoJWb0cQC1uofWCvz9F5CmoIR) — bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.72, 2.52),    # "aa, ni" sebelum "pakai ni"
    (9.45, 11.06),   # "okey"
    (15.26, 16.02),  # "okey"
    (17.36, 18.60),  # "okey" di tengah "geseran dia … lagi lancar"
    (19.98, 21.36),  # "okey"
    (24.30, 25.18),  # "okey"
    (30.52, 31.37),  # "okey"
]
SRC_END = 42.88
TAIL = 0.45
PUNCH_Y = 0.4        # muka hanya di awal & hujung, tengah tangan + produk

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 31.85
CAPTION_Y = 900      # muka rendah di awal/CTA (dagu ~y 870): kapsyen di bawah dagu
CARD_Y = 1450
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # latar kelabu pintu + baju biru

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.04, [("Engsel", 0.04, True), ("pintu", 0.64, False), ("dah", 0.90, False)]),
    (1.76, [("berbunyi", 1.06, True)]),
    (2.58, [("Pakai", 1.78, False), ("ni", 2.16, False)]),
    (3.38, [("minyak", 2.60, True), ("gris", 2.84, True)]),
    (4.52, [("Aku", 3.40, False), ("sapu", 3.72, True), ("saja", 4.18, False)]),
    (6.36, [("pada", 4.54, False), ("engsel-engsel", 4.84, True), ("pintu", 5.50, False)]),
    (6.82, [("yang", 6.38, False), ("dah", 6.62, False)]),
    (7.86, [("berbunyi", 6.84, True), ("tu", 7.50, False)]),
    (9.18, [("Fungsi", 7.88, False), ("dia", 8.12, False), ("untuk", 8.40, False)]),
    (10.42, [("melancarkan", 9.20, True), ("pergerakan", 9.80, False)]),
    (11.90, [("pintu", 10.44, False), ("ni,", 11.02, False), ("engsel", 11.30, True)]),
    (13.16, [("supaya", 11.92, False), ("geseran", 12.30, True), ("dia", 12.94, False)]),
    (14.48, [("lagi", 13.18, True), ("lancar", 13.88, True)]),
    (15.34, [("Satu", 14.50, False), ("lagi,", 14.76, False), ("dia", 15.18, False)]),
    (16.84, [("mencegah", 15.36, True), ("daripada", 15.90, False), ("karat", 16.26, True)]),
    (17.84, [("Bila", 16.86, False), ("kita", 17.18, False), ("sapu", 17.42, True)]),
    (19.02, [("semua", 17.86, False), ("macam", 18.12, False), ("ni,", 18.40, False)]),
    (19.70, [("nak", 19.04, False), ("buka,", 19.24, True)]),
    (20.90, [("nak", 19.72, False), ("tutup", 19.86, True), ("pintu,", 20.08, False)]),
    (21.14, [("dia", 20.92, False), ("dah", 21.04, False)]),
    (22.26, [("tak", 21.16, True), ("berbunyi", 21.34, True), ("lagi", 21.88, False)]),
    (22.58, [("Nak", 22.28, False), ("buat", 22.38, False)]),
    (23.60, [("senang", 22.60, True), ("saja", 23.06, False)]),
    (24.40, [("Lelaki", 23.62, True), ("ke,", 24.06, False)]),
    (25.34, [("perempuan", 24.42, True), ("ke,", 24.96, False)]),
    (25.94, [("semua", 25.36, True), ("boleh", 25.46, True)]),
    (26.44, [("Tak", 25.96, False), ("payah,", 26.12, False)]),
    (27.14, [("tak perlu", 26.46, False), ("nak", 26.84, False)]),
    (28.20, [("berkemahiran", 27.16, True), ("tinggi", 27.72, False)]),
    (29.08, [("Berminat", 28.22, False), ("dengan", 28.74, False)]),
    (30.54, [("minyak", 29.10, True), ("gris", 29.38, True), ("sintetik", 29.76, True), ("ni,", 30.42, False)]),
    (30.90, [("dapatkan", 30.56, False)]),
    (31.85, [("di beg", 30.92, True), ("kuning", 31.12, True)]),
]
HOOK = dict(end=4.50, y=70, kicker="engsel pintu dah", title="berbunyi",
            options=[("Engsel pintu", "01"), ("Minyak gris", "02"), ("Sapu saja", "03")], select_at=[0.30, 2.60, 3.72])
SECTIONS = [
    (7.88, 14.42, "kelebihan", "1 / 3", "pintu lebih lancar"),
    (14.50, 22.20, "kelebihan", "2 / 3", "cegah karat, tak berbunyi"),
    (22.28, 28.16, "kelebihan", "3 / 3", "senang guna"),
]
STICKERS = [
    (4.84, 7.80, "sapu di engsel ✓", 50, 260, 2.0),      # hook tamat awal: balang turun ke tempat kad
    (6.38, 7.80, "dah berbunyi ✗", 80, 340, -1.5),
    (9.20, 14.40, "lancarkan pintu ✓", 50, 260, 2.0),
    (13.18, 14.40, "lagi lancar ✓", 80, 340, -1.5),
    (15.36, 22.16, "cegah karat ✓", 50, 260, 2.0),
    (21.16, 22.16, "tak berbunyi ✓", 80, 340, -1.5),
    (22.60, 28.10, "senang saja ✓", 50, 260, 2.0),
    (25.36, 28.10, "semua boleh ✓", 80, 340, -1.5),
    (26.46, 28.10, "tak perlu mahir ✓", 110, 420, 1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=41.3, name="Minyak Gris", points=["Pintu lancar", "Cegah karat", "Senang guna"], text_up=-380),
    dict(at=24.0, name="Minyak Gris", points=["Engsel pintu", "Tak berbunyi", "Cegah karat"], text_up=300),
]
CTA = dict(title="lancar", title_at=28.26, title_y=1290, title_color=(255, 255, 255), card_at=29.10, card_y=1460,
           card_label="Minyak Gris", name="Minyak Gris", tags="lancar · cegah karat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
