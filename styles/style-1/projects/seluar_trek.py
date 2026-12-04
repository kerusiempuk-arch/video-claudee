# Seluar trek (Drive 1c45Hgtkbqih5ROuaLkuPw_Aymv7R6RsI)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.66),    # bunyi sebelum "Seluar trek"
    (5.58, 7.66),    # "okay" + "aku beli kak" (mula semula)
    (10.40, 15.28),  # "Bapak jadi … hendur … okay buang. Ha," (arahan buang)
    (16.28, 22.16),  # "kalau beli kedai memang RM20, RM30 ni. Okay." (owner: potong)
    (41.32, 44.24),  # "okay? berminat, okay?" (cubaan pertama CTA)
]
SRC_END = 48.25        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 25.15             # tempoh selepas potongan (build.py --plan)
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
    (7.48, W_(("Tengok", 6.28, False), ("kain", 6.60, True), ("dia", 6.96, False))),
    (8.96, W_(("Ada", 7.48, False), ("poket", 7.94, True), ("dia", 8.40, False))),
    (10.50, W_(("masih", 8.96, False), ("ada", 9.12, False), ("zip", 9.40, True), ("lagi", 9.70, False))),
    (12.26, W_(("Tengok", 10.50, False), ("kanan", 10.82, True), ("dan", 11.26, False), ("kiri", 11.46, True))),
    (13.56, W_(("Jadinya", 12.26, False), ("letak", 12.68, False), ("barang", 13.12, False))),
    (14.46, W_(("lebih", 13.56, False), ("selamat", 13.80, True))),
    (15.84, W_(("Barang", 14.46, False), ("tak akan", 14.96, False), ("jatuh", 15.34, True))),
    (16.92, W_(("Dia", 15.84, False), ("punya", 15.98, False), ("getah", 16.16, True))),
    (17.96, W_(("sangat", 16.92, False), ("selesa", 17.26, True))),
    (19.22, W_(("Ada", 17.96, False), ("tali", 18.14, True), ("lagi", 18.54, False), ("kat sini", 18.78, False))),
    (20.18, W_(("untuk", 19.22, False), ("nak", 19.58, False), ("ikat", 19.82, True))),
    (21.78, W_(("Nak", 20.18, False), ("ketatkan", 20.36, True), ("bahagian", 20.84, False), ("pinggang", 21.10, True))),
    (22.88, W_(("Berminat", 21.78, False), ("dengan", 22.08, False))),
    (23.50, W_(("seluar", 22.40, False), ("trek", 22.88, True), ("ni", 23.08, False))),
    (25.15, W_(("dapatkan", 23.50, False), ("di beg", 23.80, True), ("kuning", 24.08, True))),
]
HOOK = dict(end=3.94, y=100, kicker="seluar trek, kain", title="berkualiti",
            options=[("Seluar trek", "01"), ("Kain berkualiti", "02")], select_at=[0.56, 3.06])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (3.94, 7.48, "kelebihan", "1 / 3", "kain berkualiti"),
    (7.48, 15.84, "kelebihan", "2 / 3", "poket zip"),
    (15.84, 21.71, "kelebihan", "3 / 3", "getah selesa"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (5.68, 7.40, "untuk anak ✓", 50, 250, 2.0),
    (6.60, 7.40, "kain berkualiti ✓", 80, 320, -1.5),
    (7.94, 13.71, "ada poket", 50, 260, 2.0),
    (9.40, 13.71, "ada zip", 80, 340, -1.5),
    (10.82, 13.71, "kanan & kiri ✓", 110, 420, 1.5),
    (14.96, 15.74, "barang tak jatuh ✓", 50, 250, 2.0),
    (16.92, 21.61, "getah selesa ✓", 50, 260, 2.0),
    (18.14, 21.61, "ada tali ikat", 80, 340, -1.5),
    (20.36, 21.61, "ketat di pinggang ✓", 110, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = [(13.80, 14.42, "selamat", True)]
COVERS = [  # at = masa video ASAL (raw_blur2.mp4 – plat dikaburkan (blur_plate @4.5 + jejak kereta 44–48.3 s))
    dict(at=46.0, name="Seluar Trek", points=["Kain berkualiti", "Poket zip", "Getah selesa"]),
    dict(at=27.2, name="Seluar Trek", points=["Poket zip kanan & kiri", "Barang tak jatuh", "Ada tali ikat"]),
]
CTA = dict(title="berkualiti", title_at=21.78, title_y=230, card_at=22.08, card_y=1180,
           card_label="Seluar Trek", name="Seluar Trek", tags="kain berkualiti · poket zip · getah selesa",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
