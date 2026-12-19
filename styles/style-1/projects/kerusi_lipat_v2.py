# Kerusi lipat Super Tribe v2 (Drive 1ePOSX7cmmLJNcXpl2p-a7xRjochtwCmc) — produk sama dgn kerusi_lipat.py
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.78),    # bunyi + "okey" sebelum "kerusi lipat"
    (5.30, 5.58),    # "okey"
    (2.87, 3.17),    # "ha"
    (7.88, 8.77),    # "okay" + "ha" sebelum "kanan"
    (14.30, 14.89),  # "okay" + "ha" sebelum "siap"
    (24.72, 26.23),  # "okay"
    (27.80, 28.00),  # bunyi pendek selepas "kaki dia"
    (35.02, 36.60),  # bunyi sebelum "nak bawa"
    (38.84, 41.22),  # "kereta ke, letak dalam" (ulang) -> "senang letak dalam | bonet kereta ke boleh"
]
SRC_END = 51.20        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 36.55
CAPTION_Y = 900       # duduk atas produk (kerusi) sebahagian besar video
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.14, W_(("Kerusi", 0.00, False), ("lipat", 0.48, True))),
    (2.80, W_(("Nak", 1.14, False), ("healing", 1.40, True), ("petang", 2.00, False))),
    (3.92, W_(("duduk", 2.80, False), ("macam ni", 3.18, False))),
    (4.90, W_(("Sangat", 3.92, False), ("selesa", 4.18, True))),
    (5.44, W_(("Kanan", 5.02, True),)),
    (6.82, W_(("kiri", 5.44, True), ("ada", 5.74, False), ("span", 6.06, True))),
    (7.66, W_(("Bahagian", 6.82, False), ("kepala", 6.94, True))),
    (8.40, W_(("bahagian", 7.66, False), ("belakang", 7.84, True))),
    (9.14, W_(("bahagian", 8.40, False), ("tempat", 8.56, True), ("duduk", 8.80, True))),
    (10.46, W_(("pun", 9.14, False), ("ada", 9.30, False), ("span", 9.62, True))),
    (11.16, W_(("Siap", 10.46, False), ("ada", 10.72, False), ("beg", 10.94, True))),
    (11.58, W_(("dia", 11.16, False), ("lagi", 11.42, False))),
    (12.26, W_(("kat", 11.58, False), ("tepi", 11.72, True), ("ni", 12.02, False))),
    (12.64, W_(("Nak", 12.26, False), ("letak", 12.38, False))),
    (13.58, W_(("telefon", 12.64, True), ("ke", 13.20, False))),
    (14.16, W_(("Nak", 13.58, False), ("letak", 13.76, False))),
    (15.40, W_(("apa-apa", 14.16, False), ("barang", 14.72, True), ("ke", 15.02, False))),
    (16.24, W_(("Sangat", 15.40, False), ("sesuai", 15.62, True))),
    (16.96, W_(("Dia punya", 16.24, False), ("kain", 16.64, True))),
    (17.82, W_(("pun", 16.96, False), ("tebal", 17.22, True))),
    (19.08, W_(("Susah", 17.82, False), ("nak", 18.18, False), ("koyak", 18.34, True))),
    (19.98, W_(("Bahagian", 19.08, False), ("kaki", 19.32, True), ("dia", 19.78, False))),
    (21.34, W_(("kanan", 19.98, False), ("dan", 20.68, False), ("kiri", 20.84, False))),
    (22.36, W_(("dia", 21.34, False), ("ada", 21.80, False), ("butang", 21.96, True))),
    (22.88, W_(("macam ni", 22.36, False),)),
    (23.24, W_(("Kita", 22.88, False), ("boleh", 23.06, False))),
    (23.94, W_(("nak", 23.24, False), ("adjust", 23.44, True))),
    (24.76, W_(("Kita", 23.94, False), ("nak", 24.18, False), ("duduk", 24.34, True))),
    (25.32, W_(("ataupun", 24.76, False), ("nak", 25.06, False))),
    (25.90, W_(("baring", 25.32, True),)),
    (26.76, W_(("Nak", 25.90, False), ("bawa", 26.00, True))),
    (27.04, W_(("senang", 26.76, True),)),
    (27.50, W_(("letak", 27.04, False), ("dalam", 27.28, False))),
    (28.76, W_(("bonet", 27.50, True), ("kereta", 27.84, True), ("ke", 28.30, False))),
    (29.40, W_(("boleh", 28.76, False),)),
    (30.28, W_(("Nak", 29.40, False), ("tutup", 29.66, True))),
    (30.88, W_(("nak", 30.28, False), ("buka", 30.40, True))),
    (31.48, W_(("senang", 30.88, True),)),
    (32.04, W_(("Jadinya", 31.48, False), ("dia", 31.82, False))),
    (32.90, W_(("lebih", 32.04, False), ("menjimatkan", 32.26, True))),
    (33.44, W_(("ruang", 32.90, True),)),
    (34.24, W_(("Berminat", 33.44, False), ("dengan", 33.86, False))),
    (35.80, W_(("kerusi", 34.24, False), ("lipat", 34.52, True), ("serbaguna", 34.92, True))),
    (36.55, W_(("dapatkan", 35.80, False), ("di beg", 36.06, True), ("kuning", 36.32, True))),
]
HOOK = dict(end=4.90, y=100, kicker="kerusi lipat paling", title="selesa",
            options=[("Healing petang", "01"), ("Sangat selesa", "02")], select_at=[1.40, 4.18])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (4.90, 19.08, "kelebihan", "1 / 3", "ada span & beg tepi"),
    (19.08, 25.90, "kelebihan", "2 / 3", "boleh duduk atau baring"),
    (25.90, 33.44, "kelebihan", "3 / 3", "senang bawa"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut) — seksyen 2 & 3 berdiri, muka kiri atas -> sticker ke kanan
    (6.06, 10.40, "span kanan & kiri ✓", 50, 260, 2.0),
    (6.94, 10.40, "kepala & belakang ✓", 80, 340, -1.5),
    (8.56, 10.40, "tempat duduk ✓", 110, 420, 1.5),
    (10.94, 15.35, "ada beg tepi ✓", 50, 260, 2.0),
    (12.64, 15.35, "letak telefon", 80, 340, -1.5),
    (14.72, 15.35, "letak barang", 110, 420, 1.5),
    (21.96, 25.85, "butang kanan & kiri", 620, 260, 2.0),
    (24.34, 25.85, "duduk ✓", 700, 340, -1.5),
    (25.32, 25.85, "baring ✓", 760, 420, 1.5),
    (27.50, 32.20, "masuk bonet kereta ✓", 600, 260, 2.0),
    (29.66, 32.20, "senang tutup & buka ✓", 580, 340, -1.5),
]
CIRCLES = []
PHOTOS = [  # gambar listing dari owner (asal penuh dalam kerusi_lipat_v2_assets/asal/)
    (0.30, 2.80, "kerusi_lipat_v2_assets/hijau.jpg", 680, 330, 320, 3.0),     # "Kerusi lipat"
    (10.94, 13.50, "kerusi_lipat_v2_assets/poket.jpg", 720, 280, 320, -2.5), # "siap ada beg dia lagi kat tepi"
    (21.96, 23.90, "kerusi_lipat_v2_assets/butang.jpg", 600, 1150, 400, 3.0),# "ada butang ... adjust"
    (29.40, 31.40, "kerusi_lipat_v2_assets/lipat.jpg", 560, 1150, 440, -2.5),# "nak tutup, nak buka, senang"
]
BIG_WORDS = [(17.22, 18.90, "tebal", True), (32.26, 33.40, "jimat", True)]
COVERS = [  # at = masa video ASAL
    dict(at=0.3, name="Kerusi Lipat Serbaguna", points=["Sangat selesa", "Boleh baring", "Senang bawa"]),
    dict(at=6.5, name="Kerusi Lipat Serbaguna", points=["Ada span", "Ada beg tepi", "Kain tebal"], text_up=-400),
]
CTA = dict(title="serbaguna", title_at=33.44, title_y=200, card_at=33.70, card_y=1460,
           card_label="Kerusi Lipat", name="Kerusi Lipat Serbaguna", tags="selesa · boleh baring · senang bawa",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
