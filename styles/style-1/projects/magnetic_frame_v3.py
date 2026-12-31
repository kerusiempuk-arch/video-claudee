# Frame magnetik (Drive 12nIRLw3-olg_f1aRnbHWHQ0Awb0pjUHa) – video ke-3
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.98, 6.36),    # 'okay' selepas 'lukisan'
    (16.90, 17.32),  # 'okay' selepas 'semua boleh'
    (18.35, 19.47),  # bunyi + 'aa' sebelum 'Kalau'
    # 22.43 = suku kata '-ka' dalam 'buka', BUKAN 'okay' – kekalkan
    (23.10, 26.42),  # 'kita buka ni, dan kita tukar saja' take pertama
    (28.72, 29.55),  # 'okay'
]
SRC_END = 36.90
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 27.30
CAPTION_Y = 940    # dagu turun sampai y ~780; tajuk hook di atas baju (y 640)
CAPTION_ACCENT = (255, 212, 59, 255)   # baju biru muda
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.05}   # muka gelap depan dinding cerah
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.54, W_(("Frame", 0.00, False), ("magnetik", 0.82, True))),
    (2.42, W_(("yang", 1.54, False), ("aku", 1.98, False), ("ni", 2.16, False))),
    (3.46, W_(("saiz", 2.42, False), ("A3", 2.72, True))),
    (4.32, W_(("Yang", 3.50, False), ("aku", 3.76, False), ("letak", 3.96, False))),
    (5.52, W_(("poster", 4.32, True), ("lukisan", 4.72, True))),
    (6.96, W_(("Ini", 5.62, False), ("gambar", 6.20, True))),
    (7.54, W_(("macam-macam", 6.98, True))),
    (8.52, W_(("kita", 7.54, False), ("boleh", 7.72, False), ("letak", 7.94, False))),
    (9.48, W_(("Ataupun", 8.62, False), ("nak", 8.90, False), ("letak", 9.10, False))),
    (11.10, W_(("gambar", 9.50, False), ("keluarga", 10.00, True), ("ke", 10.68, False))),
    (12.70, W_(("gambar", 11.36, False), ("peribadi", 11.84, True), ("ke", 12.44, False))),
    (13.62, W_(("yang", 12.76, False), ("personal", 12.88, True), ("ke", 13.22, False))),
    (14.36, W_(("semua", 13.74, True), ("boleh", 13.86, True))),
    (15.36, W_(("Dia", 14.38, False), ("bermagnet", 14.58, True))),
    (15.92, W_(("Kalau", 15.38, False), ("kita", 15.56, False))),
    (17.10, W_(("nak tukar", 15.92, True), ("dalam", 16.30, False), ("ni", 16.64, False))),
    (17.76, W_(("senang", 17.20, True), ("saja", 17.56, False))),
    (18.68, W_(("kita", 17.76, False), ("buka", 18.02, True))),
    (19.50, W_(("Kita", 18.72, False), ("buka", 18.82, True), ("ni", 19.18, False))),
    (20.74, W_(("dan kita", 19.56, False), ("tukar", 19.86, True), ("saja", 20.34, False))),
    (21.80, W_(("Lekat", 20.82, True), ("kat", 21.06, False), ("dinding", 21.24, True))),
    (22.54, W_(("lekat", 21.86, True), ("kat", 21.98, False), ("mana-mana", 22.16, True))),
    (23.76, W_(("tempat", 22.56, False), ("yang", 22.88, False), ("sesuai", 23.04, True))),
    (24.68, W_(("Berminat", 23.86, False), ("dengan", 24.30, False))),
    (26.24, W_(("frame", 24.70, False), ("magnetik", 25.34, True), ("ni", 25.90, False))),
    (27.30, W_(("klik", 26.28, False), ("beg kuning", 26.45, True))),
]
HOOK = dict(end=5.55, y=640, title_color=(255, 255, 255), kicker="frame magnetik saiz", title="A3",   # muka tinggi -> tajuk atas baju
            options=[("Saiz A3", "01"), ("Poster lukisan", "02")], select_at=[2.42, 4.32])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (5.55, 14.36, "kelebihan", "1 / 3", "macam-macam boleh letak"),
    (14.36, 20.76, "kelebihan", "2 / 3", "senang tukar"),
    (20.76, 23.80, "kelebihan", "3 / 3", "lekat mana-mana"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (10.00, 14.30, "keluarga ✓", 700, 260, 2.0),
    (11.84, 14.30, "peribadi ✓", 740, 340, -1.5),
    (13.74, 14.30, "semua boleh ✓", 660, 420, 1.5),
    (14.58, 20.70, "bermagnet ✓", 680, 260, 2.0),
    (17.20, 20.70, "senang buka ✓", 660, 340, -1.5),
    (19.86, 20.70, "tukar saja ✓", 700, 420, 1.5),
    (21.24, 23.75, "dinding ✓", 700, 260, 2.0),
    (22.16, 23.75, "mana-mana ✓", 680, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=35.95, name="Frame Magnetik", points=["Saiz A3", "Bermagnet", "Senang tukar"], text_up=10),   # pandang kamera, teks di dada
    dict(at=29.75, name="Frame Magnetik", points=["Poster lukisan", "Gambar keluarga", "Lekat dinding"], text_up=-600),  # close-up, teks bawah produk
]
CTA = dict(title="sesuai", title_at=23.86, title_y=200, card_at=24.70, card_y=1460,
           card_label="Frame Magnetik", name="Frame Magnetik A3", tags="saiz A3 · bermagnet · senang tukar",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
