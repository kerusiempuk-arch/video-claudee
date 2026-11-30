# Lampu kecemasan (Drive 1MSfgm9FfzLxT0cIOLZlZanVCxPs-oU7M) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (7.25, 7.62),  # "okey"
    (11.95, 13.15),  # "okey"
    (22.35, 23.40),  # "okey"
    # (mula, tamat),  # "aaa" / "okay" / ulangan pertama / ayat tak habis
]
SRC_END = 35.6        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka)

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 28.89
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.14, W_(("Lampu", 0.00, False), ("ni", 0.66, False))),
    (1.96, W_(("sangat", 0.82, False), ("sesuai", 1.14, True))),
    (3.14, W_(("dijadikan", 1.74, False), ("sebagai", 2.42, False))),
    (4.34, W_(("lampu", 2.76, False), ("kecemasan", 3.14, True))),
    (5.72, W_(("Sekiranya", 4.34, False), ("tiada", 4.76, False), ("elektrik", 5.10, True))),
    (6.94, W_(("boleh", 5.72, False), ("pakai", 5.90, False), ("lampu ni", 6.26, True))),
    (8.00, W_(("Cas", 6.94, True), ("sekali", 7.08, False), ("saja", 7.50, False))),
    (9.82, W_(("bateri", 8.00, False), ("tahan", 8.96, False), ("lama", 9.24, True))),
    (11.34, W_(("Tak payah", 9.82, False), ("pakai", 10.48, False), ("wire", 10.64, True))),
    (12.86, W_(("Pakai", 11.34, False), ("lilin", 11.50, True), ("pelita", 12.18, True))),
    (14.36, W_(("sangat", 12.86, False), ("bahaya", 13.38, True))),
    (15.94, W_(("Pakai", 14.36, False), ("ni", 14.62, False), ("lagi", 14.96, False), ("senang", 15.26, True))),
    (17.50, W_(("Belah", 15.94, False), ("belakang", 16.04, False), ("ada", 16.82, False), ("magnet", 16.98, True))),
    (18.88, W_(("boleh", 17.66, False), ("lekat", 17.84, True), ("kat dinding", 18.18, False))),
    (20.32, W_(("Dia", 18.88, False), ("plastik", 19.28, True), ("saja", 19.84, False))),
    (21.58, W_(("Berbanding", 20.32, False), ("kalau", 20.80, False), ("kaca", 21.04, True))),
    (22.26, W_(("dia", 21.58, False), ("pecah", 21.74, True))),
    (23.00, W_(("Ada", 22.26, False), ("3", 22.42, True), ("mod", 22.72, True))),
    (23.82, W_(("Mod", 23.00, False), ("pertama", 23.14, True))),
    (24.60, W_(("mod", 23.82, False), ("kedua", 23.98, True))),
    (25.54, W_(("mod", 24.60, False), ("ketiga", 24.76, True))),
    (26.72, W_(("Ada", 25.54, False), ("pelbagai", 25.68, False), ("saiz", 26.10, True))),
    (27.70, W_(("Berminat?", 26.72, False), ("dapatkan", 27.30, False))),
    (28.89, W_(("di", 27.70, False), ("beg", 27.78, True), ("kuning", 27.95, True))),
]
HOOK = dict(end=6.84, y=100, kicker="lampu paling sesuai", title="kecemasan",
            options=[("Tiada elektrik?", "01"), ("Pakai lampu ni", "02")], select_at=[4.76, 5.90])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.94, 15.90, "kelebihan", "1 / 3", "cas sekali, tahan lama"),
    (15.94, 22.20, "kelebihan", "2 / 3", "magnet & badan plastik"),
    (22.26, 26.70, "kelebihan", "3 / 3", "3 mod, pelbagai saiz"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (7.08, 11.25, "cas sekali saja", 50, 260, 2.0),
    (8.36, 11.25, "bateri tahan lama", 80, 340, -1.5),
    (9.94, 11.25, "tak payah wire ✓", 110, 420, 1.5),
    (11.50, 12.84, "lilin ✗", 50, 260, 2.0),
    (12.18, 12.84, "pelita ✗", 80, 340, -1.5),
    (14.96, 15.88, "lagi senang ✓", 50, 260, 2.0),
    (16.98, 18.84, "magnet di belakang", 50, 260, 2.0),
    (17.84, 18.84, "lekat kat dinding ✓", 80, 340, -1.5),
    (19.28, 22.18, "plastik saja ✓", 50, 260, 2.0),
    (21.04, 22.18, "kaca? pecah ✗", 80, 340, -1.5),
    (23.14, 25.50, "mod 1", 50, 260, 2.0),
    (23.98, 25.50, "mod 2", 80, 340, -1.5),
    (24.76, 25.50, "mod 3", 110, 420, 1.5),
    (25.68, 26.68, "pelbagai saiz", 50, 260, 2.0),
]
CIRCLES = []
BIG_WORDS = [(12.86, 14.30, "bahaya", True)]
COVERS = [  # at = masa video ASAL
    dict(at=4.5, name="Lampu Kecemasan", points=["cas sekali", "ada magnet", "3 mod"]),
    dict(at=29.0, name="Lampu Kecemasan", points=["tahan lama", "tak payah wire", "3 mod"]),
]
CTA = dict(title="kecemasan", title_at=26.72, title_y=230, card_at=26.90, card_y=1180,
           card_label="Lampu kecemasan", name="Lampu Kecemasan", tags="cas sekali · magnet · 3 mod",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
