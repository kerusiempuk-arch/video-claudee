# Lampu suluh mini (Drive 1--J1IrwZ5bwzZtp0n5VhH_NnjsK1VBri) – RAW = raw_blur2.mp4 (plat kereta dikaburkan, blur_plate.py 2 pas: --ref 18 --box 228,1306,90,28 ; --ref 32 --box 5,1290,92,32 --anchor 27:0,1352,58,24 --anchor 38:50,1205,90,30 --min-score 0.7) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.76, 5.22),    # "lampu suluh, ataupun" ulangan
    (11.12, 11.30),  # bunyi pendek
    (16.95, 17.28),  # "okay"
    (24.30, 25.20),  # "okey"
    (27.37, 27.65),  # "aa"
    (30.86, 31.14),  # "okay" pendek
    (32.27, 32.79),  # bunyi pendek
    (44.05, 44.50),  # "biru merah" gagap – simpan yg lengkap
    (48.70, 64.45),  # "okey, kalau aku tutup... mana? di gelap ni, sini May" – jalan cari tempat gelap
    (70.30, 91.60),  # "dekat ... May", ulangan "dah matikan... florosan", "jauh... jangan lari"
]
SRC_END = 95.7        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka)

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 36.82            # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 680       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760); muka rendah dalam frame -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
BRIGHTEN = {"exposure": 0.45, "shadows": 0.25, "blacks": 0.08}  # auto 0.61 terlalu terang bila lampu menyala
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.90, W_(("Lampu", 0.00, False), ("suluh", 0.88, False), ("kecil", 1.22, True))),
    (3.60, W_(("ataupun", 1.92, False), ("lampu suluh", 2.36, False), ("mini", 2.96, True))),
    (4.54, W_(("Tengok,", 3.66, False), ("tak", 4.10, False), ("sampai", 4.30, False))),
    (5.44, W_(("satu", 4.56, False), ("jengkal", 4.86, True))),
    (6.40, W_(("Boleh", 5.48, False), ("zoom in", 5.74, True))),
    (7.26, W_(("boleh", 6.42, False), ("zoom out", 6.62, True))),
    (8.18, W_(("Kita", 7.30, False), ("tengok", 7.46, False), ("cahaya", 7.76, True))),
    (9.00, W_(("kat", 8.20, False), ("tempat", 8.40, False), ("gelap", 8.62, True))),
    (10.04, W_(("Tengok", 9.02, False), ("cahaya", 9.22, True), ("dia", 9.70, False))),
    (10.90, W_(("Aku", 10.08, False), ("suluh", 10.22, True), ("kat", 10.54, False))),
    (12.10, W_(("rumah", 10.68, False), ("jiran", 10.92, True), ("aku", 11.28, False))),
    (13.10, W_(("Tengok", 12.12, False),)),
    (14.30, W_(("Ini", 13.12, False), ("kecil", 13.44, True))),
    (15.34, W_(("Aku", 14.32, False), ("besarkan", 14.38, True), ("sampai", 14.96, False))),
    (16.06, W_(("seluruh", 15.36, False), ("rumah", 15.72, True))),
    (17.52, W_(("cahaya", 16.08, False), ("dia", 17.08, False))),
    (18.92, W_(("Tengok,", 17.54, False), ("mod", 18.14, False), ("pertama", 18.24, True))),
    (20.12, W_(("Mod", 18.94, False), ("kedua", 19.08, False), ("malap", 19.50, True), ("sikit", 19.78, False))),
    (21.58, W_(("Mod", 20.14, False), ("ketiga", 20.28, False), ("berkelip-kelip", 21.02, True))),
    (22.40, W_(("Mod", 21.60, False), ("keempat", 21.74, False))),
    (23.88, W_(("nyala", 22.42, False), ("bahagian", 22.70, False), ("tepi", 23.00, True))),
    (25.34, W_(("Lagi", 23.90, False), ("berkelip-kelip", 24.24, True))),
    (26.28, W_(("biru", 25.36, True), ("merah", 25.66, True))),
    (27.26, W_(("Merah", 26.30, True), ("sahaja", 26.64, False))),
    (28.08, W_(("biru", 27.28, True), ("sahaja", 27.58, False))),
    (29.32, W_(("Tengok,", 28.46, False), ("aku", 29.00, False), ("dah", 29.20, False))),
    (30.70, W_(("matikan,", 29.34, True), ("dah", 30.04, False), ("tutup", 30.08, True))),
    (31.40, W_(("masih", 30.72, False), ("lagi", 30.82, False), ("nampak", 31.06, False))),
    (32.26, W_(("cahaya", 31.42, True), ("dia", 31.90, False))),
    (33.28, W_(("Fluoroscent", 32.28, True),)),
    (34.60, W_(("Berminat", 33.30, False), ("dengan", 33.82, False))),
    (35.74, W_(("lampu suluh", 34.20, False), ("mini", 34.98, True))),
    (36.82, W_(("dapatkan", 35.76, False), ("beg", 36.16, True), ("kuning", 36.30, True))),
]
HOOK = dict(end=3.60, y=100, kicker="lampu suluh", title="mini",
            options=[("Lampu suluh kecil", "01"), ("Lampu suluh mini", "02")], select_at=[0.0, 2.36])
SECTIONS = [  # (mula, tamat, label, "n / 4", subtajuk)
    (7.30, 13.10, "kelebihan", "1 / 4", "terang di tempat gelap"),
    (13.10, 17.52, "kelebihan", "2 / 4", "zoom kecil sampai besar"),
    (17.52, 28.10, "kelebihan", "3 / 4", "banyak mod cahaya"),
    (28.10, 33.28, "kelebihan", "4 / 4", "badan fluoroscent"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.10, 7.20, "tak sampai 1 jengkal", 50, 260, 2.0),
    (5.74, 7.20, "zoom in ✓", 80, 340, -1.5),
    (6.62, 7.20, "zoom out ✓", 110, 420, 1.5),
    (10.22, 13.00, "suluh rumah jiran", 50, 250, 2.0),
    (13.44, 17.40, "kecil", 50, 250, 2.0),
    (15.72, 17.40, "seluruh rumah ✓", 80, 320, -1.5),
    (18.24, 22.38, "mod 1", 50, 260, 2.0),
    (19.50, 22.38, "mod 2 · malap", 80, 340, -1.5),
    (21.02, 22.38, "mod 3 · berkelip", 110, 420, 1.5),
    (22.42, 28.00, "mod 4 · nyala tepi", 50, 260, 2.0),
    (24.24, 28.00, "berkelip biru merah", 80, 340, -1.5),
    (26.30, 28.00, "merah / biru sahaja", 110, 420, 1.5),
    (29.34, 32.20, "lampu dah tutup", 50, 250, 2.0),
    (31.42, 32.20, "masih nampak cahaya ✓", 80, 320, -1.5),
]
CIRCLES = []
COVERS = [  # at = masa video ASAL
    dict(at=94.0, name="Lampu Suluh Mini", points=["boleh zoom", "banyak mod cahaya", "badan fluoroscent"]),
    dict(at=7.0, name="Lampu Suluh Mini", points=["tak sampai 1 jengkal", "terang di tempat gelap"]),
]
BIG_WORDS = [(32.28, 33.28, "fluoroscent", True)]
CTA = dict(title="mini", title_at=33.30, title_y=230, card_at=33.50, card_y=1180,
           card_label="Lampu Suluh Mini", name="Lampu Suluh Mini", tags="zoom · 4+ mod · fluoroscent",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
