# Full face mask (Drive 1dtdoAFMcfRNeoh2jTAfhfXU4CIlmsAOx) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.25, 4.92),    # "ah ini" – ulang, ambil "mask ini, full mask"
    (6.45, 7.05),    # "okey"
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
END = 24.86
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
    (8.00, [("dekat", 7.50, False), ("sikit", 7.62, False)]),
    (9.30, [("dia", 8.22, False), ("berlubang", 8.38, True), ("sikit", 8.92, False)]),
    (9.80, [("Jadi", 9.36, False)]),
    (10.62, [("untuk", 9.82, False), ("pernafasan", 9.92, False)]),
    (11.40, [("lebih", 10.64, False), ("selesa", 10.80, True)]),
    (12.76, [("Untuk", 11.70, False), ("bahagian", 11.86, False), ("muka", 12.20, True)]),
    (14.02, [("bahagian", 13.00, False), ("mata", 13.26, True), ("kita", 13.66, False)]),
    (14.84, [("dia", 14.20, False), ("ada", 14.28, False), ("tali", 14.44, True)]),
    (15.30, [("macam", 14.92, False), ("ni", 15.14, False)]),
    (16.62, [("Jadi", 15.36, False), ("boleh", 15.82, False), ("tarik", 16.00, True)]),
    (17.80, [("untuk", 16.60, False), ("ketatkan", 17.10, True)]),
    (18.64, [("Material", 17.86, True), ("dia", 18.26, False)]),
    (19.62, [("sangat", 18.62, False), ("selesa", 19.10, True)]),
    (20.46, [("sangat", 19.78, False), ("lembut", 20.02, True)]),
    (21.16, [("dia", 20.56, False), ("sejuk", 20.70, True)]),
    (22.20, [("tak", 21.32, False), ("panas", 21.44, True)]),
    (23.12, [("Berminat", 22.50, False), ("dengan", 22.90, False)]),
    (24.14, [("full", 23.10, False), ("face", 23.36, False), ("mask", 23.64, True)]),
    (24.86, [("klik", 24.32, False), ("beg", 24.40, True), ("kuning", 24.56, True)]),
]
HOOK = dict(end=7.44, y=100,
            kicker="full face mask paling", title="sesuai",
            options=[("Pernafasan", "01"), ("Hidung", "02"), ("Mulut", "03")], select_at=[5.68, 6.50, 7.10])
SECTIONS = [  # (mula, tamat, "kelebihan", "1 / 3", subtajuk)
    (7.44, 11.50, "kelebihan", "1 / 3", "pernafasan selesa"),
    (11.50, 17.82, "kelebihan", "2 / 3", "boleh ketatkan"),
    (17.82, 22.30, "kelebihan", "3 / 3", "material"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.38, 11.45, "berlubang ✓", 50, 260, 2.0),
    (10.80, 11.45, "lebih selesa ✓", 80, 340, -1.5),
    (14.44, 17.78, "ada tali ✓", 720, 260, 2.0),
    (16.00, 17.78, "boleh tarik ✓", 700, 340, -1.5),
    (17.10, 17.78, "ketat ✓", 760, 420, 1.5),
    (19.10, 22.25, "selesa ✓", 50, 260, 2.0),
    (20.02, 22.25, "lembut ✓", 80, 340, -1.5),
    (20.70, 22.25, "sejuk, tak panas ✓", 110, 420, 1.5),
]
CIRCLES = []
COVERS = [
    dict(at=4.6, name="Full Face Mask", points=["Selesa bernafas", "Boleh ketatkan", "Sejuk"]),
    dict(at=29.0, name="Full Face Mask", points=["Lembut", "Sejuk", "Tak panas"]),
]
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="sesuai",
           title_at=22.30, title_y=200, card_at=22.50, card_y=1460,
           card_label="Full Face Mask", name="Full Face Mask", tags="selesa · lembut · sejuk",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
