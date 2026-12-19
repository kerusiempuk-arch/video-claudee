# Fail A4 berzip (Drive 1FAPigl2qE2j1CljCvDK21gwzWU33XRc2) — salin dari _template.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.18),    # senyap awal
    (1.72, 2.48),    # "aa, zip" (ulang "berzip")
    (11.86, 13.10),  # "okay? haa"
    (19.70, 20.08),  # "zip/sip" pendek sebelum "nampak"
]
SRC_END = 24.68       # selepas "ni" (dapatkan di belakang ni)
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 20.38
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = None   # YAVG 121 — cukup terang, tak perlu dicerahkan

CAPTIONS = [
    (1.06, [("Fail", 0.12, False), ("A4", 0.37, True)]),
    (1.74, [("berzip", 1.07, True)]),
    (2.80, [("Senang", 1.76, False), ("nak", 2.02, False), ("buka", 2.22, True)]),
    (3.72, [("Senang", 2.82, False), ("nak", 3.02, False), ("tutup", 3.22, True)]),
    (4.36, [("Dia", 3.74, False), ("ada", 3.84, False), ("tali", 4.00, True)]),
    (5.10, [("macam", 4.36, False), ("ni", 4.62, False)]),
    (6.08, [("Hujan", 5.10, True), ("ke", 5.68, False)]),
    (6.84, [("terjatuh", 6.10, True), ("ke", 6.72, False)]),
    (7.86, [("kena", 6.84, False), ("air", 7.14, True), ("ke", 7.44, False)]),
    (8.74, [("barang", 7.86, False), ("dalam", 8.20, False)]),
    (9.40, [("dia", 8.76, False), ("selamat", 8.88, True)]),
    (10.12, [("tak", 9.42, False), ("basah", 9.50, True)]),
    (11.02, [("Untuk", 10.13, False), ("bagi", 10.58, False), ("ke", 10.88, False)]),
    (11.56, [("anak-anak", 11.02, True)]),
    (12.68, [("letak", 11.56, False), ("nota", 11.94, True), ("ke", 12.36, False)]),
    (14.12, [("letak", 12.70, False), ("buku", 12.94, True), ("latihan", 13.18, True)]),
    (15.20, [("pergi", 14.14, False), ("tuisyen", 14.32, True), ("ke", 14.80, False)]),
    (16.12, [("sangat", 15.22, False), ("sesuai", 15.40, True)]),
    (17.50, [("Nampak", 16.15, False), ("simpel", 16.34, True), ("saja", 16.82, False)]),
    (18.16, [("Dengan", 17.52, False), ("harga", 17.70, False), ("yang", 18.08, False)]),
    (19.00, [("sangat", 18.18, False), ("berbaloi", 18.46, True)]),
    (19.64, [("macam", 19.00, False), ("ni", 19.30, False)]),
    (20.38, [("dapatkan", 19.66, False), ("di beg", 19.92, True), ("kuning", 20.02, True)]),
]
HOOK = dict(end=3.72, y=100, kicker="fail A4", title="berzip",
            options=[("Senang buka", "01"), ("Senang tutup", "02")], select_at=[1.76, 2.82])
SECTIONS = [
    (3.72, 10.12, "kelebihan", "1 / 2", "barang selamat"),
    (10.12, 17.50, "kelebihan", "2 / 2", "sesuai untuk anak-anak"),
]
STICKERS = [  # muka di kiri/tengah atas -> sticker di kanan (ninjago_kapal.py)
    (4.00, 10.10, "ada tali ✓", 700, 260, 2.0),
    (8.88, 10.10, "selamat ✓", 720, 340, -1.5),
    (9.50, 10.10, "tak basah ✓", 740, 420, 1.5),
    (11.94, 15.20, "nota ✓", 50, 260, 2.0),
    (12.94, 15.20, "buku latihan ✓", 80, 340, -1.5),
    (14.32, 15.20, "tuisyen ✓", 110, 420, 1.5),
    (16.34, 17.48, "simpel ✓", 700, 260, 2.0),
]
CIRCLES = []
COVERS = [  # produk dipegang di paras perut -> teks naik ke dada (text_up=260)
    dict(at=1.0, name="Fail A4 Berzip", points=["Ada tali", "Tak basah", "Senang buka"], text_up=260),
    dict(at=10.8, name="Fail A4 Berzip", points=["Barang selamat", "Tak basah", "Simpel"], text_up=260),
]
PHOTOS = []
BIG_WORDS = []
YELLOW = (255, 200, 40, 255)
# muka tinggi + produk dipegang rendah -> title_y=840, card_y=1460 (magnetic_frame.py)
CTA = dict(title="berbaloi", title_at=17.52, title_y=840, card_at=17.8, card_y=1460,
           card_label="Fail A4 Berzip", name="Fail A4 Berzip", tags="ada tali · tak basah · simpel",
           button="Tekan beg kuning ↓", button_color=YELLOW, button_text_color=(22, 22, 26, 255))
