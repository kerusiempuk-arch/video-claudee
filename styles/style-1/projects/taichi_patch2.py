# Tai Chi Wellness Patch, take 2 (Drive 1AsbOjlRmrsc4zaVcic_DMoRMsPRBSBDa). Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.86, 2.40),    # "okey" selepas "Patch"
    (5.10, 5.94),    # bunyi pendek (bukan perkataan) antara "mana" dan "dia"
    (19.42, 19.98),  # "okey"
    (23.76, 24.00),  # "okey" sebelum "ataupun"
    (26.00, 26.62),  # bunyi pendek selepas "depan"
    (29.10, 29.42),  # "okey" sebelum "membantu"
    (32.45, 33.62),  # "berminat" pertama (terputus) – simpan yang lengkap
]
SRC_END = 37.70        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 28.57
CAPTION_Y = 900       # duduk, muka rendah dalam frame (sama macam taichi_patch.py)
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.60, W_(("Tai", 0.00, False), ("Chi", 0.38, False))),
    (1.34, W_(("Wellness", 0.60, True), ("Patch", 1.02, True))),
    (3.18, W_(("untuk", 1.34, False), ("para", 1.92, False), ("lelaki", 2.24, True))),
    (4.86, W_(("yang mana", 3.18, False), ("dia", 4.14, False))),
    (5.94, W_(("rasa", 4.86, False), ("sakit", 5.18, False), ("pinggang", 5.52, True))),
    (6.94, W_(("lemah-lemah", 6.10, False), ("badan", 6.46, True))),
    (8.28, W_(("kurang", 6.96, False), ("bertenaga", 7.16, True), ("itu", 7.80, False))),
    (10.00, W_(("Cuba", 8.30, False), ("amalkan", 8.80, True), ("ini", 9.52, False))),
    (11.04, W_(("Cara", 10.04, False), ("nak", 10.80, False), ("guna", 11.04, False))),
    (12.24, W_(("senang", 11.34, True), ("saja", 11.72, False))),
    (13.14, W_(("Ini", 12.26, False), ("pelekat", 12.40, True), ("dia", 12.82, False))),
    (14.54, W_(("Kita", 13.16, False), ("buka", 13.36, True), ("pelekat", 13.70, False))),
    (15.48, W_(("Macam", 14.56, False), ("itu", 14.78, False), ("dah", 15.16, False))),
    (16.20, W_(("kita", 15.30, False), ("tampal", 15.50, True), ("pada", 15.94, False))),
    (17.18, W_(("bahagian", 16.22, False), ("belakang", 16.50, True))),
    (18.46, W_(("sebelum", 17.20, False), ("tidur", 17.60, True))),
    (19.60, W_(("Ataupun", 18.48, False), ("bahagian", 19.12, False))),
    (20.28, W_(("depan", 19.62, True),)),
    (21.26, W_(("bahagian", 20.30, False), ("bawah", 20.86, False))),
    (22.38, W_(("pusat", 21.28, True), ("sikit", 21.66, False))),
    (23.74, W_(("Membantu", 22.40, False), ("meningkatkan", 22.90, False))),
    (25.10, W_(("tenaga", 23.76, True), ("lelaki", 24.12, True))),
    (25.76, W_(("Berminat", 25.12, False), ("dengan", 25.50, False))),
    (27.76, W_(("Tai Chi", 25.78, False), ("Wellness", 26.60, True), ("Patch", 27.08, True))),
    (28.14, W_(("Dapatkan", 27.78, False), ("di", 28.06, False))),
    (28.57, W_(("beg", 28.16, True), ("kuning", 28.34, True))),
]
HOOK = dict(end=8.28, y=100, kicker="tai chi wellness", title="patch",
            options=[("Sakit pinggang", "01"), ("Lemah-lemah badan", "02"), ("Kurang bertenaga", "03")],
            select_at=[5.18, 6.10, 6.96])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (8.30, 12.24, "kelebihan", "1 / 3", "cara guna senang saja"),
    (12.26, 18.46, "kelebihan", "2 / 3", "tampal sebelum tidur"),
    (18.48, 25.10, "kelebihan", "3 / 3", "bantu tenaga lelaki"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (11.34, 12.2, "senang guna ✓", 50, 260, 2.0),
    (13.36, 18.4, "buka pelekat", 50, 260, 2.0),
    (15.50, 18.4, "tampal belakang", 80, 340, -1.5),
    (17.60, 18.4, "sebelum tidur", 110, 420, 1.5),
    (19.62, 22.3, "atau depan", 50, 260, 2.0),
    (21.28, 22.3, "bawah pusat ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = [(23.76, 25.08, "tenaga", True)]
COVERS = [  # at = masa video ASAL
    dict(at=36.0, name="Tai Chi Wellness Patch", points=["tampal saja", "sebelum tidur", "tenaga lelaki"]),
    dict(at=13.0, name="Tai Chi Wellness Patch", points=["sakit pinggang", "lemah badan", "kurang tenaga"]),
]
CTA = dict(title="tenaga", title_at=25.12, title_y=230, card_at=25.3, card_y=1460,
           card_label="Tai Chi Wellness Patch", name="Tai Chi Wellness Patch", tags="tampal saja · sebelum tidur · tenaga lelaki",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
