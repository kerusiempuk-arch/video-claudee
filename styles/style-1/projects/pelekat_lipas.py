# Pelekat Lipas & Cicak (Drive 19pUDC0QvKu98Any1NUlKcfNnw6pcAKeh) — berdiri di luar rumah; bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
REMOVE = [
    (5.84, 6.605),   # "okey, ha" sebelum "Ini siap bagi"
    (11.20, 12.25),  # "okey, ha" sebelum "Sesuai"
    (13.79, 15.12),  # "aa" di tengah "letak pada … bawah dapur"
    (21.88, 22.28),  # "okey" sebelum "Cicak datang"
    (28.92, 31.04),  # "nak tangkap memang…" tak habis – simpan sebutan kedua
    (32.52, 33.82),  # "berminat dengan" cubaan pertama
]
SRC_END = 38.20       # raw disenyapkan dari 37.80 (ada "hujan…" selepas "belakang ni"): ffmpeg -af "volume=0:enable='gte(t,37.80)'"
TAIL = 0.45
PUNCH_Y = 0.12        # muka tinggi dalam frame

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 28.50
CAPTION_Y = 1160      # bawah kipas pelekat yang dipegang di dada
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju merah-oren → kuning

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.20, [("Pelekat", 0.00, True), ("lipas", 0.52, True)]),
    (2.20, [("pelekat", 1.28, True), ("cicak", 1.64, True)]),
    (3.60, [("Ada", 2.26, False), ("10 pieces", 2.44, True), ("semua", 3.12, False)]),
    (5.12, [("Aku beli", 3.70, False), ("satu kotak", 4.08, True), ("terus", 4.74, False)]),
    (6.20, [("Ini", 5.34, False), ("siap", 5.72, True), ("bagi", 5.98, False)]),
    (7.10, [("umpan", 6.22, True), ("dia", 6.80, False)]),
    (7.95, [("Ini", 7.20, False), ("pelekat", 7.34, False), ("dia", 7.80, False)]),
    (8.78, [("kita", 7.96, False), ("buka", 8.16, True)]),
    (9.95, [("dan kita", 8.80, False), ("tabur", 9.04, True), ("umpan dia", 9.26, True)]),
    (10.58, [("Sesuai", 10.00, True)]),
    (11.46, [("dia", 10.62, False), ("letak", 10.78, False), ("pada", 11.10, False)]),
    (12.58, [("bawah", 11.48, False), ("dapur", 11.80, True), ("ke", 12.32, False)]),
    (14.00, [("belakang", 12.66, False), ("almari", 12.98, True), ("ke", 13.58, False)]),
    (15.20, [("bawah", 14.10, False), ("katil", 14.42, True), ("ke", 14.86, False)]),
    (16.16, [("dalam", 15.26, False), ("almari", 15.44, True)]),
    (17.20, [("atas", 16.24, False), ("almari", 16.50, True)]),
    (18.04, [("Cicak", 17.26, True), ("datang", 17.52, False)]),
    (19.32, [("dia nak", 18.08, False), ("makan", 18.34, False), ("umpan ni", 18.66, True)]),
    (20.06, [("dia akan", 19.36, False), ("melekat", 19.66, True)]),
    (20.62, [("kat", 20.08, False), ("sini", 20.24, False)]),
    (22.00, [("Ataupun", 20.68, False), ("lipas", 21.22, True)]),
    (22.88, [("Sangat", 22.04, True), ("sesuai", 22.28, True)]),
    (23.46, [("Nak", 22.94, False), ("tangkap", 23.04, False)]),
    (24.38, [("memang", 23.48, False), ("susah", 23.74, True)]),
    (25.16, [("Berminat", 24.42, False), ("dengan", 24.86, False)]),
    (26.28, [("pelekat", 25.18, True), ("cicak", 25.82, True)]),
    (27.16, [("dan", 26.30, False), ("lipas", 26.42, True), ("ni", 26.82, False)]),
    (28.50, [("dapatkan", 27.20, False), ("di beg", 27.56, True), ("kuning", 27.76, True)]),
]
HOOK = dict(end=5.12, y=60, kicker="pelekat lipas &", title="cicak",
            options=[("Pelekat lipas", "01"), ("Pelekat cicak", "02"), ("10 pieces", "03")], select_at=[0.05, 1.28, 2.44])
SECTIONS = [
    (5.30, 9.95, "kelebihan", "1 / 3", "siap dengan umpan"),
    (10.00, 17.20, "kelebihan", "2 / 3", "sesuai banyak tempat"),
    (17.26, 24.38, "kelebihan", "3 / 3", "cicak & lipas melekat"),
]
STICKERS = [
    (6.22, 9.90, "siap umpan ✓", 50, 260, 2.0),
    (9.04, 9.90, "buka & tabur ✓", 80, 340, -1.5),
    (11.80, 17.15, "bawah dapur ✓", 50, 225, 2.0),
    (12.98, 17.15, "belakang almari ✓", 80, 295, -1.5),
    (14.42, 17.15, "bawah katil ✓", 50, 365, 1.5),
    (19.66, 22.88, "cicak melekat ✓", 50, 260, 2.0),
    (21.22, 22.88, "lipas melekat ✓", 40, 340, -1.5),
    (23.04, 24.38, "nak tangkap susah ✗", 600, 230, 2.0),  # muka kiri atas → kanan
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=36.2, name="Pelekat Lipas & Cicak", points=["10 pieces", "siap umpan", "buka & tabur"], text_up=-480),
    dict(at=7.5, name="Pelekat Lipas & Cicak", points=["siap umpan", "bawah dapur", "belakang almari"], text_up=-480),
]
CTA = dict(title="cicak", title_at=25.82, title_y=1310, title_color=(255, 255, 255), card_at=25.18, card_y=1460,
           card_label="Pelekat Lipas & Cicak", name="Pelekat Lipas & Cicak", tags="10 pieces · siap umpan",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
