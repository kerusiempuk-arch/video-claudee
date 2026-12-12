# Umpan tikus (Drive 1BZJCqsDDWrexdLi0IW6_VnACAFaRjjme)
REMOVE = [
    (3.55, 4.00),    # "okey"
    (10.25, 12.98),  # jeda + bunyi "faf" masa menabur
    (20.40, 24.37),  # "okey" + "ha, ha" + "ehh" sebelum "umpan tikus ni"
]
SRC_END = 37.15
TAIL = 0.0
PUNCH_Y = 0.25
END = 25.64
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.95, W_(("Tikus,", 0.00, False), ("tikus,", 0.82, False), ("tikus", 1.20, True))),
    (2.88, W_(("Nak", 2.04, False), ("tangkap", 2.12, True))),
    (3.34, W_(("memang", 2.60, False), ("susah", 2.88, True))),
    (4.44, W_(("Caranya", 3.34, False), ("kita", 3.90, False), ("bagi", 4.24, False))),
    (5.40, W_(("makan", 4.44, True), ("saja", 4.84, False))),
    (6.70, W_(("Ini", 5.66, False), ("umpan", 5.90, True), ("tikus", 6.20, True))),
    (7.66, W_(("Aku", 6.78, False), ("tabur", 6.92, True))),
    (8.36, W_(("keliling", 7.34, True), ("rumah", 7.66, False))),
    (9.20, W_(("kat", 8.36, False), ("sini", 8.54, False))),
    (10.08, W_(("Aku", 9.38, False), ("tabur", 9.68, True))),
    (11.00, W_(("kat", 10.08, False), ("sini", 10.22, False))),
    (12.36, W_(("Nanti", 11.16, False), ("tikus", 11.62, True))),
    (13.24, W_(("dia", 12.36, False), ("datang", 12.58, True))),
    (13.72, W_(("dia", 13.24, False), ("makan", 13.30, True))),
    (14.90, W_(("selamat", 13.72, True), ("rumah", 14.22, False), ("kita", 14.48, False))),
    (15.95, W_(("Umpan", 14.98, False), ("tikus", 15.26, True), ("ni", 15.64, False))),
    (17.00, W_(("tikus", 15.98, False), ("akan", 16.36, False), ("makan", 16.58, True))),
    (17.84, W_(("dan", 17.00, False), ("dia", 17.52, False), ("akan", 17.70, False))),
    (18.20, W_(("dahaga", 17.84, True))),
    (19.00, W_(("dia", 18.24, False), ("akan", 18.32, False), ("keluar", 18.48, True))),
    (20.05, W_(("rumah", 18.68, False), ("cari", 18.96, False), ("air", 19.54, True))),
    (20.62, W_(("Jadinya,", 20.08, False), ("dia", 20.52, False))),
    (21.16, W_(("tak", 20.62, True), ("akan", 20.78, False), ("mati", 20.88, True))),
    (22.20, W_(("dalam", 21.16, False), ("rumah", 21.36, False), ("kita", 21.64, False))),
    (23.54, W_(("Jadinya,", 22.28, False), ("rumah", 23.06, False), ("kita", 23.18, False))),
    (24.18, W_(("tak", 23.54, False), ("akan", 23.74, False), ("berbau", 23.90, True))),
    (24.80, W_(("busuk", 24.18, True))),
    (25.64, W_(("Berminat?", 24.84, False), ("tekan", 25.18, False), ("beg kuning", 25.32, True))),
]
HOOK = dict(end=5.30, y=100, kicker="tikus nak tangkap memang", title="susah",
            options=[("Tangkap", "01"), ("Bagi makan saja", "02")], select_at=[2.12, 4.44])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (5.50, 11.10, "kelebihan", "1 / 3", "tabur keliling rumah"),
    (11.10, 14.90, "kelebihan", "2 / 3", "tikus datang makan"),
    (14.90, 24.75, "kelebihan", "3 / 3", "tak mati dalam rumah"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.92, 10.95, "tabur saja", 50, 260, 2.0),
    (7.34, 10.95, "keliling rumah ✓", 80, 340, -1.5),
    (12.58, 14.85, "tikus datang makan", 50, 260, 2.0),
    (13.72, 14.85, "rumah selamat ✓", 80, 340, -1.5),
    (17.84, 20.80, "dahaga", 50, 260, 2.0),
    (18.48, 20.80, "keluar cari air", 80, 340, -1.5),
    (23.90, 24.75, "tak berbau busuk ✓", 50, 260, 2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL; produk dipegang rendah -> teks dinaikkan 150px (salinan cover.py sementara, style tak diubah)
    dict(at=37.6, name="Umpan Tikus", points=["tabur saja", "tikus keluar cari air", "tak berbau busuk"]),
    dict(at=12.6, name="Umpan Tikus", points=["tak mati dalam rumah", "rumah selamat", "bagi makan saja"]),
]
CTA = dict(title="selamat", title_at=24.80, title_y=230, card_at=24.84, card_y=1180,
           card_label="Umpan Tikus", name="Umpan Tikus", tags="tabur saja · tak berbau · rumah selamat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
