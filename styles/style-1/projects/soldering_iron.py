# Soldering Iron set (Drive 1sbmN4O4XIiRw4kg4m8_60OI_PJN_ajmd) — Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.26, 1.64),    # "okay"
    (10.16, 11.00),  # "okay"
    (27.50, 28.10),  # bunyi "nak/ee" teragak-agak sebelum "pencuci"
    (28.80, 29.10),  # "nak" teragak-agak sebelum "pencuci"
    (21.00, 22.20),  # ulangan "kita nak," – simpan "kita nak buang"
    (31.36, 37.46),  # ulangan "ada 5 pieces" + "dekatlah, kenapa, ini mata dia, ya hujung ni" – simpan ambil lengkap
    (39.50, 39.78),  # "nah"
    (43.40, 44.18),  # "okey"
]
SRC_END = 47.25
TAIL = 0.0
PUNCH_Y = 0.25
# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 31.08
CAPTION_Y = 900       # duduk, produk (beg) di riba
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.18, W_(("Soldering", 0.00, True), ("iron", 0.74, True))),
    (2.08, W_(("dengan", 1.18, False), ("complete", 1.50, True), ("set", 1.90, True))),
    (2.78, W_(("macam", 2.08, False), ("ni", 2.40, False))),
    (4.62, W_(("harga", 2.78, False), ("sangat", 3.32, False), ("berbaloi", 3.68, True))),
    (5.48, W_(("Siap", 4.74, False), ("bagi", 4.84, False), ("case", 5.22, True))),
    (6.16, W_(("dia", 5.48, False), ("lagi", 5.72, False))),
    (6.82, W_(("Barang", 6.18, False), ("bila", 6.60, False))),
    (7.38, W_(("nak", 6.82, False), ("simpan", 7.00, True))),
    (8.46, W_(("dia akan", 7.38, False), ("lebih", 7.70, False), ("kemas", 7.92, True))),
    (9.60, W_(("lebih", 8.48, False), ("tersusun", 8.66, True))),
    (10.88, W_(("Pengepit", 9.62, True), ("pun", 10.16, False), ("ada", 10.36, False))),
    (11.80, W_(("Ini", 10.90, False), ("spring", 11.54, True))),
    (12.60, W_(("untuk", 11.80, False), ("nak", 12.12, False), ("letak", 12.26, False))),
    (14.18, W_(("dia", 12.60, False), ("sebagai", 13.38, False))),
    (15.90, W_(("stand", 14.18, True), ("pun", 14.56, False), ("ada", 14.82, False))),
    (16.82, W_(("Ini untuk", 15.94, False), ("kita nak", 16.42, False))),
    (17.88, W_(("potong", 16.82, True), ("ataupun", 17.40, False))),
    (18.94, W_(("kita nak", 17.88, False), ("buang", 18.30, True))),
    (19.66, W_(("sisa-sisa", 18.94, True),)),
    (20.60, W_(("yang", 19.66, False), ("tak pakai", 19.82, False))),
    (21.64, W_(("Ini dia", 20.62, False), ("punya", 21.24, False))),
    (22.84, W_(("pencuci", 21.64, True), ("dia", 22.30, False))),
    (23.94, W_(("Ini", 22.86, False), ("mata", 23.18, True))),
    (24.72, W_(("Ada", 23.96, False), ("5", 24.08, True), ("pieces", 24.34, True))),
    (26.06, W_(("pelbagai", 24.72, False), ("jenis", 25.38, True))),
    (27.00, W_(("Ini untuk", 26.08, False), ("kita nak", 26.58, False))),
    (27.36, W_(("sedut", 27.00, True),)),
    (28.16, W_(("yang dah", 27.38, False), ("rosak", 27.72, True))),
    (29.22, W_(("Berminat", 28.18, False), ("dengan", 28.68, False))),
    (30.18, W_(("soldering iron", 29.22, True), ("ni", 29.92, False))),
    (30.64, W_(("dapatkan", 30.20, False), ("di", 30.56, False))),
    (31.08, W_(("beg", 30.66, True), ("kuning", 30.80, True))),
]
HOOK = dict(end=6.16, y=100, kicker="soldering iron", title="lengkap",
            options=[("Complete set", "01"), ("Harga berbaloi", "02"), ("Siap ada case", "03")],
            select_at=[1.50, 3.32, 5.22])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.18, 9.60, "kelebihan", "1 / 3", "simpan lebih kemas"),
    (9.62, 20.60, "kelebihan", "2 / 3", "aksesori siap ada"),
    (20.62, 28.16, "kelebihan", "3 / 3", "5 mata pelbagai jenis"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut) — muka di kiri atas → sticker ke kanan
    (7.92, 9.5, "lebih kemas ✓", 720, 260, 2.0),
    (8.66, 9.5, "lebih tersusun ✓", 760, 340, -1.5),
    (9.62, 20.5, "pengepit ✓", 720, 260, 2.0),
    (14.18, 20.5, "stand spring ✓", 760, 340, -1.5),
    (16.82, 20.5, "pemotong ✓", 720, 420, 1.5),
    (21.64, 28.1, "pencuci ✓", 720, 260, 2.0),
    (24.08, 28.1, "5 mata ✓", 760, 340, -1.5),
    (27.00, 28.1, "penyedut ✓", 720, 420, 1.5),
]
CIRCLES = []
PHOTOS = [  # (mula, tamat, fail, x, y, lebar, sudut) – kanan atas (muka di kiri), antara sticker dan kapsyen
    (1.50, 2.78, "soldering_iron_assets/set_lengkap.jpg", 600, 470, 420, 3.0),   # "complete set"
    (11.54, 14.10, "soldering_iron_assets/stand.jpg", 640, 480, 380, -2.5),     # "spring … letak sebagai stand"
    (16.82, 18.90, "soldering_iron_assets/pemotong.jpg", 640, 510, 380, 3.0),   # "potong … buang sisa-sisa"
    (21.64, 22.84, "soldering_iron_assets/pencuci.jpg", 640, 480, 380, -2.5),   # "pencuci"
    (24.08, 25.90, "soldering_iron_assets/mata.jpg", 660, 480, 360, 3.0),       # "ada 5 pieces, pelbagai jenis"
    (27.00, 28.16, "soldering_iron_assets/penyedut.jpg", 640, 510, 380, -2.5),  # "sedut yang dah rosak"
]
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=45.8, name="Soldering Iron", points=["complete set", "siap ada case", "5 mata"]),
    dict(at=44.6, name="Soldering Iron", points=["pengepit", "stand spring", "penyedut"], text_up=260),
]
CTA = dict(title="berbaloi", title_at=28.18, title_y=230, card_at=28.3, card_y=1460,
           card_label="Soldering Iron Set", name="Soldering Iron Set", tags="complete set · ada case · 5 mata",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
