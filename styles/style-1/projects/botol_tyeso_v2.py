# Botol air Tyeso 1500 ml v2 (Drive 1kxaru_gPthPPIDh1pPOWk-pyg3qvCeop) — produk sama dgn botol_tyeso.py
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.98, 5.72),    # bunyi klik + "swish botol" (gagap) -> "ini adalah | botol air daripada Tyeso"
    (9.74, 10.46),   # "okay" sebelum "yang aku ni"
    (15.50, 16.16),  # "okay" sebelum "untuk bekal" ("-ti" kapasiti berbunyi sampai 15.42)
    (21.36, 22.12),  # "okay" sebelum "berminat"
]
SRC_END = 26.42      # "kuning" habis 26.0; dia berpusing selepas 26.5
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 20.48
CAPTION_Y = 900      # duduk di meja, dagu ~y 750
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # botol biru + baju kelabu gelap
BRIGHTEN = {"exposure": 0.2, "shadows": 0.3, "blacks": 0.05}   # muka gelap depan dinding cerah (auto kata ok)

CAPTIONS = [
    (1.42, [("Nah,", 0.25, False), ("tekan", 0.66, True), ("saja,", 0.92, False)]),
    (2.90, [("dia", 1.44, False), ("terbuka", 1.60, True), ("sendiri.", 2.28, True)]),
    (4.02, [("Nah,", 2.96, False), ("ini", 3.22, False), ("adalah", 3.60, False)]),
    (4.68, [("botol", 4.02, False), ("air", 4.42, False)]),
    (5.95, [("daripada", 4.68, False), ("Tyeso.", 5.14, True)]),
    (7.58, [("Ada", 5.98, False), ("pelbagai", 6.24, False), ("warna.", 6.92, True)]),
    (8.16, [("Yang", 7.60, False), ("aku", 7.84, False), ("ni,", 8.02, False)]),
    (8.80, [("saiz", 8.18, True), ("dia", 8.48, False)]),
    (10.80, [("1500 ml.", 8.80, True)]),
    (11.46, [("Sangat", 10.86, False), ("besar", 11.12, True)]),
    (12.56, [("dia", 11.48, False), ("punya", 11.62, False), ("kapasiti.", 11.86, True)]),
    (13.70, [("Untuk", 12.60, False), ("bekal", 12.92, True), ("air", 13.36, False)]),
    (14.46, [("seharian,", 13.72, True)]),
    (15.36, [("pergi", 14.50, False), ("kerja,", 14.76, True)]),
    (16.10, [("balik", 15.40, False), ("kerja,", 15.62, True)]),
    (16.94, [("memang", 16.10, False), ("cukup.", 16.40, True)]),
    (17.70, [("Berminat", 16.98, False), ("dengan", 17.38, False)]),
    (18.36, [("botol", 17.72, False), ("air", 18.16, False)]),
    (19.24, [("daripada", 18.36, False), ("Tyeso", 18.70, True), ("ni,", 19.10, False)]),
    (20.48, [("dapatkan", 19.24, False), ("di beg", 19.62, True), ("kuning", 19.82, True)]),
]
HOOK = dict(end=5.92, y=100, kicker="botol air, tekan saja", title="terbuka",
            options=[("Tekan saja", "01"), ("Terbuka sendiri", "02")], select_at=[0.66, 1.60])
SECTIONS = [  # "pelbagai warna" sahaja < 2 s -> 2 seksyen
    (5.98, 12.56, "kelebihan", "1 / 2", "banyak warna, saiz besar"),
    (12.58, 16.96, "kelebihan", "2 / 2", "cukup untuk seharian"),
]
STICKERS = [  # muka di kanan -> sticker kiri, atas botol
    (6.92, 12.49, "pelbagai warna ✓", 50, 260, 2.0),
    (8.80, 12.49, "1500 ml ✓", 80, 340, -1.5),
    (11.12, 12.49, "sangat besar ✓", 50, 420, 1.5),
    (12.92, 16.90, "bekal seharian ✓", 50, 260, 2.0),
    (14.76, 16.90, "pergi kerja ✓", 80, 340, -1.5),
    (15.62, 16.90, "balik kerja ✓", 50, 420, 1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=22.5, name="Botol Air Tyeso", lines=["Botol Air", "Tyeso"], points=["Tekan, terbuka", "1500 ml", "Pelbagai warna"], text_up=-560),
    dict(at=0.55, name="Botol Air Tyeso", lines=["Botol Air", "Tyeso"], points=["Tekan saja", "Terbuka sendiri", "Cukup seharian"], text_up=-640),
]
CTA = dict(title="cukup", title_at=16.98, title_y=200, card_at=17.72, card_y=1460,
           card_label="Botol Air Tyeso", name="Botol Air Tyeso", tags="tekan buka · 1500 ml · banyak warna",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
