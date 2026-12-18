# Tali dawai ampaian (dawai bersalut plastik + karabiner) (Drive 13b-0DFSSy3kYG-P0ceKab-YvoO0DnT0y). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# Produk sama pernah diedit: projects/dawai_ampaian.py (video lain).
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.98, 9.55),    # cubaan gagal "bahagian luar dia de-…" (simpan ayat lengkap 9.6)
    (10.64, 10.92),  # gagap "dia, dia"
    (14.62, 14.98),  # jeda selepas "dan" (bunyi latar)
    (16.76, 17.58),  # gagap "dia, dia karabiner"
    (23.15, 24.48),  # "okey, kita cek" (mula semula)
    (25.58, 28.45),  # "dia terus … aaa …" tak jelas
    (29.60, 42.60),  # "okey?" + senyap/bunyi latar (dia pusing ke tepi)
]
SRC_END = 46.40   # potong terus selepas "dapatkan di belakang ini"
TAIL = 0.0
PUNCH_Y = 0.25
END = 21.95
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)]) – masa SELEPAS potong
    (0.58, W_(("Tali", 0.00, False), ("nak", 0.38, False))),
    (1.64, W_(("buat", 0.58, False), ("ampaian", 0.72, True))),
    (2.22, W_(("Tengok", 1.64, False), ("sangat", 1.98, False))),
    (2.70, W_(("panjang", 2.22, True))),
    (3.52, W_(("tali", 2.70, False), ("ni", 3.12, False))),
    (4.26, W_(("Dia", 3.52, False), ("dawai", 3.66, True))),
    (5.46, W_(("tak", 4.26, False), ("berkarat", 4.40, True))),
    (6.00, W_(("Bahagian", 5.46, False), ("luar", 5.60, False))),
    (6.38, W_(("dia", 6.00, False), ("ada", 6.16, False))),
    (7.72, W_(("salutan", 6.38, False), ("plastik", 6.82, True))),
    (8.10, W_(("Jadinya", 7.72, False))),
    (8.88, W_(("waterproof", 8.10, True))),
    (9.72, W_(("dan", 8.88, False), ("tak", 9.50, False))),
    (10.48, W_(("berkarat", 9.72, True))),
    (11.12, W_(("Bahagian", 10.48, False), ("hujung", 10.66, False))),
    (12.20, W_(("dia", 11.12, False), ("karabiner", 11.38, True))),
    (12.92, W_(("dia", 12.20, False), ("ada", 12.36, False), ("cangkuk", 12.56, True))),
    (13.92, W_(("macam", 12.92, False), ("ni", 13.22, False))),
    (14.34, W_(("Begitu", 13.92, False), ("juga", 14.16, False))),
    (15.10, W_(("sebelah", 14.34, False), ("sini", 14.60, False))),
    (15.56, W_(("Jadinya", 15.10, False), ("kita", 15.32, False))),
    (16.08, W_(("tak", 15.56, False), ("payah", 15.70, False), ("nak", 15.90, False))),
    (16.76, W_(("simpul", 16.08, True))),
    (17.46, W_(("Kita", 16.76, False), ("cangkuk", 17.00, True))),
    (17.70, W_(("saja", 17.46, False))),
    (18.48, W_(("dan", 17.70, False), ("dia", 18.12, False))),
    (19.02, W_(("kuat", 18.48, True))),
    (19.46, W_(("Berminat", 19.02, False))),
    (20.58, W_(("dengan", 19.46, False), ("tali", 20.22, False))),
    (21.18, W_(("ampaian", 20.58, True), ("ni", 21.00, False))),
    (21.95, W_(("dapatkan", 21.18, False), ("di beg", 21.48, True), ("kuning", 21.64, True))),
]
HOOK = dict(end=5.46, y=100, kicker="tali dawai untuk", title="ampaian",
            options=[("Sangat panjang", "01"), ("Dawai", "02"), ("Tak berkarat", "03")], select_at=[1.98, 3.66, 4.26])
SECTIONS = [  # (mula, tamat, label, "n / 2", subtajuk)
    (5.46, 10.48, "kelebihan", "1 / 2", "salutan plastik"),
    (10.48, 19.02, "kelebihan", "2 / 2", "karabiner di hujung"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.82, 10.38, "salut plastik ✓", 50, 260, 2.0),
    (8.10, 10.38, "waterproof ✓", 80, 340, -1.5),
    (9.72, 10.38, "tak berkarat ✓", 110, 420, 1.5),
    (11.38, 18.92, "karabiner ✓", 700, 260, 2.0),
    (14.34, 18.92, "dua-dua hujung ✓", 660, 340, -1.5),  # muka di kiri-tengah -> sticker ke kanan,
    (15.56, 18.92, "tak payah simpul ✓", 640, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = []  # "kuat." tutup muka (muka tinggi) – dibuang
COVERS = [  # at = masa video ASAL
    dict(at=44.4, name="Tali Dawai Ampaian", points=["Salut plastik", "Tak berkarat", "Karabiner"], text_up=260),
    dict(at=12.2, name="Tali Dawai Ampaian", points=["Waterproof", "Tak payah simpul", "Kuat"]),
]
PHOTOS = [  # (mula, tamat, fail, x, y, lebar, sudut) – gambar listing owner, pop bila ayat sepadan disebut
    (0.72, 1.64, "tali_dawai_ampaian_assets/ampaian.jpg", 640, 1050, 360, 3.0),      # "buat ampaian" (y 770 kena dagu, orang jauh)
    (2.22, 3.52, "tali_dawai_ampaian_assets/panjang.jpg", 540, 770, 500, -2.5),      # "sangat panjang tali ni"
    (6.38, 7.72, "tali_dawai_ampaian_assets/salut_pvc.jpg", 540, 770, 500, 2.5),     # "salutan plastik"
    (8.10, 10.40, "tali_dawai_ampaian_assets/tahan_cuaca.jpg", 600, 770, 420, -2.5), # "waterproof dan tak berkarat"
    (11.38, 12.92, "tali_dawai_ampaian_assets/karabiner.jpg", 540, 770, 500, 2.5),   # "karabiner"
    (13.92, 15.10, "tali_dawai_ampaian_assets/dua_hujung.jpg", 600, 770, 420, -2.5), # "begitu juga sebelah sini"
    (16.08, 17.70, "tali_dawai_ampaian_assets/langkah.jpg", 540, 770, 500, 2.5),     # "simpul / kita cangkuk saja"
    (17.70, 19.00, "tali_dawai_ampaian_assets/kuat.jpg", 540, 770, 500, -2.5),       # "dan dia kuat"
]
CTA = dict(title="ampaian", title_at=19.02, title_y=840, card_at=19.15, card_y=1460,
           card_label="Tali dawai", name="Tali Dawai Ampaian", tags="salut plastik · karabiner · kuat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
