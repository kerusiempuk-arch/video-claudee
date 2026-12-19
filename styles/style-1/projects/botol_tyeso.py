# Water bottle Tyeso 1500 ml (Drive 1d1WYHZk6sIXTLP1xCztM72QsYt0Hqxtq) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.48, 4.78),    # "okay" sebelum "sangat sesuai"
    (5.65, 6.25),    # "okay" sebelum "ini water bottle"
    (10.18, 10.57),  # "terus-" gagap
    (11.30, 12.45),  # "okay" sebelum "saiz"
    (13.62, 14.21),  # "di aku ni" tak jelas sebelum "kapasiti"
    (19.45, 24.35),  # "berminat dengan water bottle daripada Tyeso ini" cubaan pertama
]
SRC_END = 28.10        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 18.61            # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 680       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760; berdiri + kerap tunduk lihat produk: 740); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # bilik dinding kuning (auto pudar) -> {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)]) — masa SELEPAS potong
    (1.04, [("Untuk", 0.00, False), ("kerja", 0.50, False)]),
    (2.52, [("seharian", 1.04, True), ("memang", 1.72, False), ("cukup", 2.08, False)]),
    (3.46, [("Ataupun", 2.52, False), ("nak", 2.84, False), ("bagi", 3.02, False)]),
    (4.30, [("ke", 3.32, False), ("anak", 3.46, False), ("sekolah", 3.62, True)]),
    (5.24, [("sangat", 4.34, False), ("sesuai", 4.48, True)]),
    (6.30, [("Ini", 5.28, False), ("water", 5.54, False), ("bottle", 5.94, False)]),
    (7.34, [("daripada", 6.30, False), ("Tyeso", 6.68, True)]),
    (8.16, [("Nak", 7.38, False), ("buka", 7.46, False)]),
    (8.60, [("tekan", 8.20, True), ("saja", 8.30, False)]),
    (9.20, [("terus", 8.60, False), ("buka", 8.70, True)]),
    (10.36, [("Saiz", 9.22, False), ("sangat", 9.42, False), ("besar", 9.74, True)]),
    (11.16, [("Kapasiti", 10.40, False), ("dia", 10.88, False)]),
    (12.60, [("1500 ml", 11.16, True)]),
    (13.96, [("Ada", 12.72, False), ("pelbagai", 12.84, False), ("warna", 13.24, True)]),
    (15.06, [("ada", 14.00, False), ("pelbagai", 14.12, False), ("saiz", 14.56, True)]),
    (16.26, [("Berminat", 15.10, False), ("dengan", 15.48, False), ("water", 15.84, False)]),
    (17.74, [("bottle", 16.26, False), ("daripada", 16.62, False), ("Tyeso", 17.00, True)]),
    (18.61, [("dapatkan", 17.76, False), ("di beg", 18.12, True), ("kuning", 18.42, True)]),
]
HOOK = dict(end=5.10, y=100,
            kicker="water bottle Tyeso", title="sesuai",
            options=[("Kerja seharian", "01"), ("Anak sekolah", "02")], select_at=[1.04, 3.46])
SECTIONS = [  # (mula, tamat, "kelebihan" atau "tip", "1 / 3", subtajuk)
    (5.10, 9.20, "kelebihan", "1 / 3", "tekan, terus buka"),
    (9.20, 12.60, "kelebihan", "2 / 3", "saiz besar"),
    (12.60, 15.06, "kelebihan", "3 / 3", "pilihan"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut) — muka di kiri atas dalam seksyen 1–2 → sticker ke kanan (x 720/760)
    (8.20, 9.15, "tekan saja ✓", 720, 260, 2.0),
    (8.70, 9.15, "terus buka ✓", 760, 340, -1.5),
    (9.74, 12.55, "saiz besar ✓", 720, 260, 2.0),
    (11.16, 12.55, "1500 ml ✓", 760, 340, -1.5),
    (13.24, 15.0, "pelbagai warna ✓", 50, 250, -2.0),
    (14.56, 15.0, "pelbagai saiz ✓", 80, 320, 1.5),
]
CIRCLES = []
COVERS = [  # A: pandang kamera + botol di dada (teks di bawah botol, -560); B: botol dipegang rendah (teks di bawah, -600)
    dict(at=16.6, name="Water Bottle Tyeso", points=["Tekan, terus buka", "1500 ml", "Pelbagai warna"], text_up=-560),
    dict(at=3.6, name="Water Bottle Tyeso", points=["Kerja seharian", "Anak sekolah", "Saiz besar"], text_up=-600),
]
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="sesuai",  # muka tinggi (tajuk 230 tutup mata) -> title_y=840, card_y=1460
           title_at=15.06, title_y=840, card_at=15.5, card_y=1460,
           card_label="Water Bottle Tyeso", name="Water Bottle Tyeso", tags="tekan buka · 1500 ml · pelbagai warna",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
