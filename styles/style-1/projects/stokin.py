# Stokin murah lelong (Drive 1-FIfYzeVJKSJ9TYUxvbNuWWej6f8XybN)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.80),    # "haa" pembuka
    (4.52, 4.98),    # "haa" sebelum "harga"
    (6.28, 6.98),    # "hari ni" pertama (diulang di hujung ayat)
    (8.42, 12.00),   # "haa" + CTA cubaan pertama + "haa"
]
SRC_END = 14.18
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 8.48             # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 800       # berdiri jauh di awal (dagu ~y 740)
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # bilik dinding kuning (auto pudar) -> {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.70, [("Lelong,", 0.00, False), ("lelong,", 0.32, False)]),
    (2.02, [("lelong,", 0.70, False), ("lelong!", 1.04, True)]),
    (2.84, [("Stokin", 2.02, False), ("murah,", 2.42, True)]),
    (3.76, [("stokin", 2.84, False), ("murah", 3.16, True)]),
    (4.90, [("Harga", 3.76, False), ("tak masuk", 3.92, True), ("akal", 4.34, True)]),
    (5.56, [("Saya", 4.90, False), ("nak", 5.16, False), ("bagi", 5.32, False)]),
    (6.42, [("sedekah", 5.56, True), ("hari ni", 5.98, False)]),
    (6.82, [("Nak", 6.42, False), ("tahu", 6.56, False)]),
    (7.70, [("berapa", 6.82, False), ("harga,", 7.14, True)]),
    (8.48, [("dapatkan", 7.70, False), ("di beg", 8.02, True), ("kuning", 8.30, True)]),
]
HOOK = dict(end=3.70, y=100, kicker="lelong stokin", title="murah",
            options=[("Lelong", "01"), ("Stokin murah", "02")], select_at=[0.32, 2.02])
SECTIONS = []  # video 8.5 s – baki antara hook dan CTA hanya 2.7 s, tak cukup untuk seksyen "n / 3"
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (3.92, 4.86, "tak masuk akal ✓", 735, 420, 2.0),   # muka tinggi di tengah -> kanan
    (5.32, 6.40, "bagi sedekah ✓", 50, 160, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=12.3, name="Stokin Murah", points=["Harga lelong", "Harga tak masuk akal"]),
    dict(at=10.0, name="Stokin Murah", points=["Harga lelong", "Harga tak masuk akal"]),
]
CTA = dict(title="murah", title_at=6.42, title_y=930, card_at=6.82, card_y=1460,
           card_label="Stokin", name="Stokin Murah", tags="lelong · murah",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
