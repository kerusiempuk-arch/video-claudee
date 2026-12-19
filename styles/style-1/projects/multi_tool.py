# Multi tool spanar hidup kecil (Drive 123hWHmn8HGSQClfDN8p-uIVqjyBDvpzW) — Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.90, 8.65),    # senyap + bunyi klik tools
    (13.62, 14.75),  # "okay, haa"
    (18.98, 20.10),  # "haa, ada" (mula tak jadi)
    (21.22, 21.84),  # gagap "kecemasan," pertama
]
SRC_END = 27.06       # terus selepas "kuning"
TAIL = 0.0
PUNCH_Y = 0.5         # tiada muka – tangan + produk

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 18.09
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.88, W_(("Spanar", 0.00, True), ("hidup", 0.38, True))),
    (1.90, W_(("yang", 0.76, False), ("kecil", 0.90, False), ("ada", 1.36, False))),
    (3.10, W_(("Screwdriver", 1.98, True), ("bunga", 2.24, True), ("ada", 2.74, False))),
    (3.94, W_(("Kepala", 3.16, False), ("untuk", 3.46, False), ("allen", 3.68, True))),
    (4.70, W_(("key", 3.96, True), ("ada", 4.14, False))),
    (5.62, W_(("Soket", 4.76, True), ("untuk", 4.94, False), ("nak", 5.24, False))),
    (6.40, W_(("buka", 5.40, False), ("nat", 5.66, True), ("ada", 5.90, False))),
    (7.90, W_(("Spanar", 6.48, False), ("screwdriver", 6.96, True), ("leper", 7.46, True))),
    (8.50, W_(("ada", 7.94, False))),
    (10.00, W_(("Pelbagai", 8.54, True), ("kegunaan", 9.12, True))),
    (11.10, W_(("Letak", 10.04, False), ("dalam", 10.44, False), ("motor", 10.66, True))),
    (12.48, W_(("ataupun", 11.12, False), ("letak", 11.60, False), ("dalam", 11.84, False), ("beg", 12.16, True))),
    (14.20, W_(("Sekiranya", 12.52, False), ("ada", 13.12, False), ("kecemasan", 13.40, True))),
    (15.18, W_(("boleh", 14.22, False), ("pakai", 14.46, True))),
    (16.10, W_(("Berminat", 15.22, False), ("dengan", 15.56, False))),
    (17.30, W_(("gadget", 16.12, True), ("tools", 16.56, True), ("ni", 16.90, False))),
    (18.09, W_(("dapatkan", 17.34, False), ("di beg", 17.62, True), ("kuning", 17.80, True))),
]
HOOK = dict(end=4.70, y=100, kicker="gadget tools kecil,", title="serbaguna",
            options=[("Spanar hidup", "01"), ("Screwdriver bunga", "02"), ("Allen key", "03")],
            select_at=[0.00, 1.98, 3.68])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (4.70, 8.50, "kelebihan", "1 / 3", "soket & screwdriver leper"),
    (8.50, 12.50, "kelebihan", "2 / 3", "senang bawa"),
    (12.50, 15.20, "kelebihan", "3 / 3", "masa kecemasan"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.76, 8.45, "soket ✓", 50, 250, 2.0),
    (6.96, 8.45, "screwdriver leper ✓", 80, 320, -1.5),
    (10.66, 12.45, "dalam motor ✓", 50, 250, 2.0),
    (12.16, 12.45, "dalam beg ✓", 80, 320, -1.5),
    (13.40, 15.15, "kecemasan ✓", 50, 250, 2.0),
    (14.46, 15.15, "boleh pakai ✓", 80, 320, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = [(8.54, 10.0, "pelbagai", True)]
COVERS = [  # at = masa video ASAL
    dict(at=0.8, name="Gadget Tools", points=["Spanar hidup", "Screwdriver", "Allen key"], text_up=-380),
    dict(at=24.5, name="Gadget Tools", points=["Soket", "Senang bawa", "Masa kecemasan"], text_up=-380),
]
CTA = dict(title="serbaguna", title_at=15.22, title_y=230, card_at=15.60, card_y=1180,
           card_label="Gadget Tools", name="Gadget Tools", tags="spanar · screwdriver · soket",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
