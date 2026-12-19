# Beg vakum (beg vacuum simpan bantal/selimut + pam tangan) (Drive 1MwEdvReWZGY1ZolifkYCyXH6bp_x81EJ) — Style 1. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (6.86, 7.16),    # "haa"
    (13.04, 14.98),  # "okey? nah, tengok" (tengok terpotong separuh — buang sekali)
    (15.62, 16.06),  # bunyi "ee" antara "belah dalam" dan "dia akan"
    (18.42, 19.36),  # "okay" + bunyi pendek sebelum "bakteria"
]
SRC_END = 24.76
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 19.04
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.56, W_(("Beg", 0.00, False), ("vakum", 0.52, True))),
    (2.64, W_(("simpan", 1.56, False), ("bantal", 1.80, True))),
    (3.88, W_(("simpan", 2.64, False), ("selimut", 2.78, True), ("ke", 3.36, False))),
    (4.22, W_(("untuk", 3.88, False), ("jaga", 3.96, False))),
    (5.32, W_(("masa", 4.22, False), ("panjang", 4.48, True))),
    (5.86, W_(("sangat", 5.32, False), ("sesuai", 5.40, True))),
    (6.68, W_(("letak", 5.86, False), ("dalam ni", 6.24, False))),
    (7.62, W_(("tak", 6.68, False), ("berhabuk", 6.86, True))),
    (8.34, W_(("lebih", 7.62, False), ("selamat", 7.78, True))),
    (9.42, W_(("Ini", 8.34, False), ("kita", 8.82, False), ("sedut", 9.04, True))),
    (9.88, W_(("saja", 9.42, False), ("pakai", 9.66, False))),
    (10.82, W_(("vakum", 9.88, True), ("udara", 10.46, True))),
    (11.68, W_(("kat", 10.82, False), ("dalam ni", 11.02, False))),
    (12.40, W_(("Belah", 11.68, False), ("dalam", 11.90, False))),
    (13.16, W_(("dia", 12.40, False), ("akan", 12.50, False), ("jadi", 12.70, False))),
    (14.32, W_(("tanpa", 13.16, True), ("udara", 13.56, True))),
    (15.18, W_(("Bakteria", 14.32, True), ("pun", 14.80, False), ("dia", 14.98, False))),
    (16.36, W_(("tak", 15.18, True), ("akan", 15.42, True), ("membiak", 15.78, True))),
    (17.08, W_(("Berminat", 16.36, False), ("dengan", 16.74, False))),
    (18.20, W_(("beg", 17.08, False), ("vakum", 17.32, True), ("ni", 17.72, False))),
    (19.04, W_(("dapatkan", 18.20, False), ("di beg", 18.48, True), ("kuning", 18.68, True))),
]
HOOK = dict(end=5.06, y=100, kicker="beg simpan", title="vakum",
            options=[("Bantal", "01"), ("Selimut", "02")], select_at=[1.56, 2.64])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (5.32, 8.34, "kelebihan", "1 / 3", "simpan lebih selamat"),
    (8.34, 11.68, "kelebihan", "2 / 3", "sedut udara, mudah"),
    (11.68, 16.36, "kelebihan", "3 / 3", "tanpa udara di dalam"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.86, 8.30, "tak berhabuk ✓", 50, 260, 2.0),
    (7.78, 8.30, "lebih selamat ✓", 80, 340, -1.5),
    (9.04, 11.64, "sedut udara ✓", 50, 260, 2.0),
    (9.88, 11.64, "pakai pam vakum ✓", 80, 340, -1.5),
    (13.16, 16.32, "tanpa udara ✓", 50, 260, 2.0),
    (15.18, 16.32, "bakteria tak membiak ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=3.2, name="Beg Vakum", points=["Tak berhabuk", "Lebih selamat", "Tanpa udara"], text_up=150),
    dict(at=21.0, name="Beg Vakum", points=["Simpan bantal", "Simpan selimut", "Pam vakum"], text_up=-540),
]
CTA = dict(title="vakum", title_at=16.36, title_y=840, card_at=16.60, card_y=1460,
           card_label="Beg Vakum", name="Beg Vakum", tags="tak berhabuk · selamat · tanpa udara",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
