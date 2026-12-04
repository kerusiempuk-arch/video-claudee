# Seluar trek (Drive 1c45Hgtkbqih5ROuaLkuPw_Aymv7R6RsI)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.66),    # bunyi sebelum "Seluar trek"
    (5.58, 7.66),    # "okay" + "aku beli kak" (mula semula)
    (10.40, 15.28),  # "Bapak jadi … hendur … okay buang. Ha," (arahan buang)
    (21.50, 21.85),  # "okay"
    (41.32, 44.24),  # "okay? berminat, okay?" (cubaan pertama CTA)
]
SRC_END = 48.25        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 29.39             # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 680       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.48, W_(("Seluar", 0.00, False), ("trek", 0.56, True))),
    (2.60, W_(("tengok", 1.48, False), ("kain", 1.80, True), ("dia", 2.20, False))),
    (4.02, W_(("sangat", 2.60, False), ("berkualiti", 3.06, True))),
    (5.06, W_(("Aku", 4.02, False), ("beli", 4.12, False), ("seluar ni", 4.40, False))),
    (6.28, W_(("nak bagi", 5.12, False), ("ke", 5.52, False), ("anak aku", 5.68, True))),
    (7.82, W_(("Tengok", 6.28, False), ("kain", 6.60, True), ("dia", 6.96, False))),
    (8.80, W_(("kalau", 7.82, False), ("beli", 8.06, False), ("kedai", 8.36, False))),
    (11.72, W_(("memang", 8.80, False), ("RM20", 9.46, True), ("RM30", 10.12, True))),
    (13.20, W_(("Ada", 11.72, False), ("poket", 12.18, True), ("dia", 12.64, False))),
    (14.74, W_(("masih", 13.20, False), ("ada", 13.36, False), ("zip", 13.64, True), ("lagi", 13.94, False))),
    (16.50, W_(("Tengok", 14.74, False), ("kanan", 15.06, True), ("dan", 15.50, False), ("kiri", 15.70, True))),
    (17.80, W_(("Jadinya", 16.50, False), ("letak", 16.92, False), ("barang", 17.36, False))),
    (18.70, W_(("lebih", 17.80, False), ("selamat", 18.04, True))),
    (20.08, W_(("Barang", 18.70, False), ("tak akan", 19.20, False), ("jatuh", 19.58, True))),
    (21.16, W_(("Dia", 20.08, False), ("punya", 20.22, False), ("getah", 20.40, True))),
    (22.20, W_(("sangat", 21.16, False), ("selesa", 21.50, True))),
    (23.46, W_(("Ada", 22.20, False), ("tali", 22.38, True), ("lagi", 22.78, False), ("kat sini", 23.02, False))),
    (24.42, W_(("untuk", 23.46, False), ("nak", 23.82, False), ("ikat", 24.06, True))),
    (26.02, W_(("Nak", 24.42, False), ("ketatkan", 24.60, True), ("bahagian", 25.08, False), ("pinggang", 25.34, True))),
    (27.12, W_(("Berminat", 26.02, False), ("dengan", 26.32, False))),
    (27.74, W_(("seluar", 26.64, False), ("trek", 27.12, True), ("ni", 27.32, False))),
    (29.39, W_(("dapatkan", 27.74, False), ("di beg", 28.04, True), ("kuning", 28.32, True))),
]
HOOK = dict(end=6.28, y=100, kicker="seluar trek, kain", title="berkualiti",
            options=[("Kain berkualiti", "01"), ("Untuk anak", "02")], select_at=[3.06, 5.68])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.28, 11.72, "kelebihan", "1 / 3", "kain berkualiti"),
    (11.72, 20.08, "kelebihan", "2 / 3", "poket zip"),
    (20.08, 25.95, "kelebihan", "3 / 3", "getah selesa"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.60, 11.60, "kain berkualiti ✓", 50, 250, 2.0),
    (9.46, 11.60, "kedai: RM20–RM30", 80, 320, -1.5),
    (12.18, 17.95, "ada poket", 50, 260, 2.0),
    (13.64, 17.95, "ada zip", 80, 340, -1.5),
    (15.06, 17.95, "kanan & kiri ✓", 110, 420, 1.5),
    (19.20, 19.98, "barang tak jatuh ✓", 50, 250, 2.0),
    (21.16, 25.85, "getah selesa ✓", 50, 260, 2.0),
    (22.38, 25.85, "ada tali ikat", 80, 340, -1.5),
    (24.60, 25.85, "ketat di pinggang ✓", 110, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = [(18.04, 18.66, "selamat", True)]
COVERS = [  # at = masa video ASAL
]
CTA = dict(title="berkualiti", title_at=26.02, title_y=230, card_at=26.32, card_y=1180,
           card_label="Seluar Trek", name="Seluar Trek", tags="kain berkualiti · poket zip · getah selesa",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
