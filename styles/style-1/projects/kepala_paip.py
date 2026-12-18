# Kepala paip singki dua kepala (Drive 129Z6pQI6b3V-iqUvocWSG0hRAK4KISDn) — Style 1
# Bina: python3 -I styles/style-1/build.py work/new1/raw.mp4 styles/style-1/projects/kepala_paip.py work/new1/hf
REMOVE = [
    (19.92, 21.58),  # "ha" + "nah"
    (28.15, 30.30),  # "berminat dengan" (cubaan pertama, tak habis)
]
SRC_END = 33.95
TAIL = 0.0
PUNCH_Y = 0.25
END = 25.62
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
SFX_WHOOSH = "drop"   # produk air / dapur

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.02, W_(("Ini", 0.00, False), ("kepala paip", 0.30, True))),
    (2.22, W_(("untuk", 1.02, False), ("singki", 1.30, True))),
    (3.96, W_(("Tengok", 2.22, False), ("dia ada", 2.46, False), ("dua kepala", 2.74, True))),
    (5.16, W_(("Senang", 3.96, False), ("nak", 4.52, False), ("adjust", 4.72, True))),
    (6.38, W_(("Nak", 5.16, False), ("tunjuk", 5.32, False), ("ke bawah", 5.58, True))),
    (7.90, W_(("nak", 6.38, False), ("dongak", 6.48, False), ("ke atas", 6.78, True))),
    (9.28, W_(("Dia ada", 7.90, False), ("dua", 8.18, True), ("dia punya", 8.48, False))),
    (10.64, W_(("manual", 9.28, True), ("dia", 9.72, False))),
    (11.96, W_(("untuk", 10.64, False), ("air keluar", 11.16, True))),
    (12.82, W_(("dari", 11.96, False), ("lubang", 12.12, False), ("tengah", 12.36, True))),
    (14.20, W_(("ataupun", 12.82, False), ("ke", 13.50, False))),
    (15.40, W_(("seluruh", 14.20, True), ("lubang", 14.66, True))),
    (17.18, W_(("Jadi kita", 15.40, False), ("tekan", 15.74, True), ("sini saja", 16.10, False))),
    (18.34, W_(("Begitu juga", 17.18, False), ("sebelah sini", 17.80, False))),
    (20.26, W_(("Ini yang", 18.34, False), ("lurus", 18.92, True), ("ke bawah", 19.32, False))),
    (21.90, W_(("Ada juga", 20.26, False), ("yang", 20.80, False), ("dinding", 21.06, True))),
    (23.00, W_(("Harga", 21.90, False), ("sangat", 22.24, False), ("murah", 22.60, True))),
    (23.88, W_(("Berminat", 23.00, False), ("dengan", 23.42, False))),
    (25.06, W_(("paip singki", 23.88, True), ("ni", 24.68, False))),
    (25.62, W_(("klik", 25.06, False), ("beg kuning", 25.18, True))),
]
HOOK = dict(end=5.16, y=100, kicker="kepala paip", title="singki",
            options=[("Dua kepala", "01"), ("Senang adjust", "02")], select_at=[2.74, 3.96])
SECTIONS = [
    (5.16, 7.90, "kelebihan", "1 / 3", "boleh ke bawah & ke atas"),
    (7.90, 18.30, "kelebihan", "2 / 3", "2 cara air keluar"),
    (18.30, 21.90, "kelebihan", "3 / 3", "jenis lurus & dinding"),
]
STICKERS = [
    (5.58, 7.85, "ke bawah ✓", 50, 250, 2.0),
    (6.78, 7.85, "ke atas ✓", 80, 320, -1.5),
    (12.36, 18.25, "lubang tengah ✓", 50, 260, 2.0),
    (14.66, 18.25, "seluruh lubang ✓", 80, 340, -1.5),
    (15.74, 18.25, "tekan saja ✓", 110, 420, 1.5),
    (18.92, 21.85, "lurus ke bawah ✓", 50, 250, 2.0),
    (21.06, 21.85, "dinding ✓", 80, 320, -1.5),
]
CIRCLES = []
PHOTOS = [  # gambar listing dari owner – (mula, tamat, fail, x, y, lebar, sudut), masa selepas potong
    (2.74, 3.94, "kepala_paip_assets/dua_kepala.jpg", 600, 770, 420, 3.0),     # "dua kepala"
    (4.72, 7.85, "kepala_paip_assets/putar_360.jpg", 560, 770, 460, -2.5),     # "senang nak adjust / ke bawah / ke atas"
    (11.16, 14.15, "kepala_paip_assets/dua_mod.jpg", 580, 770, 440, 3.0),      # "air keluar lubang tengah / seluruh"
    (14.20, 17.10, "kepala_paip_assets/tukar_mod.jpg", 560, 770, 460, -2.5),   # "tekan sini saja"
    (18.92, 21.85, "kepala_paip_assets/lurus_dinding.jpg", 540, 770, 480, 2.5),  # "lurus ke bawah / dinding"
]
BIG_WORDS = []  # "manual." tutup muka (muka tinggi) – dibuang
COVERS = [
    dict(at=1.2, name="Kepala Paip Singki", points=["dua kepala", "senang adjust", "2 cara air"]),
    dict(at=17.6, text_up=-340, name="Kepala Paip Singki", points=["lubang tengah", "seluruh lubang", "tekan saja"]),
]
CTA = dict(title="murah", title_at=21.90, title_y=840, card_at=23.00, card_y=1460,
           card_label="Kepala Paip Singki", name="Kepala Paip Singki", tags="2 kepala · senang adjust · 2 cara air",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
