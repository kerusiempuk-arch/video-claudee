# Soket / extension socket 3 pin + 6 USB (Drive 1SHf4LfEjAkekTWR_6H0-XtFrVrI-heyP)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.25, 7.83),   # "okay" + "ada tiga," (mula semula ayat -> "tiga soket ...")
    (9.72, 11.97),  # "ada enam, soket," (mula semula -> "enam soket untuk USB")
    (13.75, 14.41), # "okay" selepas "USB"
    (15.95, 16.45), # "okay" selepas "selamat"
    (20.20, 20.85), # "okey" selepas "sekali lagi"
    (20.86, 21.13), # "nah" sebelum "size"
]
SRC_END = 31.25
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 22.38
CAPTION_Y = 900       # duduk, produk atas riba
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju biru -> kata kunci kuning
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.28, W_(("Soket", 0.00, True), ("ataupun", 0.70, False))),
    (2.60, W_(("extension", 1.28, False), ("wire", 1.90, True))),
    (3.68, W_(("extension", 2.60, False), ("socket", 2.96, True))),
    (4.86, W_(("macam-macam", 3.68, False), ("orang", 4.14, False), ("panggil", 4.30, False))),
    (5.76, W_(("Tiga", 4.86, True), ("soket", 5.10, False), ("untuk", 5.42, False))),
    (6.72, W_(("plat", 5.76, False), ("tiga", 5.98, True), ("pin", 6.42, True))),
    (7.80, W_(("Enam", 6.72, True), ("soket", 6.86, False), ("untuk", 7.34, False))),
    (8.96, W_(("USB", 7.80, True))),
    (9.94, W_(("Lebih", 8.96, False), ("selamat", 9.52, True))),
    (10.70, W_(("Nak", 9.94, False), ("buka", 10.20, True))),
    (11.72, W_(("tekan", 10.70, True), ("macam", 11.04, False), ("tu", 11.36, False))),
    (12.48, W_(("Nak", 11.72, False), ("tutup", 11.84, True))),
    (13.42, W_(("tekan", 12.48, True), ("sekali", 12.68, False), ("lagi", 12.94, False))),
    (14.06, W_(("Size", 13.42, False), ("pun", 13.66, False))),
    (14.98, W_(("tak", 13.92, False), ("besar", 14.06, True), ("sangat", 14.30, False))),
    (16.04, W_(("Nak", 14.98, False), ("balik", 15.06, False), ("kampung", 15.40, True))),
    (17.10, W_(("nak", 16.04, False), ("pergi", 16.18, False), ("travel", 16.66, True))),
    (17.92, W_(("mana-mana", 17.10, False))),
    (18.66, W_(("bawa", 17.92, False), ("ni", 18.28, False))),
    (20.00, W_(("Lebih", 18.66, False), ("menjimatkan", 18.94, True), ("ruang", 19.58, True))),
    (20.88, W_(("Berminat", 20.00, False), ("dapatkan", 20.58, False))),
    (22.38, W_(("di beg", 20.88, True), ("kuning", 21.06, True))),
]
HOOK = dict(end=4.86, y=100, kicker="macam-macam nama", title="soket",
            options=[("Socket", "01"), ("Extension wire", "02"), ("Extension socket", "03")], select_at=[0.0, 1.28, 2.60])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (4.86, 8.96, "kelebihan", "1 / 3", "3 soket + 6 USB"),
    (8.96, 13.42, "kelebihan", "2 / 3", "lebih selamat"),
    (13.42, 19.92, "kelebihan", "3 / 3", "jimat ruang"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut) — muka di kiri atas -> sticker di kanan (atas langsir)
    (4.86, 8.90, "3 soket 3 pin ✓", 560, 260, 2.0),
    (6.72, 8.90, "6 soket USB ✓", 590, 340, -1.5),
    (10.70, 13.35, "tekan = buka", 560, 260, 2.0),
    (12.48, 13.35, "tekan lagi = tutup ✓", 590, 340, -1.5),
    (14.06, 14.95, "tak besar ✓", 560, 250, 2.0),
    (15.40, 18.85, "balik kampung", 560, 260, 2.0),
    (16.66, 18.85, "travel", 590, 340, -1.5),
    (18.94, 19.85, "jimat ruang ✓", 560, 250, 2.0),   # muka dekat kamera di sini -> satu sticker tinggi
]
CIRCLES = []
BIG_WORDS = [(9.52, 10.65, "selamat", True)]
COVERS = [  # at = masa video ASAL
    dict(at=26.6, name="Extension Socket", points=["3 soket 3 pin", "6 soket USB", "Jimat ruang"]),
    dict(at=1.2, name="Extension Socket", points=["Lebih selamat", "Tak besar", "Senang bawa"]),
]
CTA = dict(title="soket", title_at=20.00, title_y=230, card_at=20.30, card_y=1460,
           card_label="Extension Socket", name="Extension Socket", tags="3 pin · 6 USB · jimat ruang",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
