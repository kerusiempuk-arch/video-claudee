# Beg terapi garam (Drive 1kYwzSuG3ipkUiGmAf8pOtEKXUIooYIad)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (9.76, 10.40),   # "okay"
    (12.55, 18.90),  # cubaan pertama "kita boleh kawal dia menggunakan ni" + "untuk jaga masa dekat, biar..." (tak jelas)
    (35.45, 35.95),  # "okay" sebelum "sangat selesa"
    (42.70, 43.96),  # "dah rasa dah suam" pertama (ulang)
]
SRC_END = 49.95        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 34.79
CAPTION_Y = 900       # duduk, produk di riba
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.70, W_(("Sakit", 0.00, False), ("lutut", 0.62, True))),
    (3.24, W_(("wanita", 1.78, True), ("yang", 2.24, False))),   # perkataan ke-3 tak jelas ("peria"?) – tanya owner
    (4.50, W_(("lenguh", 3.36, False), ("bahu", 3.62, True))),
    (5.80, W_(("sakit", 4.62, False), ("pinggang", 4.82, True))),
    (7.30, W_(("Ini", 5.88, False), ("terapi", 6.24, False), ("garam", 6.60, True))),
    (8.38, W_(("Dalam", 7.44, False), ("beg", 7.82, False), ("ni", 7.96, False))),
    (9.28, W_(("dia", 8.40, False), ("ada", 8.56, False), ("garam", 8.70, True))),
    (10.34, W_(("Kita", 9.30, False), ("boleh", 9.50, False), ("kawal", 9.74, True))),
    (11.56, W_(("dia", 10.08, False), ("menggunakan", 10.34, False), ("alat ni", 10.90, False))),
    (12.28, W_(("Kita", 11.58, False), ("boleh", 11.76, False), ("set", 12.04, True))),
    (13.24, W_(("30", 12.28, True), ("minit", 12.72, False))),
    (14.44, W_(("45", 13.24, True), ("minit", 13.62, False), ("dan", 14.16, False))),
    (15.28, W_(("60", 14.44, True), ("minit", 14.74, False))),
    (16.02, W_(("Dan", 15.30, False), ("lagi", 15.42, False), ("satu", 15.62, False))),
    (16.86, W_(("kita", 16.02, False), ("boleh", 16.24, False), ("kawal", 16.48, True))),
    (18.40, W_(("tahap", 16.86, False), ("kepanasan", 17.16, True), ("dia", 17.84, False))),
    (20.40, W_(("Daripada", 18.56, False), ("level", 19.16, False), ("satu", 19.80, True))),
    (21.20, W_(("level", 20.46, False), ("dua", 20.78, True))),
    (22.40, W_(("level", 21.24, False), ("tiga", 21.48, True))),
    (23.60, W_(("sampai ke", 21.98, False), ("level", 22.64, False), ("sembilan", 22.86, True))),
    (24.75, W_(("Sangat", 23.70, False), ("selesa", 24.02, True))),
    (26.00, W_(("Sambil", 24.82, False), ("duduk", 25.02, True), ("atas kerusi", 25.26, False))),
    (26.90, W_(("sambil", 26.04, False), ("baring", 26.34, True))),
    (27.92, W_(("kita", 26.92, False), ("boleh", 27.16, False), ("guna", 27.36, True))),
    (28.84, W_(("Nah", 27.92, False), ("tengok", 28.16, False), ("aku", 28.46, False))),
    (29.60, W_(("dah", 28.68, False), ("buka", 28.84, True), ("ni", 29.20, False))),
    (30.46, W_(("Dah", 29.46, False), ("rasa", 29.62, False), ("dah", 30.02, False))),
    (31.32, W_(("suam-suam", 30.46, True), ("dia", 31.08, False))),
    (32.22, W_(("Berminat", 31.32, False), ("dengan", 31.80, False))),
    (33.70, W_(("beg", 32.22, False), ("terapi", 32.48, True), ("garam ni", 32.96, True))),
    (34.79, W_(("dapatkan", 33.70, False), ("di beg", 34.12, True), ("kuning", 34.36, True))),
]
HOOK = dict(end=5.80, y=100, kicker="beg terapi garam untuk", title="lenguh",
            options=[("Sakit lutut", "01"), ("Lenguh bahu", "02"), ("Sakit pinggang", "03")], select_at=[0.10, 3.36, 4.62])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (9.30, 15.30, "kelebihan", "1 / 3", "boleh set masa"),
    (15.30, 23.60, "kelebihan", "2 / 3", "9 level kepanasan"),
    (23.60, 31.30, "kelebihan", "3 / 3", "sangat selesa"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.70, 9.25, "ada garam ✓", 50, 250, 2.0),
    (12.28, 15.20, "30 minit", 50, 260, 2.0),
    (13.24, 15.20, "45 minit", 80, 340, -1.5),
    (14.44, 15.20, "60 minit ✓", 110, 420, 1.5),
    (19.16, 23.50, "level 1", 50, 260, 2.0),
    (20.46, 23.50, "level 2", 80, 340, -1.5),
    (22.64, 23.50, "→ level 9 ✓", 110, 420, 1.5),
    (25.02, 27.90, "duduk atas kerusi ✓", 50, 250, 2.0),
    (26.04, 27.90, "sambil baring ✓", 80, 320, -1.5),
]
CIRCLES = []
BIG_WORDS = [(23.70, 24.75, "selesa", True), (30.46, 31.30, "suam", True)]
COVERS = [  # at = masa video ASAL
    dict(at=6.0, name="Beg Terapi Garam", points=["Set masa 30–60 minit", "9 level panas", "Sangat selesa"]),
    dict(at=27.0, name="Beg Terapi Garam", points=["Ada garam", "Duduk / baring", "Suam-suam"]),
]
CTA = dict(title="garam", title_at=31.32, title_y=230, card_at=31.60, card_y=1460,
           card_label="Terapi Garam", name="Beg Terapi Garam", tags="set masa · 9 level · selesa",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
