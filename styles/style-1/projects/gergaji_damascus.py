# Gergaji lipat Damascus (Drive 1Qt6QEtm1ZwTwiV2eVaxbwyLhWs7X7zF1) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.12),    # "aaa"
    (4.48, 5.30),    # ulangan "boleh buka"
    (17.85, 18.30),  # "okay"
    (22.70, 23.10),  # "okay"
    (25.05, 25.35),  # "okay"
    (13.25, 13.43),  # "okay" sebelum "sangat kuat"
    (24.66, 24.86),  # "okay" sebelum "pemegang"
    (32.45, 32.67),  # "okay" selepas "sangat tajam"
    (41.25, 42.20),  # cubaan pertama "berminat dengan"
    (44.15, 45.50),  # cubaan pertama "gergaji" (tergagap)
]
SRC_END = 49.4        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 34.67            # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 900       # duduk, muka rendah — atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.94, W_(("Mata", 0.00, False), ("dia", 0.56, False), ("boleh buka", 0.76, True))),
    (3.10, W_(("Tengok", 1.94, False), ("aku", 2.16, False), ("buka", 2.38, True))),
    (3.74, W_(("Senang", 3.10, True), ("nak", 3.52, False))),
    (5.22, W_(("simpan", 3.74, True), ("ke apa", 4.44, False), ("semua", 4.58, False))),
    (6.08, W_(("Dia", 5.22, False), ("boleh", 5.36, False), ("lipat", 5.56, True))),
    (7.28, W_(("nak", 6.08, False), ("pasang", 6.40, False), ("balik", 6.74, True))),
    (8.04, W_(("Macam", 7.28, False), ("tu", 7.42, False), ("saja", 7.64, False))),
    (8.88, W_(("Dia", 8.04, False), ("ada", 8.18, False), ("klik", 8.30, False))),
    (9.58, W_(("Sangat", 8.88, False), ("kuat", 9.14, True))),
    (10.50, W_(("Ini", 9.58, False), ("Damascus", 9.86, True))),
    (11.76, W_(("stainless", 10.50, True), ("steel", 10.88, True))),
    (12.90, W_(("Gergaji", 11.76, False), ("tangan", 12.10, True))),
    (14.00, W_(("Nak", 12.90, False), ("cuci", 13.04, False), ("kebun", 13.38, True))),
    (14.82, W_(("Nak", 14.00, False), ("gotong-royong", 14.20, True))),
    (16.40, W_(("sekitar", 14.82, False), ("perumahan", 15.20, False))),
    (17.24, W_(("Sangat", 16.40, False), ("sesuai", 16.54, True))),
    (18.70, W_(("Siap", 17.24, False), ("bagi", 17.42, False), ("sarung", 17.72, True))),
    (19.38, W_(("Pemegang", 18.70, False), ("pun", 19.14, False))),
    (20.68, W_(("sangat", 19.38, False), ("selesa", 19.82, True))),
    (21.24, W_(("Dekat", 20.68, False))),
    (22.48, W_(("Tengok", 21.24, False), ("mata", 21.58, False), ("dia", 22.00, False))),
    (23.38, W_(("Lain", 22.48, False), ("pada", 22.66, False), ("lain", 22.88, True))),
    (24.54, W_(("Sangat", 23.38, False), ("tajam", 23.74, True))),
    (25.34, W_(("Sarung", 24.54, True), ("ni", 24.98, False))),
    (26.26, W_(("lepas", 25.34, False), ("guna", 25.68, False))),
    (27.70, W_(("kita", 26.26, False), ("boleh", 26.42, False), ("simpan", 26.62, True))),
    (28.22, W_(("Selamat", 27.70, True))),
    (29.36, W_(("Siap", 28.22, False), ("ada", 28.50, False), ("safety lock", 28.74, True))),
    (30.06, W_(("lagi", 29.36, False), ("kat", 29.62, False), ("sini", 29.80, False))),
    (31.08, W_(("Berminat", 30.06, False), ("dengan", 30.60, False))),
    (32.56, W_(("gergaji", 31.08, False), ("Damascus", 31.88, True))),
    (33.44, W_(("stainless", 32.56, False), ("steel", 32.82, False), ("ni", 33.12, False))),
    (34.67, W_(("dapatkan", 33.44, False), ("di beg", 33.82, True), ("kuning", 34.02, True))),
]
HOOK = dict(end=7.90, y=100, kicker="gergaji tangan", title="lipat",
            options=[("Buka", "01"), ("Simpan", "02"), ("Lipat", "03")], select_at=[0.76, 3.74, 5.56])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (8.04, 12.70, "kelebihan", "1 / 3", "sangat kuat"),
    (12.90, 17.15, "kelebihan", "2 / 3", "sangat sesuai"),
    (21.24, 24.40, "kelebihan", "3 / 3", "sangat tajam"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (9.86, 12.60, "Damascus ✓", 50, 250, 2.0),
    (10.50, 12.60, "stainless steel ✓", 80, 320, -1.5),
    (13.04, 17.05, "cuci kebun ✓", 50, 260, 2.0),
    (14.20, 17.05, "gotong-royong ✓", 80, 340, -1.5),
    (17.72, 20.50, "siap sarung ✓", 50, 250, 2.0),
    (19.14, 20.50, "pemegang selesa ✓", 80, 320, -1.5),
    (22.48, 24.40, "lain pada lain", 50, 250, 2.0),
    (26.62, 27.60, "simpan dalam sarung ✓", 50, 250, 2.0),
    (28.74, 29.95, "safety lock ✓", 50, 250, 2.0),
]
CIRCLES = []
BIG_WORDS = [(27.70, 28.60, "selamat", True)]
COVERS = [  # at = masa video ASAL
    dict(at=4.0, name="Gergaji Lipat Damascus", points=["Sangat kuat", "Sangat tajam", "Safety lock"]),
    dict(at=29.5, name="Gergaji Lipat Damascus", points=["Stainless steel", "Siap sarung", "Boleh lipat"]),
]
CTA = dict(title="lipat", title_at=30.06, title_y=230, card_at=30.40, card_y=1460,
           card_label="Gergaji Lipat", name="Gergaji Damascus", tags="kuat · tajam · safety lock",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
