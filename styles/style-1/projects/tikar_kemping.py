# Tikar kemping / berkelah waterproof (Drive 1nmnwQ2oCGGBxcdv7-cv3AhBguKm93aDl). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 0.76),     # "haa" sebelum "tikar"
    (2.32, 2.67),    # "haa" sebelum "dia waterproof"
    (3.48, 4.30),    # jeda + "haa" sebelum "hujan"
    (8.77, 9.755),   # "okay, haa" sebelum "nak pergi kemping"
    (14.42, 14.80),  # jeda
    (16.72, 18.07),  # "okay, haa" sebelum "dengan saiz"
    (20.62, 20.98),  # "haa" sebelum "kita lipat"
    (22.88, 23.64),  # "haa" sebelum "kita lekatkan"
    (24.72, 25.60),  # "okay, haa" sebelum "nak buat hidangan"
    (28.22, 28.69),  # "okay" sebelum "sangat luas"
    (29.32, 29.86),  # jeda
    (32.12, 32.68),  # jeda sebelum "klik"
]
SRC_END = 33.36       # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.12        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 24.93             # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 800       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760; berdiri + kerap tunduk lihat produk: 740); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1480       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # bilik dinding kuning (auto pudar) -> {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)]) — masa SELEPAS potong
    (1.56, [("Tikar", 0.03, False), ("untuk", 0.60, False), ("kemping", 0.98, True)]),
    (2.40, [("Dia", 1.58, False), ("waterproof", 1.76, True)]),
    (4.00, [("Hujan,", 2.42, False), ("belah", 3.24, False), ("bawah", 3.54, True)]),
    (5.06, [("lantai", 4.02, False), ("basah", 4.49, True)]),
    (5.96, [("Belah", 5.08, False), ("atas", 5.35, True), ("ni", 5.57, False)]),
    (6.74, [("dia", 5.98, False), ("tak basah", 6.11, True)]),
    (7.95, [("Nak", 6.76, False), ("pergi", 6.87, False), ("kemping,", 7.13, True)]),
    (8.74, [("nak", 7.97, False), ("pergi", 8.09, False), ("berkelah", 8.29, True)]),
    (9.75, [("kat", 8.75, False), ("tepi", 8.93, False), ("sungai,", 9.13, True)]),
    (10.33, [("tepi", 9.77, False), ("pantai", 9.93, True)]),
    (11.40, [("bersama", 10.35, False), ("keluarga", 10.73, True)]),
    (12.15, [("Sangat", 11.42, False), ("selesa", 11.71, True)]),
    (13.28, [("menggunakan", 12.17, False), ("tikar", 12.67, False), ("ni", 13.13, False)]),
    (14.09, [("Dengan", 13.30, False), ("saiz", 13.57, False), ("besar", 13.77, True)]),
    (14.64, [("macam", 14.11, False), ("ni,", 14.33, False)]),
    (15.86, [("nak simpan", 14.67, False), ("pun", 15.31, False), ("senang", 15.43, True)]),
    (16.76, [("Kita", 15.88, False), ("lipat", 16.05, True), ("ni,", 16.51, False)]),
    (17.72, [("dia", 16.78, False), ("ada", 16.85, False), ("pelekat dia", 16.97, True)]),
    (18.78, [("kita", 17.78, False), ("lekatkan", 17.97, True), ("saja", 18.51, False)]),
    (19.95, [("Nak", 18.86, False), ("buat", 19.17, False), ("hidangan", 19.41, True)]),
    (20.88, [("bersama", 19.97, False), ("keluarga", 20.37, True)]),
    (21.42, [("kat", 20.89, False), ("sini,", 21.07, False)]),
    (22.10, [("sangat", 21.45, False), ("luas", 21.69, True)]),
    (23.40, [("Berminat", 22.12, False), ("dengan", 22.51, False), ("tikar", 23.05, False)]),
    (24.38, [("untuk", 23.43, False), ("kemping", 23.75, True), ("ini,", 24.14, False)]),
    (24.93, [("klik", 24.40, False), ("beg", 24.55, True), ("kuning", 24.67, True)]),
]
HOOK = dict(end=6.74, y=1190, kicker="tikar kemping", title="waterproof",  # muka tinggi (0–6 s) → tajuk atas tikar, bawah kapsyen
            options=[("Bawah: basah", "01"), ("Atas: tak basah", "02")], select_at=[3.24, 5.35])
SECTIONS = [
    (6.74, 13.28, "kelebihan", "1 / 3", "kemping & berkelah"),
    (13.28, 18.80, "kelebihan", "2 / 3", "senang simpan"),
    (18.80, 22.10, "kelebihan", "3 / 3", "sangat luas"),
]
STICKERS = [
    (8.93, 11.38, "tepi sungai ✓", 50, 250, -2.0),
    (9.77, 11.38, "tepi pantai ✓", 80, 330, 1.5),
    (11.71, 13.22, "sangat selesa ✓", 50, 250, -2.0),
    (13.77, 15.84, "saiz besar ✓", 50, 250, -2.0),
    (16.05, 18.74, "lipat ✓", 50, 250, -2.0),
    (16.97, 18.74, "ada pelekat ✓", 80, 330, 1.5),
    (19.41, 22.05, "buat hidangan ✓", 50, 250, -2.0),
    (20.37, 22.05, "keluarga ✓", 80, 330, 1.5),
]
CIRCLES = []
COVERS = [  # A: pandang kamera + angkat tikar (CTA); B: tunjuk pelekat masa lipat (teks di bawah pelekat)
    dict(at=32.9, name="Tikar Kemping", points=["Waterproof", "Saiz besar", "Senang simpan"]),
    dict(at=22.3, name="Tikar Kemping", points=["Boleh lipat", "Ada pelekat", "Senang simpan"], text_up=-480),
]
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="luas", title_at=22.10, title_y=200, card_at=22.55, card_y=1460,
           card_label="Tikar Kemping", name="Tikar Kemping", tags="waterproof · luas · pelekat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
