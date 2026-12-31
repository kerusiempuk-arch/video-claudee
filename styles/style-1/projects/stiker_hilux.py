# Stiker Hilux (Drive 1Bgw34oRjthqLh8c12jPkn9yYdD6v132r) — produk sama dalam Style 4: stiker_hilux.py, stiker_hilux_v2.py
# Senyapkan bunyi kertas selepas "kuning" dulu, build guna raw_mute.mp4:
#   ffmpeg -i raw.mp4 -map 0:v:0 -map 0:a:0 -c:v copy -af "volume=0:enable='gte(t,16.12)'" -c:a aac -b:a 256k raw_mute.mp4
REMOVE = [
    (0.00, 0.34),     # belum mula bercakap
    (3.00, 3.52),     # "okey" selepas "poster" + jeda
    (6.28, 6.50),     # "okey" sebelum "sangat cantik" ("s" bermula 6.50)
    (7.94, 8.74),     # jeda + "aa/nah" sebelum "saiz"
    (13.72, 13.98),   # jeda selepas "dengan"
]
SRC_END = 16.50
TAIL = 0.45
PUNCH_Y = 0.02

END = 14.18
CAPTION_Y = 1200      # bawah stiker putih (kapsyen putih tenggelam atas kertas putih)
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju oren/merah + jentera merah

CAPTIONS = [
    (1.26, [("Stiker", 0.10, False), ("Hilux", 0.54, True)]),
    (2.06, [("ataupun", 1.28, False)]),
    (2.70, [("poster", 2.08, True)]),
    (3.52, [("Tampal", 2.74, False), ("pada", 3.22, False)]),
    (4.20, [("bahagian", 3.54, False), ("kanan", 3.90, True)]),
    (4.64, [("dan", 4.22, False), ("kiri", 4.38, True)]),
    (5.44, [("kenderaan", 4.66, False)]),
    (6.22, [("Sangat", 5.48, False), ("cantik", 5.78, True)]),
    (6.94, [("stiker", 6.30, False), ("ni", 6.62, False)]),
    (8.24, [("Saiz", 7.00, True), ("dia pun", 7.22, False), ("besar", 7.68, True)]),
    (9.64, [("Harga", 8.44, False), ("sangat", 8.78, False), ("murah", 9.16, True)]),
    (10.96, [("Nak buat", 9.72, False), ("pun", 10.10, False), ("senang", 10.28, True)]),
    (11.74, [("Berminat", 11.02, False), ("dengan", 11.38, False)]),
    (12.90, [("stiker", 11.78, True), ("Hilux", 12.20, True), ("ni", 12.58, False)]),
    (14.18, [("dapatkan", 12.96, False), ("di beg", 13.22, True), ("kuning", 13.42, True)]),
]
HOOK = dict(end=2.70, y=60, kicker="stiker", title="Hilux",
            options=[("Stiker Hilux", "01"), ("Poster", "02")], select_at=[0.30, 2.08])
SECTIONS = [
    (2.74, 6.96, "kelebihan", "1 / 2", "tampal kanan & kiri"),
    (7.00, 10.98, "kelebihan", "2 / 2", "saiz besar, harga murah"),
]
STICKERS = [
    (3.90, 5.46, "kanan ✓", 50, 260, 2.0),
    (4.38, 5.46, "kiri ✓", 80, 340, -1.5),
    (5.78, 6.94, "sangat cantik ✓", 50, 260, 2.0),
    (7.68, 10.96, "saiz besar ✓", 50, 260, 2.0),
    (9.16, 10.96, "harga murah ✓", 80, 340, -1.5),
    (10.28, 10.96, "senang ✓", 50, 420, 1.5),
]
CIRCLES = []
PHOTOS = [  # gambar listing owner (assets/products/stiker_hilux) – rupa bila dah ditampal, atas kertas putih
    (3.90, 6.94, "stiker_hilux_assets/kanan_kiri.jpg", 560, 770, 460, 2.5),
]
BIG_WORDS = []
COVERS = [  # at = masa video ASAL; teks di bawah stiker
    dict(at=12.6, text_up=-380, name="Stiker Hilux", points=["Kanan & kiri", "Saiz besar", "Harga murah"]),
    dict(at=5.0, text_up=-380, name="Stiker Hilux", points=["Sangat cantik", "Saiz besar", "Harga murah"]),
]
# muka sampai tepi atas masa CTA -> tajuk atas kertas putih (y 780)
CTA = dict(title="murah", title_at=11.02, title_y=780, card_at=11.78, card_y=1460,
           card_label="Stiker Hilux", name="Stiker Hilux", tags="kanan & kiri · saiz besar",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
