# Pewangi poket v2 (Drive 1nCQ61hvRk_Um0lN0--ixfvq6f62kNdnt). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.32, 5.93),    # "okey"
    (12.10, 13.37),  # "okey" + "haa"
    (14.92, 16.50),  # "tak … tak" (gagap) – kekalkan "tak menyengat hidung" yang lengkap
]
SRC_END = 23.88
TAIL = 0.0
PUNCH_Y = 0.25
END = 18.41
CAPTION_Y = 680
CARD_Y = 1450
ZOOM = 0.04
BRIGHTEN = {"exposure": 0.25, "shadows": 0.35, "blacks": 0.05}  # dinding kuning terang, orang gelap (YAVG 111 -> auto tak cerahkan)
CAPTION_ACCENT = (255, 212, 59, 255)  # biru kurang jelas atas baju kelabu + bekas hijau

CAPTIONS = [
    (1.48, [("Perfume", 0.00, True), ("poket", 0.58, True)]),
    (2.66, [("letak", 1.50, False), ("dalam", 1.76, False), ("kereta", 2.04, True)]),
    (3.90, [("sangat", 2.68, False), ("selesa", 3.08, True)]),
    (5.24, [("Udara", 3.96, False), ("lebih", 4.42, False), ("nyaman", 4.70, True)]),
    (6.58, [("Letak", 5.30, False), ("dalam", 5.50, False), ("bilik air", 5.76, True)]),
    (7.70, [("letak", 6.60, False), ("bilik", 6.70, True), ("tidur", 7.00, True)]),
    (9.22, [("letak", 7.80, False), ("ruang", 8.34, True), ("tamu", 8.66, True)]),
    (10.36, [("letak", 9.26, False), ("dalam", 9.48, False), ("poket", 9.76, True)]),
    (11.36, [("Sangat", 10.42, False), ("selesa", 10.76, True)]),
    (11.72, [("baunya", 11.40, True)]),
    (12.98, [("tak", 11.74, False), ("menyengat", 12.08, True), ("hidung", 12.48, False)]),
    (14.40, [("lebih", 13.02, False), ("menenangkan", 13.30, True)]),
    (15.64, [("Harga", 14.48, False), ("sangat", 14.72, False), ("murah", 15.18, True)]),
    (16.56, [("Berminat", 15.70, False), ("dengan", 16.06, False)]),
    (17.54, [("pewangi", 16.58, True), ("poket", 16.96, True), ("ni", 17.24, False)]),
    (17.96, [("dapatkan", 17.56, False), ("di", 17.88, False)]),
    (18.41, [("beg", 17.98, True), ("kuning", 18.18, True)]),
]
HOOK = dict(end=5.24, y=1185,  # muka tinggi: tajuk di atas menutup mata -> terus di atas kad
            kicker="perfume poket, udara", title="nyaman",
            options=[("Dalam kereta", "01"), ("Sangat selesa", "02"), ("Udara nyaman", "03")], select_at=[2.04, 2.68, 3.96])
SECTIONS = [
    (5.24, 10.38, "kelebihan", "1 / 2", "letak di mana-mana"),
    (10.38, 14.44, "kelebihan", "2 / 2", "bau menenangkan"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut) – muka kiri atas -> kanan
    (5.76, 10.34, "bilik air ✓", 700, 260, 2.0),
    (6.70, 10.34, "bilik tidur ✓", 680, 340, -1.5),
    (8.34, 10.34, "ruang tamu ✓", 700, 420, 1.5),
    (12.08, 14.40, "tak menyengat ✓", 640, 260, 2.0),
    (13.30, 14.40, "menenangkan ✓", 660, 340, -1.5),
]
CIRCLES = []
COVERS = [
    dict(at=21.8, name="Pewangi Poket", points=["tak menyengat", "menenangkan", "harga murah"], text_up=-480),
    dict(at=13.25, name="Pewangi Poket", points=["dalam kereta", "bilik air", "bilik tidur"], text_up=-380),
]
PHOTOS = [  # guna semula gambar owner dari pewangi_poket (v1); di bawah produk yang dipegang
    (5.76, 6.66, "pewangi_poket_assets/sea_breeze.jpg", 600, 1230, 400, 3.0),      # "bilik air"
    (6.70, 7.76, "pewangi_poket_assets/lavender_bloom.jpg", 600, 1230, 400, -3.0), # "bilik tidur"
    (8.34, 9.24, "pewangi_poket_assets/rose_blossom.jpg", 600, 1230, 400, 3.0),    # "ruang tamu"
    (9.76, 10.36, "pewangi_poket_assets/lemon_tangy.jpg", 600, 1230, 400, -3.0),   # "poket"
    (13.02, 14.40, "pewangi_poket_assets/jasmine_floral.jpg", 600, 1230, 400, 3.0),# "lebih menenangkan"
]
BIG_WORDS = []
CTA = dict(title="murah", title_at=15.66, title_y=840, card_at=15.80, card_y=1460,
           card_label="Pewangi Poket", name="Pewangi Poket", tags="tak menyengat · nyaman · murah",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
