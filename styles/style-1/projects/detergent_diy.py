# Laundry Detergent DIY Kit Cozy (Drive 1l4I6slVE3LAxeLgq312eKHdS1rwDfARO) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.68, 4.12),   # bunyi/"haa" selepas "kit"
    (7.98, 8.60),   # "aa"
    (9.15, 10.25),  # "aa"
    (10.90, 11.95), # "untuk..." tak habis (ambil yang kedua)
    (13.75, 14.12), # "haa" sebelum "daripada"
    (15.32, 16.53), # "haa, okay, haa" selepas "Cozy"
    (21.56, 22.07), # "haa" sebelum "semua"
    (24.28, 25.06), # "okay"
]
SRC_END = 29.88        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.5         # tangan + produk (muka hanya di hujung)

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 21.96            # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 680       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
SFX_WHOOSH = "drop"   # produk sabun basuh
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.26, W_(("Laundry", 0.00, False), ("detergent", 0.68, True))),
    (2.60, W_(("DIY", 1.26, True), ("kit", 1.94, True))),
    (3.48, W_(("Belah", 2.70, False), ("belakang", 2.88, False), ("ni", 3.20, False))),
    (4.88, W_(("siap", 3.48, False), ("bagi", 3.78, False), ("panduan", 4.30, True))),
    (6.06, W_(("cara", 4.88, False), ("nak", 5.58, False), ("buat", 5.82, True))),
    (7.34, W_(("Ini", 6.08, False), ("adalah", 6.36, False), ("sabun", 6.78, True))),
    (8.74, W_(("untuk", 7.34, False), ("basuh", 7.70, False), ("pakaian", 8.14, True))),
    (10.36, W_(("daripada", 8.74, False), ("Cozy", 9.52, True))),
    (11.64, W_(("Nak", 10.40, False), ("buat", 10.56, False), ("sangat senang", 10.82, True))),
    (12.88, W_(("Kita", 12.16, False), ("ikut", 12.48, False))),
    (13.74, W_(("panduan", 12.88, True), ("yang", 13.48, False))),
    (15.30, W_(("diberi", 13.74, False), ("kat", 14.08, False), ("belakang", 14.24, True))),
    (15.98, W_(("Semua", 15.42, False), ("segala", 15.56, False))),
    (16.54, W_(("bahan-bahan", 15.98, True))),
    (17.50, W_(("sudah", 16.54, False), ("diberi", 16.92, True))),
    (18.54, W_(("Dengan", 17.54, False), ("adanya", 17.82, False), ("ni", 18.14, False))),
    (19.88, W_(("dapat", 18.54, False), ("menjimatkan", 18.82, False), ("kos", 19.62, True))),
    (20.62, W_(("Berminat?", 19.88, False))),
    (21.96, W_(("dapatkan", 20.62, False), ("beg", 21.00, True), ("kuning", 21.14, True))),
]
HOOK = dict(end=6.06, y=100, kicker="sabun basuh", title="DIY",
            options=[("Laundry detergent", "01"), ("DIY kit", "02")], select_at=[0.0, 1.26])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.08, 11.64, "kelebihan", "1 / 3", "senang buat sendiri"),
    (12.16, 17.44, "kelebihan", "2 / 3", "panduan & bahan lengkap"),
    (17.54, 19.88, "kelebihan", "3 / 3", "jimat kos"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (7.70, 11.6, "basuh pakaian", 50, 250, 2.0),
    (10.82, 11.6, "sangat senang ✓", 80, 320, -1.5),
    (12.88, 17.4, "panduan di belakang ✓", 50, 250, 2.0),
    (15.98, 17.4, "semua bahan ada ✓", 80, 320, -1.5),
]
CIRCLES = []
BIG_WORDS = []  # "jimat." (top 230) kena muka di hujung → tiada
COVERS = [  # at = masa video ASAL
    dict(at=15.0, name="Laundry Detergent DIY Kit", points=["Buat sendiri", "Bahan lengkap", "Jimat kos"]),
    dict(at=6.5, name="Laundry Detergent DIY Kit", points=["Panduan di belakang", "Senang buat", "Jimat kos"]),
]
CTA = dict(title="jimat", title_at=19.88, title_y=440, card_at=20.0, card_y=1460,  # muka di atas, produk paras pinggang
           card_label="Detergent DIY Kit", name="Laundry Detergent DIY Kit", tags="buat sendiri · bahan lengkap · jimat kos",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
