# Seluar trek anak sekolah (Drive 1rXhib1GBl64HA14ENcxvc3TaQrrmJcUj) — RAW = raw_noplate.mp4 (plate 2 kereta latar dikaburkan)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 2.42),    # panggil anak datang, sebelum "Tengok"
    (24.95, 25.30),  # "okey"
]
SRC_END = 31.80       # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 26.35             # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 680       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760; berdiri + kerap tunduk lihat produk: 740); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # kuning – kapsyen jatuh atas seluar hitam, biru-ungu susah dibaca
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # bilik dinding kuning (auto pudar) -> {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

W_ = lambda *ws: list(ws)
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)]) — 1–3 perkataan
    (0.56, W_(("Tengok", 0.06, False))),
    (1.44, W_(("aku beli", 0.56, False), ("seluar", 0.92, True), ("ni", 1.26, False))),
    (2.32, W_(("ke", 1.44, False), ("anak", 1.74, True), ("aku", 1.94, False))),
    (2.96, W_(("untuk dia", 2.32, False), ("pakai", 2.72, False))),
    (3.90, W_(("sekolah", 2.96, True), ("nanti", 3.36, False))),
    (5.45, W_(("Ini baru", 3.96, False), ("cuba", 4.38, False), ("pakai", 4.68, False))),
    (6.85, W_(("Sangat", 5.52, False), ("selesa", 5.82, True))),
    (8.36, W_(("Dia punya", 6.90, False), ("getah", 7.20, True), ("tebal", 7.62, True))),
    (9.64, W_(("Poket", 8.42, True), ("masuk", 8.74, False), ("tangan dia", 9.06, False))),
    (10.68, W_(("Poket", 9.70, True), ("tengok", 10.22, False))),
    (11.62, W_(("sangat", 10.68, False), ("dalam", 10.92, True))),
    (12.60, W_(("Kanan", 11.70, True), ("dan", 11.90, False), ("kiri", 12.06, True))),
    (13.64, W_(("ada", 12.66, False), ("poket", 12.74, True))),
    (14.68, W_(("Belah", 13.70, False), ("belakang", 13.86, True), ("pun", 14.26, False))),
    (15.68, W_(("ada", 14.72, False), ("poket", 14.80, True), ("lagi", 15.22, False))),
    (16.72, W_(("siap", 15.74, False), ("berzip", 15.94, True), ("lagi", 16.34, False))),
    (18.28, W_(("Letak duit", 16.78, False), ("lagi", 17.44, False), ("selamat", 17.74, True))),
    (19.06, W_(("Dia", 18.34, False), ("tak jatuh", 18.40, True))),
    (20.80, W_(("Ada", 19.12, False), ("pelbagai", 19.28, True), ("saiz", 19.68, True))),
    (22.38, W_(("Mana-mana", 20.90, False), ("yang tengah", 21.28, False), ("nak cari", 21.70, False))),
    (23.06, W_(("seluar", 22.44, True), ("trek", 22.58, True), ("untuk", 22.74, False))),
    (24.12, W_(("anak", 23.06, True), ("sekolah", 23.28, True), ("tu", 23.74, False))),
    (25.06, W_(("masih", 24.20, False), ("sempat", 24.42, True), ("lagi", 24.82, False))),
    (25.56, W_(("berminat", 25.06, False))),
    (26.35, W_(("dapatkan", 25.56, False), ("di beg kuning", 25.92, True))),
]
HOOK = dict(end=3.92, y=100, kicker="seluar trek anak", title="sekolah",
            options=[("Untuk anak", "01"), ("Pakai sekolah", "02")], select_at=[1.74, 2.96])
SECTIONS = [
    (3.92, 8.40, "kelebihan", "1 / 3", "selesa dipakai"),
    (8.40, 13.68, "kelebihan", "2 / 3", "poket dalam"),
    (13.68, 24.12, "kelebihan", "3 / 3", "poket zip & banyak saiz"),
]
STICKERS = [
    (5.82, 8.32, "sangat selesa ✓", 50, 260, 2.0),
    (7.20, 8.32, "getah tebal ✓", 80, 340, -1.5),
    (10.92, 13.60, "poket dalam ✓", 50, 260, 2.0),
    (12.06, 13.60, "kanan & kiri ✓", 80, 340, -1.5),
    (15.94, 19.04, "ada zip ✓", 50, 260, 2.0),
    (17.74, 19.04, "duit selamat ✓", 80, 340, -1.5),
    (18.40, 19.04, "tak jatuh ✓", 110, 420, 1.5),
    (19.28, 24.04, "pelbagai saiz ✓", 50, 260, 2.0),
    (23.06, 24.04, "anak sekolah ✓", 80, 340, -1.5),
]
CIRCLES = []
COVERS = [  # at = masa video ASAL (raw_noplate.mp4)
    dict(at=27.1, name="Seluar Trek Sekolah", points=["Getah tebal", "Poket dalam", "Pelbagai saiz"]),
    dict(at=22.9, name="Seluar Trek Sekolah", points=["Poket belakang", "Siap berzip", "Duit selamat"]),
]
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="trek", title_at=24.20, title_y=230, card_at=24.42, card_y=1460,
           card_label="Seluar Trek", name="Seluar Trek Sekolah", tags="selesa · poket zip · banyak saiz",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
PLATES = [  # tools/blur_plate_manual.py – (lebar, tinggi, [(masa ASAL, pusat x, pusat y), …]) satu baris setiap kemunculan plate
 (84,34,[(16.45,655,332),(16.6,662,331),(16.7,674,333),(16.8,682,333),(16.95,690,345)]),
 (64,36,[(18.25,362,552),(18.4,383,549),(18.5,384,547),(18.6,381,545),(18.8,370,543)]),
 (84,36,[(22.45,565,490),(22.55,552,482),(22.7,506,475),(22.85,480,473),(23.0,488,445),(23.15,498,433),(23.2,506,430),(23.28,518,425),(23.36,532,420),(23.42,545,418)]),
 (84,36,[(23.72,585,398),(23.82,600,389),(23.9,611,383),(23.94,619,380),(24.02,618,386),(24.14,597,397),(24.2,580,416),(24.24,560,430),(24.32,530,450)]),
 (64,36,[(25.53,82,596),(25.6,80,590),(25.7,79,579),(25.8,75,567),(25.9,69,561),(26.0,57,558),(26.1,42,558),(26.3,15,562)]),
 (56,36,[(31.2,60,600),(31.55,62,592),(32.1,66,584)]),
]
