# Kerusi lipat Super Tribe (Drive 1Os9GZXcvryeZVS1H9CDQvAHwoEqRQUaY)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (14.45, 15.30),  # "okey"
    (25.80, 28.52),  # ulangan "nak simpan pun senang"
    (30.90, 41.62),  # cubaan pertama "di bawah ni ... button" (ulang, tak habis)
    (50.24, 52.15),  # "ok, nah yang aku ni," (mula semula ayat)
    (11.42, 11.66),  # bunyi pendek sebelum "kerusi ni"
    (30.34, 30.60),  # bunyi pendek selepas "saja"
    (19.96, 20.26),  # bunyi pendek selepas "tepi"
]
SRC_END = 64.6
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 37.09
CAPTION_Y = 900       # duduk, muka rendah
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.94, W_(("Kerusi", 0.00, False), ("ni", 0.40, False))),
    (1.96, W_(("bukan", 0.94, False), ("setakat", 1.38, False))),
    (2.82, W_(("nak guna", 1.74, False), ("untuk", 2.26, False), ("pergi", 2.62, False))),
    (3.52, W_(("kemping", 2.82, True), ("ke", 3.30, False))),
    (4.62, W_(("pergi", 3.52, False), ("memancing", 3.72, True), ("ke", 4.32, False))),
    (5.54, W_(("guna", 4.66, False), ("kat", 5.12, False), ("rumah", 5.30, True))),
    (6.30, W_(("pun", 5.54, False), ("boleh", 5.78, False))),
    (7.34, W_(("Sangat", 6.74, False), ("selesa", 6.90, True))),
    (8.20, W_(("kerusi", 7.34, False), ("ni", 7.70, False))),
    (9.70, W_(("Dia", 8.38, False), ("ada", 8.48, False), ("pocket", 8.60, True))),
    (10.72, W_(("Kerusi", 9.82, False), ("ni", 10.16, False), ("ada", 10.56, False))),
    (11.34, W_(("span", 10.72, True), ("bahagian", 11.06, False))),
    (12.16, W_(("kepala", 11.34, True))),
    (13.06, W_(("bahagian", 12.16, False), ("belakang", 12.30, True))),
    (14.02, W_(("tempat", 13.24, False), ("duduk", 13.50, True))),
    (14.80, W_(("bahagian", 14.02, False), ("tepi", 14.26, True))),
    (16.30, W_(("Nak simpan", 14.86, False), ("pun", 15.44, False), ("senang", 15.66, True))),
    (17.06, W_(("Just", 16.32, False), ("kita", 16.42, False), ("buat", 16.80, False))),
    (18.50, W_(("kita", 17.06, False), ("tarik", 17.32, True), ("macam ni", 17.98, False))),
    (18.92, W_(("kita", 18.54, False), ("wrap", 18.72, True))),
    (19.68, W_(("just", 18.92, False), ("kita", 19.16, False), ("buat", 19.50, False))),
    (20.70, W_(("macam ni", 19.68, False), ("saja", 20.10, True))),
    (21.60, W_(("Kat", 20.80, False), ("bawah", 20.94, False), ("ni", 21.26, False))),
    (22.44, W_(("kanan", 21.62, True), ("dan", 21.82, False), ("kiri", 21.94, True))),
    (23.30, W_(("dia", 22.44, False), ("ada", 22.58, False), ("button", 22.72, True))),
    (24.34, W_(("untuk", 23.30, False), ("kita", 23.74, False), ("nak", 24.14, False))),
    (25.46, W_(("laraskan", 24.34, True), ("dia punya", 25.08, False))),
    (26.68, W_(("level", 25.46, False), ("ketinggian", 25.86, True))),
    (27.38, W_(("Saya", 26.68, False), ("buat", 27.02, False))),
    (28.32, W_(("yang", 27.20, False), ("bawah", 27.38, True), ("sekali", 27.76, False))),
    (29.62, W_(("jadinya", 28.32, False), ("sesuai", 28.94, True))),
    (30.88, W_(("dengan", 29.62, False), ("keadaan", 30.20, False))),
    (31.78, W_(("saya", 30.88, False), ("duduk", 31.42, True))),
    (33.14, W_(("Sangat", 31.78, False), ("kuat", 32.12, True))),
    (34.36, W_(("Berminat", 33.14, False), ("dengan", 33.66, False))),
    (35.70, W_(("kerusi", 33.96, False), ("lipat", 34.36, True), ("serbaguna", 34.86, True))),
    (37.09, W_(("dapatkan", 35.70, False), ("di beg", 36.10, True), ("kuning", 36.34, True))),
]
HOOK = dict(end=6.30, y=100, kicker="kerusi lipat", title="serbaguna",
            options=[("Kemping", "01"), ("Memancing", "02"), ("Rumah", "03")], select_at=[2.82, 3.72, 5.30])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.30, 14.80, "kelebihan", "1 / 3", "sangat selesa"),
    (14.80, 20.70, "kelebihan", "2 / 3", "senang simpan"),
    (20.70, 31.70, "kelebihan", "3 / 3", "boleh laras ketinggian"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.60, 9.75, "ada pocket ✓", 50, 250, 2.0),
    (10.72, 14.70, "ada span ✓", 50, 260, 2.0),
    (11.34, 14.70, "kepala & belakang", 80, 340, -1.5),
    (13.24, 14.70, "tempat duduk & tepi", 110, 420, 1.5),
    (17.32, 20.60, "tarik", 50, 250, 2.0),
    (18.72, 20.60, "wrap", 80, 320, -1.5),
    (20.10, 20.60, "siap ✓", 110, 390, 1.5),
    (22.72, 31.60, "button kanan & kiri", 50, 250, 2.0),
    (24.34, 31.60, "laras ketinggian", 80, 320, -1.5),
    (28.94, 31.60, "sesuai cara duduk ✓", 110, 390, 1.5),
]
CIRCLES = []
BIG_WORDS = [(32.12, 33.10, "kuat", True)]
COVERS = []
CTA = dict(title="serbaguna", title_at=33.14, title_y=230, card_at=33.40, card_y=1180,
           card_label="Kerusi Lipat", name="Kerusi Lipat Serbaguna", tags="selesa · senang simpan · boleh laras",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
