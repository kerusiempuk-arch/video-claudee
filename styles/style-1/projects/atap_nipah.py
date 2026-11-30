# Atap Nipah (Drive 1VuYT5zPPaSxim2K_1-gX82Jv2yTEsITL)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.38),   # "aa" sebelum "atap nipah"
    (3.22, 3.48),   # "aa" sebelum "sangat cantik"
    (15.00, 15.50), # "okay, aa" selepas "0.5 meter"
    (12.80, 13.60), # sebutan pertama "kosong poin lima" (ulang)
]
SRC_END = 27.9
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka)

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 24.34
CAPTION_Y = 680       # atas, paras dada
CARD_Y = 1420
ZOOM = 0.04

C_ = lambda end, *ws: (end, [(w, t, h) for w, t, h in ws])
CAPTIONS = [
    C_(0.64, ("Atap", 0.00, True), ("nipah", 0.22, True)),
    C_(1.32, ("Tengok", 0.66, False), ("aku", 0.88, False), ("cuba", 1.08, False)),
    C_(2.12, ("letak", 1.34, False), ("kat", 1.64, False), ("pagar", 1.80, True)),
    C_(3.02, ("rumah", 2.14, False), ("aku", 2.44, False)),
    C_(3.60, ("Sangat", 3.04, False), ("cantik", 3.22, True)),
    C_(4.12, ("atap", 3.62, False), ("ni", 3.92, False)),
    C_(5.18, ("Dia", 4.14, False), ("tahan", 4.28, False), ("panas", 4.58, True)),
    C_(6.00, ("tahan", 5.20, False), ("hujan", 5.50, True)),
    C_(6.98, ("Susah", 6.02, False), ("nak", 6.32, False), ("reput", 6.42, True)),
    C_(8.12, ("Dia", 7.00, False), ("sangat", 7.24, False), ("panjang", 7.50, True)),
    C_(9.16, ("Nak", 8.14, False), ("potong", 8.26, True), ("pun", 8.72, False)),
    C_(9.96, ("senang", 9.18, True)),
    C_(10.58, ("Lebar", 9.98, True), ("dia", 10.34, False)),
    C_(11.58, ("atas", 10.60, False), ("ke", 11.00, False), ("bawah", 11.20, False)),
    C_(13.18, ("0.5", 11.60, True), ("meter", 12.38, True)),
    C_(13.74, ("Nak", 13.20, False), ("gantung", 13.34, True)),
    C_(14.58, ("pada", 13.76, False), ("serambi", 14.18, True)),
    C_(14.88, ("rumah", 14.60, False)),
    C_(15.94, ("atas", 14.90, False), ("pintu", 15.30, True)),
    C_(16.50, ("atas", 15.96, False), ("tingkap", 16.08, True)),
    C_(16.98, ("ataupun", 16.52, False)),
    C_(17.94, ("keliling", 17.00, False), ("gazebo", 17.28, True)),
    C_(18.84, ("Sangat", 17.96, False), ("cantik", 18.30, True)),
    C_(19.72, ("Nak", 18.86, False), ("buat", 19.04, False), ("dekorasi", 19.22, True)),
    C_(20.38, ("kat", 19.74, False), ("dalam", 19.92, False), ("rumah", 20.08, False)),
    C_(21.10, ("pun", 20.40, False), ("boleh", 20.54, False)),
    C_(21.58, ("Berminat", 21.12, False)),
    C_(23.24, ("dengan", 21.60, False), ("atap", 21.90, True), ("nipah", 22.58, True)),
    C_(23.64, ("Dapatkan", 23.26, False), ("di", 23.58, False)),
    C_(24.34, ("beg", 23.66, True), ("kuning", 23.80, True)),
]
HOOK = dict(end=6.95, y=100, kicker="atap nipah paling", title="cantik",
            options=[("Tahan panas", "01"), ("Tahan hujan", "02"), ("Susah nak reput", "03")], select_at=[4.28, 5.20, 6.02])
SECTIONS = [
    (6.95, 9.95, "kelebihan", "1 / 3", "panjang & senang potong"),
    (9.95, 13.15, "kelebihan", "2 / 3", "lebar 0.5 meter"),
    (13.15, 21.05, "kelebihan", "3 / 3", "gantung mana-mana"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (7.50, 9.90, "sangat panjang", 600, 250, 2.0),
    (8.26, 9.90, "senang potong", 630, 320, -1.5),
    (10.20, 11.55, "atas ke bawah", 50, 250, 2.0),
    (14.18, 18.80, "serambi rumah ✓", 50, 260, 2.0),
    (15.30, 18.80, "atas pintu · tingkap ✓", 80, 340, -1.5),
    (17.28, 18.80, "keliling gazebo ✓", 110, 420, 1.5),
    (19.22, 21.00, "dekorasi dalam rumah", 580, 250, -2.0),
]
CIRCLES = []
BIG_WORDS = [  # (mula, tamat, perkataan, titik_merah)
    (11.60, 13.10, "0.5 meter", True),
]
COVERS = [  # at = masa video ASAL
    dict(at=14.0, name="Atap Nipah", points=["tahan panas", "tahan hujan", "susah nak reput"]),
    dict(at=22.0, name="Atap Nipah", points=["tahan panas", "tahan hujan", "susah nak reput"]),
]
YELLOW = (255, 200, 40, 255)
CTA = dict(title="cantik", title_at=21.12, title_y=490, card_at=21.60, card_y=1180,
           card_label="Atap Nipah", name="Atap Nipah",
           tags="tahan panas · tahan hujan · senang potong",
           button="Tekan beg kuning ↓", button_color=YELLOW, button_text_color=(22, 22, 26, 255))
