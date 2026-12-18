# Full face mask (Drive 1dtdoAFMcfRNeoh2jTAfhfXU4CIlmsAOx) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# Plat kereta biru/perak (0.4–11.5 s) dikaburkan dulu: blur_plate_track.py --range 0.4:1.95 … --range 1.95:6.4 … --range 7.0:11.5 (seed dalam sejarah sesi) → raw_blur.mp4 sebagai RAW
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.25, 4.92),    # "ah ini" – ulang, ambil "mask ini, full mask"
    (6.45, 7.05),    # "okey"
    (10.80, 11.60),  # "dekatlah sikit" (owner: buang)
    (13.75, 14.31),  # "ha"
    (15.44, 15.74),  # "aa"
    (16.80, 17.90),  # "okey … ha"
    (20.30, 20.52),  # bunyi pendek
    (21.98, 22.25),  # "jadi, jadi" gagap
    (24.45, 27.52),  # "okey … ha dia punya …" (tak jelas) – sambung "material dia"
    (32.10, 32.45),  # "okeh"
    (33.45, 36.00),  # "full mou…" cubaan pertama – ambil ulangan "full face mask ini"
]
SRC_END = 38.0        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 24.26
CAPTION_Y = 960       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760; berdiri + kerap tunduk lihat produk: 740); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # bilik dinding kuning (auto pudar) -> {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

CAPTIONS = [  # masa SELEPAS dipotong
    (0.92, [("Pakai", 0.10, False)]),
    (1.86, [("untuk", 0.92, False), ("nak", 1.22, False), ("ride", 1.42, True)]),   # "nak buat ride"? – kurang jelas, tanya owner
    (3.14, [("sangat", 2.26, False), ("sesuai", 2.40, True)]),
    (3.86, [("Mask", 3.40, False), ("ini", 3.54, False)]),
    (4.40, [("full", 4.00, False), ("mask", 4.14, True)]),
    (6.20, [("Bahagian", 5.20, False), ("pernafasan", 5.68, True)]),
    (6.80, [("bahagian", 6.36, False), ("hidung", 6.50, True)]),
    (7.44, [("bahagian", 6.82, False), ("mulut", 7.10, True)]),
    (8.70, [("dia", 7.62, False), ("berlubang", 7.78, True), ("sikit", 8.32, False)]),
    (9.20, [("Jadi", 8.76, False)]),
    (10.02, [("untuk", 9.22, False), ("pernafasan", 9.32, False)]),
    (10.80, [("lebih", 10.04, False), ("selesa", 10.20, True)]),
    (12.16, [("Untuk", 11.10, False), ("bahagian", 11.26, False), ("muka", 11.60, True)]),
    (13.42, [("bahagian", 12.40, False), ("mata", 12.66, True), ("kita", 13.06, False)]),
    (14.24, [("dia", 13.60, False), ("ada", 13.68, False), ("tali", 13.84, True)]),
    (14.70, [("macam", 14.32, False), ("ni", 14.54, False)]),
    (16.02, [("Jadi", 14.76, False), ("boleh", 15.22, False), ("tarik", 15.40, True)]),
    (17.20, [("untuk", 16.00, False), ("ketatkan", 16.50, True)]),
    (18.04, [("Material", 17.26, True), ("dia", 17.66, False)]),
    (19.02, [("sangat", 18.02, False), ("selesa", 18.50, True)]),
    (19.86, [("sangat", 19.18, False), ("lembut", 19.42, True)]),
    (20.56, [("dia", 19.96, False), ("sejuk", 20.10, True)]),
    (21.60, [("tak", 20.72, False), ("panas", 20.84, True)]),
    (22.52, [("Berminat", 21.90, False), ("dengan", 22.30, False)]),
    (23.54, [("full", 22.50, False), ("face", 22.76, False), ("mask", 23.04, True)]),
    (24.26, [("klik", 23.72, False), ("beg", 23.80, True), ("kuning", 23.96, True)]),
]
HOOK = dict(end=7.44, y=100,
            kicker="full face mask paling", title="sesuai",
            options=[("Pernafasan", "01"), ("Hidung", "02"), ("Mulut", "03")], select_at=[5.68, 6.50, 7.10])
SECTIONS = [  # (mula, tamat, "kelebihan", "1 / 3", subtajuk)
    (7.44, 10.90, "kelebihan", "1 / 3", "pernafasan selesa"),
    (10.90, 17.22, "kelebihan", "2 / 3", "boleh ketatkan"),
    (17.22, 21.70, "kelebihan", "3 / 3", "material"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (7.78, 10.85, "berlubang ✓", 50, 260, 2.0),
    (10.20, 10.85, "lebih selesa ✓", 80, 340, -1.5),
    (13.84, 17.18, "ada tali ✓", 720, 260, 2.0),
    (15.40, 17.18, "boleh tarik ✓", 700, 340, -1.5),
    (16.50, 17.18, "ketat ✓", 760, 420, 1.5),
    (18.50, 21.65, "selesa ✓", 50, 260, 2.0),
    (19.42, 21.65, "lembut ✓", 80, 340, -1.5),
    (20.10, 21.65, "sejuk, tak panas ✓", 110, 420, 1.5),
]
CIRCLES = []
COVERS = [
    dict(at=23.5, name="Full Face Mask", points=["Selesa bernafas", "Boleh ketatkan", "Sejuk"], text_up=-380),
    dict(at=29.5, name="Full Face Mask", points=["Lembut", "Sejuk", "Tak panas"], text_up=-540),
]
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="sesuai",
           title_at=21.70, title_y=200, card_at=21.90, card_y=1460,
           card_label="Full Face Mask", name="Full Face Mask", tags="selesa · lembut · sejuk",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
