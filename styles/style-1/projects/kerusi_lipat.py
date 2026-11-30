# Kerusi lipat Super Tribe (Drive 1Os9GZXcvryeZVS1H9CDQvAHwoEqRQUaY)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (14.45, 15.30),  # "okey"
    (23.11, 28.62),  # "just kita buat, kita tarik macam ni, kita wrap" + ulangan "nak simpan pun senang" (owner: buang 16–19s)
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
END = 34.44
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
    (16.27, W_(("Nak simpan", 14.86, False), ("pun", 15.44, False), ("senang", 15.66, True))),
    (17.03, W_(("just", 16.27, False), ("kita", 16.51, False), ("buat", 16.85, False))),
    (18.05, W_(("macam ni", 17.03, False), ("saja", 17.45, True))),
    (18.95, W_(("Kat", 18.15, False), ("bawah", 18.29, False), ("ni", 18.61, False))),
    (19.79, W_(("kanan", 18.97, True), ("dan", 19.17, False), ("kiri", 19.29, True))),
    (20.65, W_(("dia", 19.79, False), ("ada", 19.93, False), ("button", 20.07, True))),
    (21.69, W_(("untuk", 20.65, False), ("kita", 21.09, False), ("nak", 21.49, False))),
    (22.81, W_(("laraskan", 21.69, True), ("dia punya", 22.43, False))),
    (24.03, W_(("level", 22.81, False), ("ketinggian", 23.21, True))),
    (24.73, W_(("Saya", 24.03, False), ("buat", 24.37, False))),
    (25.67, W_(("yang", 24.55, False), ("bawah", 24.73, True), ("sekali", 25.11, False))),
    (26.97, W_(("jadinya", 25.67, False), ("sesuai", 26.29, True))),
    (28.23, W_(("dengan", 26.97, False), ("keadaan", 27.55, False))),
    (29.13, W_(("saya", 28.23, False), ("duduk", 28.77, True))),
    (30.49, W_(("Sangat", 29.13, False), ("kuat", 29.47, True))),
    (31.71, W_(("Berminat", 30.49, False), ("dengan", 31.01, False))),
    (33.05, W_(("kerusi", 31.31, False), ("lipat", 31.71, True), ("serbaguna", 32.21, True))),
    (34.44, W_(("dapatkan", 33.05, False), ("di beg", 33.45, True), ("kuning", 33.69, True))),
]
HOOK = dict(end=6.30, y=100, kicker="kerusi lipat", title="serbaguna",
            options=[("Kemping", "01"), ("Memancing", "02"), ("Rumah", "03")], select_at=[2.82, 3.72, 5.30])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.30, 14.80, "kelebihan", "1 / 3", "sangat selesa"),
    (14.80, 18.05, "kelebihan", "2 / 3", "senang simpan"),
    (18.05, 29.05, "kelebihan", "3 / 3", "boleh laras ketinggian"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.60, 9.75, "ada pocket ✓", 50, 250, 2.0),
    (10.72, 14.70, "ada span ✓", 50, 260, 2.0),
    (11.34, 14.70, "kepala & belakang", 80, 340, -1.5),
    (13.24, 14.70, "tempat duduk & tepi", 110, 420, 1.5),
    (16.85, 17.95, "buat macam ni saja ✓", 50, 250, 2.0),
    (20.07, 28.95, "button kanan & kiri", 50, 250, 2.0),
    (21.69, 28.95, "laras ketinggian", 80, 320, -1.5),
    (26.29, 28.95, "sesuai cara duduk ✓", 110, 390, 1.5),
]
CIRCLES = []
BIG_WORDS = [(29.47, 30.45, "kuat", True)]
COVERS = [  # at = masa video ASAL
    dict(at=4.5, name="Kerusi Lipat Serbaguna", points=["Sangat selesa", "Senang simpan", "Boleh laras"]),
    dict(at=18.2, name="Kerusi Lipat Serbaguna", points=["Ada span", "Sangat kuat", "Serbaguna"]),
]
CTA = dict(title="serbaguna", title_at=30.49, title_y=230, card_at=30.75, card_y=1180,
           card_label="Kerusi Lipat", name="Kerusi Lipat Serbaguna", tags="selesa · senang simpan · boleh laras",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
