# Kasut berlubang (Drive 1l4ucmbElb9kpprc3GaMCbZaaTZ0qrLnk) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (7.26, 7.95),    # "okey"
    (12.80, 17.68),  # "okey" + cubaan pertama "bahagian tapak dia dekat semua, kalau ... hendur" (diulang)
    (29.45, 33.28),  # "dekat kolar-kolar semua" (kabur) + "baik"
    (35.40, 35.78),  # bunyi pendek sebelum "kalau kotor"
    (38.30, 41.42),  # "ya?" / "okay" / "aa" semasa pakai kasut
]
SRC_END = 48.60        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka)

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 31.98
CAPTION_Y = 680       # atas, paras dada
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.84, W_(("Tengok", 0.00, False))),
    (1.88, W_(("sangat", 0.86, False), ("selesa", 1.16, True))),
    (3.44, W_(("Aku", 1.90, False), ("pakai", 2.16, False), ("kasut ni", 2.50, False))),
    (4.56, W_(("untuk", 3.46, False), ("santai-santai", 3.74, True))),
    (6.00, W_(("pergi", 4.58, False), ("kedai", 4.84, True), ("ke apa", 5.34, False))),
    (6.84, W_(("sangat", 6.02, False), ("selesa", 6.28, True))),
    (8.00, W_(("Dia", 6.86, False), ("berlubang", 7.06, True))),
    (9.70, W_(("jadinya", 8.02, False), ("tak", 8.34, False), ("panas", 8.62, True))),
    (10.52, W_(("Pengudaraan", 9.74, True))),
    (11.44, W_(("lebih", 10.30, False), ("lancar", 10.54, True))),
    (12.80, W_(("Bahagian", 11.46, False), ("tapak", 11.70, False), ("dia", 12.18, False))),
    (13.86, W_(("tengok", 12.84, False), ("bunga", 13.12, True), ("dia", 13.56, False))),
    (14.74, W_(("sangat", 13.88, False), ("tebal", 14.14, True))),
    (15.42, W_(("anti-slip", 14.76, True))),
    (16.68, W_(("Jalan", 15.44, False), ("atas", 16.22, False), ("sini", 16.38, False))),
    (18.92, W_(("yang", 16.70, False), ("basah", 18.08, True))),
    (20.00, W_(("dia", 18.94, False), ("takkan", 19.16, False), ("licin", 19.48, True))),
    (21.64, W_(("Kita", 20.02, False), ("tengok", 20.34, False), ("belah dalam", 20.64, True))),
    (22.32, W_(("Yang", 21.66, False), ("dalam", 21.84, False))),
    (23.46, W_(("ada", 22.36, False), ("span", 22.52, True), ("macam ni", 22.84, False))),
    (24.08, W_(("Kalau", 23.48, False), ("kotor", 23.74, True))),
    (24.86, W_(("kita", 24.10, False), ("boleh", 24.28, False), ("buka", 24.48, True))),
    (26.02, W_(("dan", 24.86, False), ("kita", 25.08, False), ("cuci", 25.28, True))),
    (27.10, W_(("Tengok", 26.04, False), ("getah", 26.34, True), ("dia", 26.76, False))),
    (27.94, W_(("sangat", 27.12, False), ("selesa", 27.40, True))),
    (29.42, W_(("Berminat", 27.96, False), ("dengan", 28.72, False))),
    (30.90, W_(("kasut", 29.44, False), ("berlubang", 30.04, True), ("ni", 30.52, False))),
    (31.98, W_(("dapatkan", 30.92, False), ("beg", 31.44, True), ("kuning", 31.52, True))),
]
HOOK = dict(end=6.8, y=100, kicker="kasut paling", title="selesa",
            options=[("Santai-santai", "01"), ("Pergi kedai", "02")], select_at=[3.74, 4.84])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.86, 11.44, "kelebihan", "1 / 3", "berlubang, tak panas"),
    (11.44, 20.00, "kelebihan", "2 / 3", "tapak tebal, anti-slip"),
    (20.00, 26.02, "kelebihan", "3 / 3", "span dalam boleh cuci"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (7.06, 11.3, "berlubang", 50, 250, 2.0),
    (8.62, 11.3, "tak panas ✓", 80, 320, -1.5),
    (10.30, 11.3, "udara lancar ✓", 110, 390, 1.5),
    (13.12, 19.9, "bunga tapak tebal", 50, 250, 2.0),
    (14.76, 19.9, "anti-slip", 80, 320, -1.5),
    (19.16, 19.9, "takkan licin ✓", 110, 390, 1.5),
    (22.52, 25.9, "span dalam", 50, 250, 2.0),
    (24.48, 25.9, "boleh buka & cuci ✓", 80, 320, -1.5),
]
CIRCLES = []
BIG_WORDS = [(27.12, 27.94, "selesa", True)]
COVERS = [  # at = masa video ASAL
    dict(at=48.5, name="Kasut Berlubang", points=["tak panas", "anti-slip", "boleh cuci"]),
    dict(at=32.0, name="Kasut Berlubang", points=["tapak tebal", "anti-slip", "span dalam"]),
]
CTA = dict(title="berlubang", title_at=27.96, title_y=230, card_at=28.1, card_y=1180,
           card_label="Kasut Berlubang", name="Kasut Berlubang", tags="tak panas · anti-slip · boleh cuci",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
