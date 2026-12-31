# Soldering Iron Portable (USB, 3 tahap) (Drive 1ysDOpqu1qsWREMrnnwAWrh24X8bo7I2T) — Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.42),    # bunyi sebelum ayat pertama
    (2.14, 2.46),    # "nah" sebelum "dah tak pakai"
    (6.50, 8.66),    # "okey" x2
    (20.60, 21.06),  # "nah" sebelum "dan sekali"
    (23.22, 23.60),  # "aa" melekat pada "nak simpan"
    (37.06, 39.84),  # "okey" + "haa" melekat pada "nak buat kerja"
]
SRC_END = 47.88
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 35.14
CAPTION_Y = 900       # duduk di meja, muka di atas
CAPTION_ACCENT = (255, 212, 59, 255)   # baju kelabu-biru
CAPTION_Y_RANGES = [(28.90, 35.14, 1010)]   # muka turun rendah di hujung (dagu ~930)
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.68, W_(("Portable", 0.05, True), ("soldering iron", 0.70, True))),
    (2.38, W_(("dah", 1.72, False), ("tak pakai", 1.90, True))),
    (3.14, W_(("wire", 2.38, True), ("dah", 2.78, False))),
    (4.30, W_(("Jadinya", 3.18, False), ("nak buat", 3.50, False), ("kerja", 3.90, False))),
    (5.72, W_(("tak berserabut", 4.38, True), ("dengan", 4.98, False), ("wire", 5.24, True))),
    (6.70, W_(("Batang", 5.98, True), ("dia", 6.50, False))),
    (7.62, W_(("pemegang", 6.72, True), ("dia", 7.24, False))),
    (8.75, W_(("Ini", 7.72, False), ("muncung", 7.86, True), ("dia", 8.38, False))),
    (9.98, W_(("Ini", 8.84, False), ("lingkaran", 9.06, True), ("timah", 9.56, True))),
    (11.05, W_(("kabel", 10.00, True), ("pengecas", 10.26, True))),
    (11.66, W_(("stand", 11.10, True),)),
    (12.52, W_(("Dan juga", 11.70, False), ("tempat", 12.02, False), ("kita", 12.28, False))),
    (13.44, W_(("nak", 12.54, False), ("cuci", 12.90, True))),
    (14.70, W_(("dia punya", 13.44, False), ("muncung", 13.68, True), ("dia", 14.24, False))),
    (15.62, W_(("Dan", 14.74, False), ("sekali", 14.98, False), ("dengan", 15.44, False))),
    (16.90, W_(("kotak", 15.66, True), ("dia bagi", 16.12, False))),
    (17.90, W_(("Nak", 17.00, False), ("simpan", 17.26, False))),
    (18.62, W_(("lebih", 17.96, False), ("kemas", 18.14, True))),
    (19.60, W_(("lebih", 18.66, False), ("tersusun", 18.88, True))),
    (20.70, W_(("Dia ada", 19.66, False), ("3 tahap", 20.08, True))),
    (21.62, W_(("kepanasan", 20.74, True),)),
    (22.52, W_(("Yang", 21.70, False), ("hijau", 22.00, True))),
    (23.18, W_(("yang", 22.56, False), ("low", 22.88, True))),
    (24.00, W_(("Yang", 23.22, False), ("biru", 23.48, True))),
    (24.62, W_(("medium", 24.02, True),)),
    (25.92, W_(("Yang", 24.66, False), ("merah", 25.36, True))),
    (26.62, W_(("yang", 25.96, False), ("hard", 26.24, True))),
    (27.44, W_(("paling", 26.66, True), ("panas", 26.96, True))),
    (28.08, W_(("Nak buat", 27.46, False), ("kerja", 27.84, False))),
    (28.92, W_(("lagi", 28.10, False), ("senang", 28.34, True))),
    (30.00, W_(("lagi", 28.96, False), ("memudahkan", 29.12, True))),
    (30.58, W_(("Harga", 30.02, False), ("pun", 30.42, False))),
    (31.32, W_(("sangat", 30.60, True), ("murah", 30.88, True))),
    (32.10, W_(("Berminat", 31.34, False), ("dengan", 31.82, False))),
    (33.86, W_(("portable", 32.14, True), ("soldering iron", 32.72, True), ("ni", 33.52, False))),
    (34.28, W_(("dapatkan", 33.88, False), ("di", 34.18, False))),
    (35.14, W_(("beg", 34.30, True), ("kuning", 34.42, True))),
]
HOOK = dict(end=5.80, y=60, kicker="soldering iron", title="portable",
            options=[("Tak pakai wire", "01"), ("Tak berserabut", "02")], select_at=[1.90, 4.38])
SECTIONS = [  # (mula, tamat, label, "n / N", subtajuk)
    (5.98, 14.68, "kelebihan", "1 / 4", "lengkap satu set"),
    (14.74, 19.60, "kelebihan", "2 / 4", "simpan kemas dalam kotak"),
    (19.66, 27.40, "kelebihan", "3 / 4", "3 tahap kepanasan"),
    (27.46, 30.50, "kelebihan", "4 / 4", "kerja lagi senang"),
]
STICKERS = [  # muka kiri -> sticker kanan; muka kanan (timah/kabel/stand) -> sticker kiri
    (6.72, 8.45, "pemegang ✓", 640, 260, 2.0),
    (7.86, 8.45, "muncung ✓", 680, 340, -1.5),
    (9.56, 12.5, "timah ✓", 50, 260, 2.0),
    (10.26, 12.5, "kabel ✓", 80, 340, -1.5),
    (11.10, 12.5, "stand ✓", 50, 420, 1.5),
    (12.95, 14.65, "tempat cuci ✓", 660, 260, 2.0),
    (15.66, 19.5, "ada kotak ✓", 750, 260, 2.0),
    (18.14, 19.5, "kemas ✓", 780, 340, -1.5),
    (18.88, 19.5, "tersusun ✓", 760, 420, 1.5),
    (22.00, 27.35, "hijau: low", 765, 260, 2.0),
    (23.48, 27.35, "biru: medium", 750, 340, -1.5),
    (25.36, 27.35, "merah: hard", 765, 420, 1.5),
    (28.34, 30.45, "lagi senang ✓", 660, 260, 2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=46.0, name="Soldering Iron Portable", lines=["Soldering Iron", "Portable"], points=["tak pakai wire", "3 tahap panas", "ada kotak"], text_up=-560),
    dict(at=22.3, name="Soldering Iron Portable", lines=["Soldering Iron", "Portable"], points=["lengkap satu set", "3 tahap panas", "ada kotak"], text_up=300),
]
CTA = dict(title="murah", title_at=30.60, title_y=200, card_at=31.40, card_y=1460,
           card_label="Soldering Iron", name="Soldering Iron Portable", tags="tanpa wire · 3 tahap · ada kotak",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
