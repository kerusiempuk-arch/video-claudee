# Soldering Iron Portable (USB, 3 tahap) (Drive 1Pr7VhtS1YYYIslvdZ_jGXzJSX4OHvbmd) — Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (6.82, 7.50),    # "okey"
    (9.00, 9.78),    # bunyi pendek (bukan perkataan) antara "bagi" dan "soldering"
    (16.86, 18.15),  # ulangan "... ada span dia"
    (31.00, 32.60),  # bunyi "kek/ha"
    (36.15, 38.60),  # "aa" + ulangan "panas paling rendah" (dah sebut "kurang panas")
    (44.72, 45.36),  # "aaa"
]
SRC_END = 52.25       # "kuning" habis 51.75; ruang supaya "-ning" tak dipudarkan di hujung render
TAIL = 0.45
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 38.54
CAPTION_Y = 900       # duduk, muka besar di atas
CAPTION_ACCENT = (255, 212, 59, 255)   # baju kelabu-biru: biru-ungu kurang jelas
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.80, W_(("Portable", 0.05, True), ("soldering iron", 0.58, True))),
    (2.56, W_(("Dah", 1.86, False), ("tak payah", 2.08, True))),
    (3.42, W_(("nak pakai", 2.56, False), ("wayar", 2.98, True))),
    (4.40, W_(("semua dah", 3.42, False),)),
    (5.64, W_(("Pakai ni", 4.42, False), ("sebatang", 5.18, True))),
    (6.50, W_(("macam ni", 5.66, False), ("saja", 6.18, False))),
    (8.02, W_(("Beli ni", 6.80, False), ("dia bagi", 7.42, False))),
    (9.46, W_(("soldering", 8.08, True), ("iron", 8.86, True))),
    (10.94, W_(("Dia punya", 9.50, False), ("muncung", 10.08, True))),
    (12.10, W_(("Lingkaran", 11.00, True), ("timah", 11.52, True))),
    (12.96, W_(("Dia punya", 12.20, False), ("span", 12.62, True))),
    (14.70, W_(("Dan dia bagi", 12.98, False), ("wayar", 13.72, True), ("kabel", 14.02, True))),
    (15.78, W_(("Senang", 14.86, True), ("untuk", 15.14, False), ("kita nak", 15.36, False))),
    (16.90, W_(("charge", 15.80, True), ("Type-C", 16.18, True))),
    (18.52, W_(("Dan dia bagi", 17.18, False), ("case", 17.86, True), ("macam ni", 18.02, False))),
    (19.90, W_(("kita nak simpan", 18.60, False), ("pun", 19.28, False), ("senang", 19.42, True))),
    (20.88, W_(("Dan macam", 19.94, False), ("biasa", 20.36, False))),
    (21.86, W_(("buku manual", 20.94, True), ("dia", 21.60, False))),
    (24.10, W_(("Dia ada", 21.90, False), ("3 tahap", 22.38, True), ("kepanasan", 23.02, True))),
    (25.70, W_(("Yang", 24.44, False), ("hijau", 24.96, True))),
    (27.08, W_(("yang low", 25.80, False), ("kurang panas", 26.36, True))),
    (28.18, W_(("Yang biru", 27.12, False), ("medium", 27.82, True))),
    (29.68, W_(("Yang merah", 28.28, False), ("paling panas", 29.00, True))),
    (31.40, W_(("Nak", 29.72, False), ("soldering iron", 30.34, False))),
    (32.10, W_(("lagi senang", 31.56, True),)),
    (33.28, W_(("lagi", 32.26, False), ("memudahkan", 32.50, True))),
    (34.70, W_(("tak berserabut", 33.30, True), ("dengan wayar", 33.98, False))),
    (35.98, W_(("Berminat", 34.72, False), ("dengan", 35.26, False))),
    (37.26, W_(("soldering iron", 36.00, True), ("ni", 36.86, False))),
    (37.68, W_(("dapatkan", 37.30, False), ("di", 37.56, False))),
    (38.54, W_(("beg", 37.70, True), ("kuning", 37.84, True))),
]
HOOK = dict(end=6.50, y=50, kicker="soldering iron", title="portable",
            options=[("Tak payah wayar", "01"), ("Sebatang saja", "02")], select_at=[2.08, 5.18])
SECTIONS = [  # (mula, tamat, label, "n / N", subtajuk)
    (6.80, 14.74, "kelebihan", "1 / 4", "lengkap satu set"),
    (14.86, 21.84, "kelebihan", "2 / 4", "senang charge & simpan"),
    (21.90, 29.68, "kelebihan", "3 / 4", "3 tahap kepanasan"),
    (29.72, 34.66, "kelebihan", "4 / 4", "kerja lagi senang"),
]
STICKERS = [  # muka kiri masa muncung → sticker kanan; lepas tu muka kanan → sticker kiri
    (10.08, 10.95, "muncung ✓", 720, 260, 2.0),
    (11.00, 14.7, "timah ✓", 50, 260, 2.0),
    (12.62, 14.7, "span ✓", 80, 340, -1.5),
    (13.72, 14.7, "kabel ✓", 50, 420, 1.5),
    (15.80, 21.8, "Type-C ✓", 50, 260, 2.0),
    (17.86, 21.8, "ada case ✓", 80, 340, -1.5),
    (20.94, 21.8, "manual ✓", 50, 420, 1.5),
    (24.96, 29.6, "hijau: low", 50, 260, 2.0),
    (27.30, 29.6, "biru: medium", 80, 340, -1.5),
    (28.50, 29.6, "merah: panas", 50, 420, 1.5),
    (31.56, 34.6, "lagi senang ✓", 640, 260, 2.0),
    (33.30, 34.6, "tak serabut ✓", 660, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=8.5, name="Soldering Iron Portable", lines=["Soldering Iron", "Portable"], points=["tak payah wayar", "3 tahap panas", "siap case"], text_up=-70),
    dict(at=1.5, name="Soldering Iron Portable", lines=["Soldering Iron", "Portable"], points=["charge Type-C", "3 tahap panas", "lengkap satu set"], text_up=-660),
]
CTA = dict(title="portable", title_at=34.72, title_y=200, card_at=34.9, card_y=1460,
           card_label="Soldering Iron", name="Soldering Iron Portable", tags="tanpa wayar · 3 tahap · case",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
