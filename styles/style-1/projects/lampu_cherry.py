# Lampu Solar Cherry Blossom (Drive 1zgQKzULX56MQiZxrzO8nOC9Bs5h71CCB)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.74),   # "aaa"
    (5.30, 5.62),   # "aaa"
    (8.62, 8.88),   # "okay"
    (10.90, 11.46), # "aaa"
    (15.40, 15.98), # "okay"
    (18.30, 18.70), # "aaa"
    (20.50, 20.96), # "aaa"
    (23.50, 23.98), # "aaa"
    (26.90, 27.16), # "aaa"
    (29.30, 29.75), # "ha"
    (32.85, 33.45), # "okay"
    (36.06, 37.62), # "nak pacak, nak" — mula semula
    (41.00, 41.48), # "okay"
]
SRC_END = 49.6
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 30.20
CAPTION_Y = 740
CARD_Y = 1520
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.04, W_(("Ini", 0.00, False), ("lampu", 0.24, False), ("solar", 0.66, True))),
    (2.30, W_(("cherry", 1.04, True), ("blossom", 1.68, True))),
    (3.08, W_(("Aku", 2.30, False), ("nak", 2.44, False), ("pasang", 2.58, False))),
    (4.08, W_(("kat", 2.88, False), ("pagar", 3.08, True), ("rumah", 3.42, False))),
    (5.12, W_(("Petang", 4.08, False), ("tadi", 4.28, False), ("aku", 4.52, False))),
    (5.56, W_(("dah", 4.88, False), ("cas", 5.12, True))),
    (7.02, W_(("guna", 5.56, False), ("cahaya", 6.18, False), ("solar", 6.50, True))),
    (8.06, W_(("Kita", 7.02, False), ("tengok", 7.20, False), ("cahaya", 7.42, True))),
    (9.52, W_(("Tengok", 8.06, False), ("berwarna-warni", 8.40, True))),
    (10.28, W_(("Sangat", 9.52, False), ("cantik", 9.80, True))),
    (11.10, W_(("Kita", 10.28, False), ("tengok", 10.42, False), ("dia", 10.66, False))),
    (11.74, W_(("punya", 10.86, False), ("mod", 11.10, True), ("pula", 11.22, False))),
    (12.88, W_(("Berkelip", 11.74, False), ("perlahan", 12.20, True))),
    (14.08, W_(("Kelip", 12.88, False), ("lagi", 13.08, False), ("perlahan", 13.46, True))),
    (15.92, W_(("Menyala", 14.08, False), ("perlahan-lahan", 15.22, True))),
    (17.36, W_(("Ini", 15.92, False), ("berkelip", 16.22, False), ("laju", 16.80, True))),
    (19.16, W_(("Banyak", 17.68, False), ("sangat", 17.96, False), ("mod", 18.48, True))),
    (20.10, W_(("Ini", 19.16, False), ("dia", 19.60, False), ("punya", 19.90, False))),
    (20.92, W_(("pancang", 20.10, True))),
    (22.28, W_(("Cucuk", 21.02, False), ("ke", 21.34, False), ("tanah", 21.50, True))),
    (23.84, W_(("Selit", 22.46, False), ("kat", 22.72, False), ("pagar", 22.88, True))),
    (24.62, W_(("Berminat?", 23.84, False))),
    (26.44, W_(("Lampu", 24.62, False), ("cherry", 25.26, True), ("blossom", 25.62, True))),
    (27.64, W_(("atau", 26.44, False), ("lampu", 26.70, False), ("kelip-kelip", 27.10, True))),
    (29.06, W_(("guna", 27.64, False), ("cahaya", 28.08, False), ("solar", 28.38, True))),
    (30.20, W_(("Dapatkan", 29.06, False), ("di", 29.52, False), ("beg kuning", 29.62, True))),
]
HOOK = dict(end=7.0, y=100, kicker="lampu solar", title="cantik",
            options=[("Pagar rumah", "01"), ("Cas solar", "02")], select_at=[3.08, 5.12])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (7.02, 11.10, "kelebihan", "1 / 3", "cahaya berwarna-warni"),
    (11.10, 19.16, "kelebihan", "2 / 3", "banyak mod kelip"),
    (19.16, 23.80, "kelebihan", "3 / 3", "ada pancang"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.40, 11.0, "berwarna-warni", 50, 250, 2.0),
    (9.80, 11.0, "sangat cantik ✓", 80, 320, -1.5),
    (11.74, 17.4, "kelip perlahan", 50, 260, 2.0),
    (14.08, 17.4, "menyala perlahan", 80, 340, -1.5),
    (16.22, 17.4, "kelip laju ✓", 110, 420, 1.5),
    (21.02, 23.7, "cucuk tanah ✓", 50, 250, 2.0),
    (22.46, 23.7, "selit pagar ✓", 80, 320, -1.5),
]
CIRCLES = []
COVERS = [  # at = masa video ASAL
    dict(at=48.2, name="Lampu Solar Cherry Blossom", points=["cas solar", "banyak mod", "ada pancang"]),
    dict(at=13.0, name="Lampu Solar Cherry Blossom", points=["berwarna-warni", "kelip perlahan / laju", "cucuk tanah / pagar"]),
]
BIG_WORDS = [(17.68, 19.10, "banyak", True)]
CTA = dict(title="cantik", title_at=23.84, title_y=230, card_at=24.0, card_y=1460,
           card_label="Lampu Solar", name="Lampu Solar Cherry Blossom", tags="cas solar · banyak mod · ada pancang",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
