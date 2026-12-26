# Jag air Tyeso 2500 ml (Drive 185YJSy3fHcjy1UZ_7c2EUyykF2Mudmwu) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.27, 2.79),    # bunyi pendek selepas "Tyeso"
    (5.15, 6.55),    # "aa, dia ada" ayat tak habis
    (11.38, 12.20),  # "nak…" ayat tak habis sebelum "terbalik"
    (18.24, 20.95),  # bunyi + "ya aku ni" tak jelas sebelum "saiz dia"
    (24.93, 27.98),  # "belah dalam" cubaan pertama + buka penutup
    (30.90, 32.10),  # "okey" sebelum "penutupnya"
    (36.33, 43.00),  # ulangan "jadi dia lebih kedap…" + "sangat lama ketahanan air panas dia" pertama
    (48.03, 49.77),  # "berminat dengan" cubaan pertama
]
SRC_END = 52.62        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 32.86             # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 900       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760; berdiri + kerap tunduk lihat produk: 740); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # biru tenggelam atas baju merah/penutup hitam; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # bilik dinding kuning (auto pudar) -> {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)]) — masa SELEPAS potong
    (0.64, [("Jag", 0.04, False), ("air", 0.34, False)]),
    (1.82, [("daripada", 0.64, False), ("Tyeso", 1.04, True)]),
    (2.64, [("Spesialnya", 1.82, False)]),
    (4.0, [("tengok", 2.64, False), ("boleh", 2.92, False), ("pusing", 3.27, True)]),
    (4.8, [("Di", 4.0, False), ("bawah", 4.22, False), ("ni", 4.68, False)]),
    (6.12, [("macam", 4.8, False), ("roda", 5.0, True), ("dia", 5.5, False)]),
    (6.67, [("Senang", 6.12, False), ("nak", 6.46, False)]),
    (7.82, [("pusing", 6.67, True), ("ke sana", 6.99, False)]),
    (8.85, [("nak", 7.82, False), ("pusing", 7.99, True), ("ke sini", 8.24, False)]),
    (9.6, [("Terbalik", 8.85, False)]),
    (10.5, [("dia", 9.6, False), ("tak tumpah", 9.76, True)]),
    (11.03, [("Kalau", 10.5, False), ("nak", 10.72, False)]),
    (11.72, [("tuang", 11.03, False), ("air", 11.28, False)]),
    (12.44, [("kita", 11.72, False), ("tekan", 11.94, True), ("kat", 12.28, False)]),
    (13.36, [("picu", 12.44, False), ("dia", 12.84, False), ("ni", 13.06, False)]),
    (14.35, [("baru", 13.36, False), ("air", 13.62, False), ("keluar", 13.82, True)]),
    (15.0, [("Saiz", 14.35, False), ("dia", 14.67, False)]),
    (16.97, [("2500 ml", 15.0, True)]),
    (18.32, [("Ada", 16.97, False), ("pelbagai", 17.22, False), ("warna", 17.69, True)]),
    (18.68, [("Kita", 18.32, False), ("tengok", 18.44, False)]),
    (19.4, [("belah", 18.68, False), ("dalam", 18.92, True)]),
    (20.02, [("Tengok", 19.4, False)]),
    (20.8, [("stainless", 20.02, True), ("steel", 20.5, True)]),
    (21.43, [("Penutup", 20.8, False), ("dia", 21.28, False)]),
    (22.48, [("dia", 21.43, False), ("getah", 21.56, True), ("macam ni", 21.96, False)]),
    (23.51, [("Jadi", 22.48, False), ("kedap", 22.9, True)]),
    (24.43, [("udara", 23.51, False), ("panas", 23.88, True)]),
    (25.03, [("udara", 24.43, False), ("sejuk", 24.73, True)]),
    (25.62, [("Sangat", 25.03, False), ("lama", 25.4, True)]),
    (26.6, [("ketahanan", 25.62, False), ("dia", 26.22, False)]),
    (27.41, [("Untuk", 26.6, False), ("air", 26.84, False), ("panas", 27.01, True)]),
    (28.21, [("12", 27.41, True), ("jam", 27.68, True)]),
    (29.11, [("Untuk", 28.21, False), ("air", 28.46, False), ("sejuk", 28.6, True)]),
    (30.03, [("24", 29.11, True), ("jam", 29.66, True)]),
    (30.87, [("Berminat", 30.03, False), ("dengan", 30.46, False)]),
    (31.9, [("jag", 30.87, False), ("air", 31.26, False), ("ini", 31.54, False)]),
    (32.22, [("dapatkan", 31.9, False)]),
    (32.86, [("di beg", 32.22, True), ("kuning", 32.42, True)]),
]
HOOK = dict(end=8.8, y=100,
            kicker="jag air boleh", title="pusing",
            options=[("Pusing ke sana", "01"), ("Pusing ke sini", "02")], select_at=[6.67, 7.99])
SECTIONS = [
    (8.8, 14.32, "kelebihan", "1 / 4", "tak tumpah"),
    (14.32, 18.32, "kelebihan", "2 / 4", "saiz besar"),
    (18.32, 24.98, "kelebihan", "3 / 4", "stainless steel"),
    (24.98, 30.01, "kelebihan", "4 / 4", "tahan lama"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (9.76, 10.62, "tak tumpah ✓", 50, 260, 2.0),
    (11.94, 14.26, "tekan picu ✓", 720, 260, 2.0),
    (15.0, 18.26, "2500 ml ✓", 50, 260, 2.0),
    (17.22, 18.26, "pelbagai warna ✓", 80, 340, -1.5),
    (20.02, 24.92, "stainless steel ✓", 50, 260, 2.0),
    (21.56, 24.92, "penutup getah ✓", 80, 340, -1.5),
    (22.9, 24.92, "kedap udara ✓", 50, 420, 1.5),
    (27.41, 29.95, "panas 12 jam ✓", 680, 260, 2.0),
    (29.11, 29.95, "sejuk 24 jam ✓", 700, 340, -1.5),
]
CIRCLES = []
COVERS = [
    dict(at=14.0, name="Jag Air Tyeso", points=["Boleh pusing", "2500 ml", "Tak tumpah"], text_up=-560),
    dict(at=49.88, name="Jag Air Tyeso", points=["Stainless steel", "Panas 12 jam", "Sejuk 24 jam"], text_up=-560),
]
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="pusing",
           title_at=30.01, title_y=200, card_at=30.46, card_y=1460,
           card_label="Jag Air Tyeso", name="Jag Air Tyeso", tags="2500 ml · tak tumpah · boleh pusing",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
