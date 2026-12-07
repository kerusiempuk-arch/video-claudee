# Gerinda elektrik (Drive 1K7B__GU5Jnaeoe_o31TI8WxcKorgL4OF)
REMOVE = [
    (0.30, 1.00),    # bunyi sebelum mula cakap
    (11.32, 11.62),  # "ha"
    (13.30, 14.00),  # "okey"
    (15.66, 17.60),  # "okey"
    (17.66, 18.50),  # "pisau dia," pertama (ulang)
    (29.70, 30.75),  # "eh?"
]
SRC_END = 34.6        # hujung "beg kuning"
TAIL = 1.2
PUNCH_Y = 0.25
END = 26.88
CAPTION_Y = 900       # duduk, produk di riba
CARD_Y = 1420
ZOOM = 0.04
SFX_WHOOSH = "drop"   # produk dapur
BRIGHTEN = {"exposure": 0.45, "shadows": 0.25, "blacks": 0.08}  # auto 0.59 terlalu putih di dinding
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.56, W_(("Semenjak", 0.70, False), ("aku", 1.26, False))),
    (2.60, W_(("dapat", 1.56, False), ("benda", 1.88, False), ("ni", 2.16, False))),
    (4.20, W_(("memang", 2.74, False), ("sangat", 2.84, False), ("memudahkan", 3.20, True))),
    (5.44, W_(("Memang", 4.28, False), ("sangat", 4.46, False), ("membantu", 4.74, True))),
    (7.00, W_(("menjimatkan", 5.44, True), ("masa", 6.20, True))),
    (8.10, W_(("Ini", 7.14, False), ("gerinda", 7.24, True), ("ni", 7.74, False))),
    (9.70, W_(("Nak", 8.18, False), ("menumis", 8.32, True), ("ke apa semua", 8.92, False))),
    (10.48, W_(("nak", 9.94, False), ("buat", 10.04, False), ("air", 10.20, True))),
    (11.40, W_(("buah", 10.48, True), ("pun", 10.72, False), ("boleh", 10.92, False))),
    (12.70, W_(("Sangat", 11.52, False), ("memudahkan", 11.84, True))),
    (13.68, W_(("Mata", 12.84, False), ("pisau", 13.00, True), ("dia pun", 13.34, False))),
    (14.70, W_(("sangat", 13.68, False), ("tajam", 14.04, True))),
    (15.75, W_(("Dia", 14.78, False), ("lebih", 14.88, False), ("selamat", 15.12, True))),
    (16.85, W_(("Tengok", 15.82, False), ("penutup", 15.96, True), ("dia", 16.52, False))),
    (17.62, W_(("lutsinar", 16.90, True), ("kita", 17.36, False))),
    (19.20, W_(("boleh", 17.62, False), ("nampak", 17.78, True), ("dari atas", 18.24, False))),
    (20.18, W_(("Penggunaan", 19.56, False),)),
    (21.14, W_(("cara", 20.18, False), ("nak", 20.44, False), ("guna", 20.62, True))),
    (21.90, W_(("senang", 21.14, True),)),
    (23.20, W_(("Memang", 21.96, False), ("sangat", 22.22, False), ("senang", 22.48, True))),
    (24.28, W_(("Berminat", 23.26, False), ("dengan", 23.60, False))),
    (25.70, W_(("gerinda", 24.28, True), ("elektrik", 24.82, True), ("ni", 25.26, False))),
    (26.88, W_(("dapatkan", 25.74, False), ("di beg", 26.04, True), ("kuning", 26.24, True))),
]
HOOK = dict(end=7.00, y=100, kicker="gerinda elektrik paling", title="mudah",
            options=[("Memudahkan", "01"), ("Jimat masa", "02")], select_at=[3.20, 5.44])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (7.14, 12.75, "kelebihan", "1 / 3", "menumis & air buah"),
    (12.75, 15.75, "kelebihan", "2 / 3", "pisau sangat tajam"),
    (15.75, 19.40, "kelebihan", "3 / 3", "penutup lutsinar"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.32, 11.40, "menumis ✓", 50, 260, 2.0),
    (10.20, 11.40, "air buah ✓", 80, 340, -1.5),
    (14.88, 15.70, "lebih selamat ✓", 50, 250, 2.0),
    (17.78, 19.40, "nampak dari atas ✓", 50, 250, 2.0),
    (20.62, 22.40, "senang guna ✓", 50, 250, 2.0),
]
CIRCLES = []
BIG_WORDS = [(22.48, 23.26, "senang", True)]
COVERS = [  # at = masa video ASAL
    dict(at=12.5, name="Gerinda Elektrik", points=["Pisau tajam", "Penutup lutsinar", "Senang guna"]),
    dict(at=23.5, name="Gerinda Elektrik", points=["Menumis", "Air buah", "Jimat masa"]),
]
CTA = dict(title="senang", title_at=23.26, title_y=690, card_at=23.50, card_y=1460,
           card_label="Gerinda Elektrik", name="Gerinda Elektrik", tags="pisau tajam · lutsinar · senang",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
