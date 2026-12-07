# Kasut berlubang (Drive 1viSbyx8q4rjh15HGaTNUJ6cw3kkfom82)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.86, 2.24),    # "okay"
    (9.96, 10.20),   # bunyi pendek "eh" selepas "tepi"
    (12.42, 12.82),  # "okay"
    (15.76, 15.98),  # "okey"
    (16.36, 16.70),  # "okey / aa" sebelum "anti slip"
    (21.95, 22.95),  # "nah / okay"
    (25.30, 26.22),  # "dia boleh," (ayat tak habis)
]
SRC_END = 35.3
TAIL = 1.2
PUNCH_Y = 0.5         # tangan + produk (muka di luar frame kebanyakan masa)

# ---------- overlay – masa SELEPAS dipotong
END = 26.47
CAPTION_Y = 900       # duduk, produk di riba
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.50, W_(("Kasut", 0.00, False), ("berlubang", 0.48, True))),
    (2.16, W_(("pakai", 1.50, False), ("kasut ni", 1.54, False))),
    (3.18, W_(("tak", 2.16, False), ("panas", 2.36, True))),
    (4.20, W_(("Sebabnya", 3.18, False), ("pengaliran", 3.66, False))),
    (6.20, W_(("udara", 4.20, True), ("lebih", 4.84, False), ("lancar", 5.14, True))),
    (7.28, W_(("Tengok", 6.20, False), ("bahagian", 6.68, False), ("depan", 6.76, True))),
    (8.34, W_(("bahagian", 7.28, False), ("tepi", 7.50, True))),
    (9.18, W_(("kiri", 8.34, True), ("kanan", 8.70, True))),
    (10.26, W_(("semua", 9.18, False), ("ada", 9.48, False), ("lubang", 9.60, True))),
    (11.06, W_(("Tapak", 10.26, False), ("dia pun", 10.38, False), ("tengok", 10.72, False))),
    (12.98, W_(("Dia punya", 11.06, False), ("corak", 11.48, True), ("tapak", 11.90, False))),
    (14.14, W_(("Anti-slip", 12.98, True), ("jalan", 13.70, False))),
    (15.36, W_(("atas", 14.32, False), ("permukaan", 14.54, False))),
    (16.08, W_(("yang", 15.22, False), ("basah", 15.36, True))),
    (16.80, W_(("tak", 16.08, False), ("licin", 16.14, True))),
    (17.56, W_(("lebih", 16.80, False), ("selamat", 16.90, True))),
    (18.50, W_(("Bahagian", 17.56, False), ("dalam", 17.70, True), ("pula", 18.06, False))),
    (19.20, W_(("span", 18.50, True), ("dia ni", 18.72, False))),
    (20.24, W_(("kita", 19.20, False), ("boleh", 19.38, False), ("buka", 19.70, True))),
    (21.68, W_(("Sekiranya", 20.24, False), ("kita nak", 20.72, False), ("cuci", 21.16, True))),
    (22.54, W_(("Dengan", 21.68, False), ("harga", 22.00, False))),
    (23.88, W_(("yang", 22.54, False), ("mampu milik", 22.66, True), ("macam ni", 23.30, False))),
    (24.86, W_(("sangat", 23.88, False), ("berbaloi", 24.06, True))),
    (25.34, W_(("Berminat", 24.86, False),)),
    (26.47, W_(("klik", 25.34, False), ("beg", 25.60, True), ("kuning", 25.74, True))),
]
HOOK = dict(end=3.18, y=100, kicker="kasut berlubang,", title="tak panas",
            options=[("Kasut berlubang", "01"), ("Tak panas", "02")], select_at=[0.48, 2.36])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (3.18, 10.26, "kelebihan", "1 / 3", "udara lancar"),
    (10.26, 17.56, "kelebihan", "2 / 3", "tapak anti-slip"),
    (17.56, 21.68, "kelebihan", "3 / 3", "span boleh buka"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.20, 6.60, "udara lancar ✓", 50, 250, 2.0),
    (6.76, 10.16, "depan", 50, 260, 2.0),
    (7.50, 10.16, "tepi", 80, 340, -1.5),
    (8.34, 10.16, "kiri & kanan ✓", 110, 420, 1.5),
    (11.48, 16.80, "corak tapak", 50, 260, 2.0),
    (12.98, 16.80, "anti-slip ✓", 80, 340, -1.5),
    (15.36, 16.80, "tak licin bila basah ✓", 110, 420, 1.5),
    (18.50, 21.58, "span dalam", 50, 260, 2.0),
    (19.70, 21.58, "boleh buka", 80, 340, -1.5),
    (21.16, 21.58, "senang cuci ✓", 110, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = [(16.90, 17.52, "selamat", True)]
COVERS = [  # at = masa video ASAL
    dict(at=33.4, name="Kasut Berlubang", points=["Tak panas", "Tapak anti-slip", "Span boleh buka"]),
    dict(at=0.6, name="Kasut Berlubang", points=["Udara lancar", "Lubang depan & tepi", "Senang cuci"]),
]
CTA = dict(title="berbaloi", title_at=21.68, title_y=230, card_at=22.54, card_y=1460,
           card_label="Kasut Berlubang", name="Kasut Berlubang", tags="tak panas · anti-slip · boleh cuci",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
