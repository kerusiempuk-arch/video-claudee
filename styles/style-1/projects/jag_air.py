# Jag air / teko 2.5 liter (Drive 1t0bRdvJrH7QWMT-THZoDSmq6BTe9jXSM) — Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.45),    # "aa" + senyap di awal
    (3.05, 4.07),    # "ini jag" pertama (ulang) -> simpan "ini jag air ataupun teko"
    (5.98, 7.08),    # "ya aku ni" (tak jelas) selepas "teko"
    (8.80, 10.72),   # "okey?" + bunyi + "aa" sebelum "terbalik"
    (12.25, 13.12),  # "okay" + "aa"
    (19.15, 20.28),  # "dua belas, eh, sampai" (gagap) -> "sampai 12 jam"
    (24.50, 25.20),  # "okay" sebelum "desain"
]
SRC_END = 27.55        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # duduk, muka di atas

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 17.84
CAPTION_Y = 900       # duduk, muka sampai y≈800 -> paras dada
CARD_Y = 1420
ZOOM = 0.04
SFX_WHOOSH = "drop"   # produk air / dapur
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.60, W_(("Tengok", 0.11, False), ("besar", 0.52, True), ("saiz dia", 1.02, False))),
    (2.52, W_(("Ini", 1.66, False), ("jag", 1.98, False), ("air", 2.24, True))),
    (3.56, W_(("ataupun", 2.52, False), ("teko", 3.00, True))),
    (5.22, W_(("Saiz dia", 3.60, False), ("2.5", 4.06, True), ("liter", 4.68, True))),
    (5.90, W_(("Terbalik", 5.30, True), ("dia", 5.80, False))),
    (6.68, W_(("tak", 5.90, False), ("tumpah", 6.08, True))),
    (7.70, W_(("Kalau", 6.70, False), ("nak", 6.84, False), ("tuang air", 7.06, True))),
    (8.80, W_(("kita", 7.72, False), ("tekan", 7.82, True), ("kat sini", 8.12, False))),
    (9.76, W_(("baru", 8.82, False), ("air", 9.12, False), ("keluar", 9.28, True))),
    (10.86, W_(("Ketahanan", 9.79, True), ("untuk", 10.51, False))),
    (11.96, W_(("air", 10.87, False), ("panas", 11.01, True), ("sampai", 11.56, False))),
    (12.78, W_(("12", 11.98, True), ("jam", 12.30, True))),
    (13.76, W_(("Kalau", 12.80, False), ("air", 12.96, False), ("sejuk", 13.12, True))),
    (14.60, W_(("satu", 13.78, False), ("hari", 13.90, True))),
    (15.60, W_(("24", 14.62, True), ("jam", 15.12, True))),
    (16.64, W_(("Desain", 15.62, False), ("sangat", 15.86, False), ("menarik", 16.14, True))),
    (17.22, W_(("Kalau", 16.66, False), ("anda", 16.80, False), ("minat", 16.90, True))),
    (17.84, W_(("klik", 17.22, False), ("beg", 17.38, True), ("kuning", 17.54, True))),
]
HOOK = dict(end=5.22, y=100, kicker="jag air 2.5 liter, saiz", title="besar",
            options=[("Jag air", "01"), ("Teko", "02")], select_at=[1.98, 3.00])
SECTIONS = [  # (mula, tamat, label, "n / 2", subtajuk) — seksyen 3 (desain) < 2 s -> 2 seksyen
    (5.26, 9.76, "kelebihan", "1 / 2", "terbalik tak tumpah"),
    (9.76, 16.64, "kelebihan", "2 / 2", "tahan panas & sejuk"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.08, 9.70, "tak tumpah ✓", 50, 260, 2.0),
    (9.12, 9.70, "tekan → air keluar ✓", 80, 340, -1.5),
    (11.98, 15.80, "panas 12 jam ✓", 50, 260, 2.0),
    (14.62, 15.80, "sejuk 24 jam ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = [  # gambar listing owner (logo TYESO dipotong) – di KIRI (jag sebenar di kanan), y 990 bawah kapsyen (CAPTION_Y 900)
    (1.98, 3.50, "jag_air_assets/produk.jpg", 60, 990, 300, -2.5),   # "ini jag air ataupun teko"
    (8.12, 9.70, "jag_air_assets/tuang.jpg", 60, 990, 440, 3.0),     # "tekan kat sini, baru air keluar"
    (11.01, 12.70, "jag_air_assets/panas.jpg", 60, 990, 440, -2.5),  # "air panas sampai 12 jam"
    (15.62, 16.62, "jag_air_assets/desain.jpg", 60, 990, 460, 3.0),  # "desain sangat menarik"
]
BIG_WORDS = []  # "menarik" di y≈340 tutup mata (muka tinggi di hujung) -> buang
COVERS = [  # at = masa video ASAL
    dict(at=27.2, name="Jag Air", points=["2.5 liter", "Tak tumpah", "Panas 12 jam"], text_up=-560),  # jag di dada, muka atas -> teks bawah
    dict(at=26.0, name="Jag Air", points=["Tekan, air keluar", "Sejuk 24 jam", "Desain menarik"], text_up=-560),
]
CTA = dict(title="menarik", title_at=16.64, title_y=1240, card_at=16.90, card_y=1460,
           card_label="Jag Air", name="Jag Air 2.5 Liter", tags="2.5 liter · tak tumpah · tahan panas",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
