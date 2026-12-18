# Kuali lama vs baru (Drive 13y--d-4Z2oWpmBdt5RmGImKwsaAKdjA9) — Style 1. Bina: python3 -I styles/style-1/build.py work/v13y/raw.mp4 styles/style-1/projects/kuali_lama_baru.py work/v13y/hf
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (9.58, 9.86),   # bunyi pendek sebelum "Pemegang"
    (17.40, 17.72), # "haa" sebelum "yang ni tengok"
    (26.12, 26.58), # "haa" sebelum "spesialnya"
    (33.28, 33.80), # bunyi pendek ("nah"/"ha") sebelum "yang tu susah nak kemik"
]
SRC_END = 40.75        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.4         # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 30.99            # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 680       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760; berdiri + kerap tunduk lihat produk: 740); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # bilik dinding kuning (auto pudar) -> {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.58, W_(("Dua-dua", 0.00, False), ("ni", 0.64, False), ("kuali", 1.00, True))),
    (3.08, W_(("Ini", 1.80, False), ("style", 2.06, False), ("lama", 2.38, True))),
    (4.18, W_(("ini", 3.08, False), ("style", 3.20, False), ("baru", 3.72, True))),
    (4.60, W_(("Yang", 4.18, False), ("lama", 4.30, True))),
    (5.82, W_(("tak ada", 4.60, False), ("penutup", 4.90, True))),
    (6.24, W_(("Dia", 5.82, False), ("pun", 6.00, False))),
    (7.08, W_(("tak tebal", 6.24, True), ("sangat", 6.68, False))),
    (8.08, W_(("nipis", 7.08, True), ("saja", 7.58, False))),
    (8.84, W_(("Pemegang", 8.08, False), ("dia", 8.52, False))),
    (9.58, W_(("kiri-kanan", 8.84, True))),
    (10.58, W_(("macam", 9.58, False), ("ni", 9.96, False))),
    (11.76, W_(("Goreng", 10.58, False))),
    (12.52, W_(("terpecik", 11.76, True))),
    (13.02, W_(("minyak", 12.52, False), ("panas", 12.72, True))),
    (14.04, W_(("kena", 13.02, False), ("kita", 13.38, False))),
    (14.50, W_(("Bahaya", 14.04, True))),
    (15.06, W_(("Yang", 14.50, False), ("ni", 14.68, False))),
    (16.08, W_(("tengok", 15.06, False), ("pemegang", 15.24, False), ("dia", 15.72, False))),
    (16.72, W_(("panjang", 16.08, True))),
    (17.34, W_(("Selepas", 16.72, False), ("tu", 17.04, False))),
    (18.74, W_(("dia", 17.34, False), ("ada", 17.46, False), ("penutup", 17.60, True))),
    (19.46, W_(("Penutup", 18.74, False), ("pun", 19.18, False))),
    (20.78, W_(("tengok", 19.46, False), ("macam", 19.84, False), ("ni", 20.18, False))),
    (21.52, W_(("terbaru", 20.78, True))),
    (22.24, W_(("Spesialnya", 21.52, True), ("lagi", 21.94, False))),
    (22.82, W_(("kuali", 22.24, False), ("ni", 22.60, False))),
    (23.86, W_(("dia", 22.82, False), ("tak melekat", 23.08, True))),
    (24.50, W_(("Anti-stick", 23.86, True))),
    (26.56, W_(("Dia", 24.50, False), ("lebih", 24.66, False), ("tebal", 24.88, True))),
    (27.30, W_(("susah", 26.56, False), ("nak", 26.74, False), ("kemik", 26.88, True))),
    (27.90, W_(("Harga", 27.30, True))),
    (29.16, W_(("memang", 27.90, False), ("sangat", 28.20, False), ("berbaloi", 28.58, True))),
    (29.76, W_(("Berminat?", 29.16, False))),
    (30.99, W_(("klik", 29.76, False), ("beg", 29.98, True), ("kuning", 30.22, True))),
]
HOOK = dict(end=4.18, y=100, kicker="kuali style", title="terbaru",
            options=[("Style lama", "01"), ("Style baru", "02")], select_at=[2.38, 3.72])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (14.38, 16.72, "kelebihan", "1 / 3", "pemegang panjang"),
    (16.72, 21.52, "kelebihan", "2 / 3", "ada penutup"),
    (21.52, 27.30, "kelebihan", "3 / 3", "tak melekat & lebih tebal"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.90, 14.30, "tiada penutup ✗", 50, 260, 2.0),
    (7.08, 14.30, "nipis ✗", 80, 340, -1.5),
    (11.76, 14.30, "minyak terpecik ✗", 110, 420, 1.5),
    (15.24, 16.62, "pemegang panjang ✓", 50, 260, 2.0),
    (17.60, 21.42, "ada penutup ✓", 50, 260, 2.0),
    (20.78, 21.42, "terbaru ✓", 80, 340, -1.5),
    (23.08, 27.20, "tak melekat ✓", 720, 260, 2.0),
    (24.66, 27.20, "lebih tebal ✓", 760, 340, -1.5),
    (26.56, 27.20, "susah kemik ✓", 720, 420, 1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = [(28.58, 29.16, "berbaloi", True)]
COVERS = [  # at = masa video ASAL
    dict(at=38.0, name="Kuali Anti-Stick", points=["Ada penutup", "Tak melekat", "Lebih tebal"], text_up=-600),
    dict(at=27.0, name="Kuali Anti-Stick", points=["Pemegang panjang", "Susah kemik", "Terbaru"], text_up=-540),
]
CTA = dict(title="terbaru", title_at=29.16, title_y=840, card_at=29.30, card_y=1460,
           card_label="Kuali Anti-Stick", name="Kuali Anti-Stick", tags="ada penutup · tak melekat · tebal",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
