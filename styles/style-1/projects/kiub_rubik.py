# Kiub rubik 3x3 (Drive 1Tm5PYCvZDMjR8toyq1At9wPh-U3zEOLa)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.00),    # "haa"
    (1.92, 3.14),    # "okey" + "haa"
    (6.78, 8.22),    # "okey" + "haa"
    (12.48, 13.44),  # "okey" + "haa"
    (16.96, 17.70),  # "okey"
]
SRC_END = 22.70
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 16.26
CAPTION_Y = 740       # berdiri + kerap tunduk lihat kiub
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = None   # YAVG 112 (>=100) sudah cerah; 0.2 pudarkan muka
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.46, W_(("Ni", 0.00, False), ("kiub", 0.20, False))),
    (0.98, W_(("rubik", 0.46, True))),
    (1.90, W_(("pusing", 0.98, True), ("untuk", 1.58, False))),
    (2.64, W_(("nak", 1.90, False), ("suruh", 2.08, False), ("jadi", 2.26, False))),
    (3.46, W_(("satu", 2.64, True), ("colour", 3.04, True))),
    (4.44, W_(("satu", 3.46, False), ("setiap", 3.88, False), ("side", 4.34, True))),
    (5.12, W_(("Sangat", 4.44, False), ("menarik", 4.68, True))),
    (5.86, W_(("mainan", 5.12, False), ("ni", 5.58, False))),
    (6.98, W_(("bagi", 5.86, False), ("kat", 6.22, False), ("anak-anak", 6.42, True))),
    (7.58, W_(("Anak-anak", 6.98, False), ("akan", 7.38, False))),
    (8.70, W_(("lebih", 7.58, False), ("kreatif", 7.80, True))),
    (9.62, W_(("Aku", 8.70, False), ("baru", 8.88, False), ("dapat", 9.12, True))),
    (10.66, W_(("Aku", 9.62, False), ("belum", 9.82, False), ("belajar", 10.00, True))),
    (11.96, W_(("cara", 10.66, False), ("nak", 10.98, False), ("buat", 11.20, False))),
    (12.70, W_(("Aku", 11.96, False), ("beli", 12.06, False), ("ni", 12.32, False))),
    (13.60, W_(("nak", 12.70, False), ("bagi", 12.82, False), ("anak", 13.20, True))),
    (14.44, W_(("Berminat", 13.60, False), ("dengan", 14.06, False))),
    (15.50, W_(("kiub", 14.44, True), ("rubik", 14.74, True), ("ni", 15.08, False))),
    (16.26, W_(("dapatkan", 15.52, False), ("di beg", 15.82, True), ("kuning", 15.94, True))),
]
HOOK = dict(end=4.44, y=100, kicker="kiub rubik", title="pusing",
            options=[("Pusing", "01"), ("Satu warna", "02")], select_at=[0.98, 2.64])
SECTIONS = [  # (mula, tamat, label, "n / 2", subtajuk)
    (4.44, 8.70, "kelebihan", "1 / 2", "sangat menarik"),
    (8.70, 13.60, "kelebihan", "2 / 2", "untuk anak-anak"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.68, 8.65, "menarik ✓", 50, 250, 2.0),
    (7.80, 8.65, "lebih kreatif ✓", 80, 330, -1.5),
    (12.82, 13.55, "hadiah anak ✓", 50, 250, 2.0),
]
CIRCLES = []
PHOTOS = [  # gambar listing dari owner (asal: kiub_rubik_assets/asal/)
    (0.20, 0.98, "kiub_rubik_assets/kiub.jpg", 600, 830, 400, 3.0),          # "Ni kiub rubik"
    (0.98, 2.64, "kiub_rubik_assets/kiub_pusing.jpg", 600, 830, 400, -2.5),  # "pusing"
    (2.64, 4.40, "kiub_rubik_assets/warna.jpg", 520, 830, 500, 2.5),         # "satu colour setiap side"
    (6.98, 8.65, "kiub_rubik_assets/kanak_kanak.jpg", 560, 830, 460, -2.5),  # "anak-anak lebih kreatif"
]
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=21.5, name="Kiub Rubik", points=["Satu warna", "Lebih kreatif", "Mainan anak"]),
    dict(at=9.0, name="Kiub Rubik", points=["Pusing", "Sangat menarik", "Kreatif"], text_up=-640),
]
CTA = dict(title="kreatif", title_at=13.60, title_y=880, card_at=13.90, card_y=1460,
           card_label="Kiub Rubik", name="Kiub Rubik", tags="mainan · kreatif · anak-anak",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
