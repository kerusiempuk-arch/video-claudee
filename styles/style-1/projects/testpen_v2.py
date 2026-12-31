# Test pen tanpa sentuh dawai (Drive 1qkWcJHzmdeVcNFlr5Q86Rs0Jim6j-Fv6) — produk sama dgn testpen.py, video lain. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan – masa ikut video ASAL
REMOVE = [
    (0.0, 0.92),      # senyap sebelum "Alat"
    (10.48, 14.45),   # take pertama "Aku sentuh kat sini pula" + kamera bergerak ke soket
]
SRC_END = 38.05       # "kuning" habis ~37.60
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 27.73
CAPTION_Y = 1160      # test pen + lampu dia di y 330–1100 hampir sepanjang video
CARD_Y = 1450
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju biru muda + dinding hijau
BRIGHTEN = {"exposure": 0.2, "shadows": 0.3, "blacks": 0.05}   # muka + tangan gelap depan dinding kuning-hijau

CAPTIONS = [
    (0.88, [("Alat", 0.03, False), ("pengujian", 0.38, True)]),
    (1.42, [("elektrik.", 0.90, True)]),
    (1.92, [("Tengok,", 1.44, False)]),
    (3.00, [("aku", 1.96, False), ("sentuh", 2.12, True), ("dawai.", 2.50, True)]),
    (4.02, [("Aku", 3.08, False), ("menggunakan", 3.30, False)]),
    (5.34, [("dua", 4.04, True), ("batang", 4.32, True), ("ini.", 5.00, False)]),
    (5.82, [("Menyala.", 5.38, True)]),
    (7.10, [("Kalau", 5.90, False), ("test pen", 6.14, False), ("biasa,", 6.48, True)]),
    (8.10, [("dia kena", 7.18, False), ("sentuh", 7.46, True), ("dawai,", 7.78, True)]),
    (8.82, [("baru", 8.12, False), ("menyala.", 8.28, False)]),
    (9.46, [("Aku", 8.90, False), ("sentuh", 9.12, True)]),
    (10.26, [("kat", 9.48, False), ("sini", 9.64, False), ("pula.", 9.90, False)]),
    (11.24, [("Dia", 10.50, False), ("menyala.", 10.74, True)]),
    (11.52, [("Tengok.", 11.26, False)]),
    (13.02, [("Bermakna", 11.60, False), ("dalam", 12.36, False), ("ini", 12.68, False)]),
    (14.12, [("ada", 13.04, False), ("arus", 13.36, True), ("elektrik.", 13.62, True)]),
    (14.76, [("Jadinya,", 14.16, False)]),
    (16.00, [("tanpa", 14.78, True), ("sentuh", 15.18, True), ("dawai.", 15.52, True)]),
    (16.88, [("Lebih", 16.14, False), ("selamat.", 16.46, True)]),
    (18.26, [("Nak kesan", 17.10, False), ("wayar", 17.62, True), ("putus", 17.94, True)]),
    (18.96, [("pun", 18.28, False), ("boleh.", 18.46, True)]),
    (20.00, [("Kita", 19.02, False), ("letak", 19.38, False), ("kat", 19.82, False)]),
    (20.72, [("bahagian", 20.02, False), ("wayar.", 20.28, True)]),
    (21.76, [("Kita", 20.74, False), ("buat", 20.90, False), ("gerak-gerak.", 21.14, True)]),
    (22.38, [("Tiba-tiba", 21.78, False)]),
    (23.56, [("wayar", 22.42, False), ("tak menyala,", 22.72, True)]),
    (24.18, [("bermakna", 23.60, False)]),
    (25.20, [("wayar", 24.20, False), ("tu", 24.54, False), ("putus.", 24.70, True)]),
    (26.00, [("Berminat", 25.24, False), ("dengan", 25.68, False)]),
    (26.64, [("test pen", 26.04, True), ("ni,", 26.50, False)]),
    (27.73, [("klik", 26.68, False), ("beg", 26.92, True), ("kuning", 27.06, True)]),
]
HOOK = dict(end=5.84, y=50,   # kepala tinggi 1.3 s pertama
            kicker="alat pengujian", title="elektrik",
            options=[("Guna dua batang", "01"), ("Menyala", "02")], select_at=[3.30, 5.38])
SECTIONS = [
    (5.84, 8.84, "kelebihan", "1 / 3", "berbanding test pen biasa"),
    (8.84, 16.90, "kelebihan", "2 / 3", "tanpa sentuh dawai"),
    (16.90, 25.20, "kelebihan", "3 / 3", "kesan wayar putus"),
]
STICKERS = [
    (6.14, 8.80, "test pen biasa:", 60, 260, -2.0),
    (7.46, 8.80, "kena sentuh dawai ✗", 80, 340, 1.5),
    (10.74, 14.10, "menyala ✓", 60, 260, -2.0),
    (13.04, 14.10, "ada arus elektrik ✓", 80, 340, 1.5),
    (14.78, 16.84, "tanpa sentuh dawai ✓", 60, 260, -2.0),
    (16.14, 16.84, "lebih selamat ✓", 80, 340, 1.5),
    (17.32, 20.66, "kesan wayar putus ✓", 60, 260, -2.0),
    (23.60, 25.10, "tak menyala = putus", 60, 260, -2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=36.3, name="Test Pen", points=["Tanpa sentuh dawai", "Lebih selamat", "Kesan wayar putus"], text_up=-560),
    dict(at=3.6, name="Test Pen", points=["Menyala", "Tanpa sentuh dawai", "Kesan wayar putus"], text_up=-580),
]
CTA = dict(title="selamat",
           title_at=26.25, title_y=960, card_at=25.70, card_y=1460,
           card_label="Test Pen", name="Test Pen", tags="uji elektrik · selamat · wayar putus",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
