# Balang kedap udara kecil/sederhana/besar (Drive 1fDtgrBG-HeSqE_3Gw8Y5ZIYOlzsY0Eg5)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 0.79),     # "aa"
    (1.36, 2.09),    # "kecil" pertama (gagap)
    (4.70, 5.17),    # "aa"
    (12.80, 13.11),  # "aa"
    (15.85, 16.36),  # "aa" sebelum "jadinya"
    (16.90, 17.60),  # bunyi klik balang
    (24.05, 24.55),  # "aa"
    (28.96, 29.58),  # "aa" sebelum "penutup dia"
    (32.45, 33.06),  # "haa" sebelum "macam diamond"
    (34.45, 35.12),  # "ok"
    # (mula, tamat),  # "aaa" / "okay" / ulangan pertama / ayat tak habis — jangan makan bunyi AWAL perkataan selepasnya ("Pe-" dalam "Penutupnya") atau hujung perkataan sebelumnya
]
SRC_END = 39.75        # RAW = raw_fix.mp4: bunyi klik balang selepas "kuning" (39.48+) disenyapkan dulu dengan ffmpeg volume=0
TAIL = 0.45           # kekalkan ~0.45 s terakhir itu: build.py pudarkan suara 0.4 s terakhir (kalau 0, build.py potong semula senyap dan "kuning" terputus)
PUNCH_Y = 0.05        # kepala rapat tepi atas frame -> punch-in jangan potong muka

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 31.43            # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 780       # dagu turun ke y ~750 (saat 24–27)
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju biru muda
BRIGHTEN = {"exposure": 0.2, "shadows": 0.3, "blacks": 0.05}   # muka gelap depan dinding cerah
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # muka gelap depan dinding cerah (auto kata ok) -> {"exposure": 0.3, "shadows": 0.25, "blacks": 0.05}
#                     # bilik dinding kuning (auto pudar) -> {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}
#                     # dinding kuning + muka gelap walaupun YAVG okay -> {"exposure": 0.2, "shadows": 0.25, "blacks": 0.05}
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
#                     # dinding terang + baju & muka gelap (auto kata "ok") -> {"exposure": 0.25, "shadows": 0.35, "blacks": 0.05}
#                     # lawan cahaya (langit terang, muka + baju gelap) -> {"exposure": 0.2, "shadows": 0.5, "blacks": 0.1}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

CAPTIONS = [
    (1.24, [("Balang", 0.00, False), ("kecil,", 0.60, True)]),
    (2.20, [("sederhana,", 1.26, True)]),
    (2.78, [("besar.", 2.26, True)]),
    (3.58, [("Nak", 2.80, False), ("letak", 2.92, False), ("gula,", 3.14, True)]),
    (4.84, [("setakat", 3.64, False), ("1 kilo", 3.96, True), ("gula,", 4.44, False)]),
    (5.64, [("tak ada", 4.88, False), ("masalah.", 5.08, False)]),
    (6.92, [("Nak", 5.68, False), ("letak", 5.84, False), ("rempah ratus", 6.10, True)]),
    (7.54, [("ke", 6.92, False), ("apa", 7.04, False), ("semua,", 7.16, False)]),
    (8.52, [("dia", 7.58, False), ("tak masuk", 7.76, True), ("angin.", 8.14, True)]),
    (9.70, [("Dia", 8.56, False), ("kedap", 8.76, True), ("udara.", 9.06, True)]),
    (10.88, [("Tengok,", 9.74, False), ("dia punya", 10.04, False), ("penutup,", 10.38, True)]),
    (11.58, [("dia", 10.92, False), ("ada", 11.04, False), ("seal", 11.28, True)]),
    (12.48, [("dia", 11.60, False), ("macam tu.", 11.80, False)]),
    (13.10, [("Jadinya,", 12.50, False)]),
    (14.72, [("barang", 13.18, False), ("lebih", 13.56, False), ("tahan lama,", 13.86, True)]),
    (15.72, [("letak", 14.78, False), ("gula,", 15.06, True)]),
    (16.68, [("semut", 15.76, True), ("tak masuk.", 15.98, True)]),
    (17.64, [("Letak", 16.72, False), ("kerepik,", 17.00, True)]),
    (18.88, [("keropok", 17.68, True), ("ke", 18.12, False), ("apa semua,", 18.32, False)]),
    (20.14, [("boleh", 18.92, False), ("tahan lama.", 19.12, True)]),
    (20.70, [("Satu", 20.18, True), ("minggu,", 20.40, True)]),
    (21.58, [("dua", 20.72, True), ("minggu,", 20.90, True)]),
    (22.42, [("satu", 21.62, True), ("bulan,", 21.84, True)]),
    (23.22, [("tak ada", 22.48, False), ("masalah.", 22.74, False)]),
    (24.08, [("Penutup", 23.26, True), ("dia,", 23.68, False)]),
    (24.84, [("tengok", 24.12, False), ("dia", 24.44, False), ("punya", 24.60, False)]),
    (25.94, [("tombol", 24.86, True), ("di atas", 25.30, False), ("ni,", 25.76, False)]),
    (27.12, [("macam", 25.96, False), ("diamond", 26.12, True), ("macam tu.", 26.56, False)]),
    (28.54, [("Harga", 27.16, False), ("sangat", 27.60, False), ("murah,", 27.92, True)]),
    (29.64, [("design", 28.58, False), ("sangat", 28.80, False), ("menarik,", 29.10, True)]),
    (30.20, [("berminat,", 29.68, False)]),
    (30.56, [("dapatkan", 30.22, False)]),
    (31.43, [("di beg", 30.56, True), ("kuning", 30.72, True)]),
]
HOOK = dict(end=2.78, y=865,   # muka tinggi di saat 2 -> tajuk di dada/perut, bawah kapsyen
            kicker="balang kedap", title="udara",
            options=[("Kecil", "01"), ("Sederhana", "02"), ("Besar", "03")], select_at=[0.60, 1.26, 2.26])
SECTIONS = [
    (2.78, 7.56, "kelebihan", "1 / 4", "boleh simpan apa-apa"),
    (7.56, 12.48, "kelebihan", "2 / 4", "kedap udara"),
    (12.48, 23.22, "kelebihan", "3 / 4", "barang tahan lama"),
    (23.22, 27.12, "kelebihan", "4 / 4", "design menarik"),
]
STICKERS = [  # muka di kiri -> sticker ke kanan
    (3.96, 5.60, "gula 1 kilo ✓", 60, 260, -2.0),   # muka di kanan masa ni
    (6.10, 7.50, "rempah ratus ✓", 700, 260, 2.0),
    (7.90, 12.42, "tak masuk angin ✓", 660, 260, 2.0),
    (8.76, 12.42, "kedap udara ✓", 700, 340, -1.5),
    (11.28, 12.42, "ada seal ✓", 740, 420, 1.5),
    (13.86, 20.10, "tahan lama ✓", 720, 260, 2.0),
    (15.76, 20.10, "semut tak masuk ✓", 660, 340, -1.5),
    (20.18, 23.16, "1 minggu ✓", 740, 260, 2.0),
    (20.72, 23.16, "2 minggu ✓", 720, 340, -1.5),
    (21.62, 23.16, "1 bulan ✓", 740, 420, 1.5),
    (26.12, 27.08, "macam diamond ✓", 700, 260, 2.0),
]
CIRCLES = []
COVERS = [
    dict(at=24.0, name="Balang Kedap Udara", points=["Kecil, sederhana, besar", "Tahan lama", "Semut tak masuk"], text_up=-380),
    dict(at=31.0, name="Balang Kedap Udara", points=["Tombol macam diamond", "Ada seal", "Tak masuk angin"], text_up=110),
]
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="murah",
           title_at=27.16, title_y=930, card_at=29.68, card_y=1460,
           card_label="Balang", name="Balang Kedap Udara", tags="3 saiz · kedap udara · tahan lama",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
