# Mesin gunting rambut Kemei, satu set dalam kotak (Drive 11yW4v4G3xadwYKe_Gn1LYHvyYfnVHIEx) — tangan + produk, tiada muka
# Diluluskan owner; render akhir + cover
# Senyapkan bunyi selepas "kuning" dulu, build guna raw_mute.mp4:
#   ffmpeg -i raw.mp4 -map 0:v:0 -map 0:a:0 -c:v copy -af "volume=0:enable='gte(t,39.86)'" -c:a aac -b:a 256k raw_mute.mp4
REMOVE = [
    (0.00, 1.20),     # "mesin" pertama (ulangan)
    (3.17, 3.478),    # "aa" sebelum "tengok"
    (4.98, 5.93),     # jeda + bunyi kotak
    (13.40, 14.42),   # "okey" + "aa" sebelum "sesuai"
    (18.88, 20.02),   # "okey" + "aa" sebelum "tak payah"
    (23.02, 23.31),   # "ha" sebelum "ni kabel"
    (24.52, 25.10),   # jeda + "aa" sebelum "terus"
    (26.12, 27.52),   # jeda + "okey" sebelum "bunyi"
    (30.32, 30.605),  # "ha" sebelum "tengok"
    (31.36, 31.78),   # jeda sebelum mesin dihidupkan
    (32.28, 32.635),  # "ha" sebelum "memang lembut"
    (33.52, 33.86),   # "okey" sebelum "ada indikator"
    (35.34, 35.54),   # jeda
]
SRC_END = 40.24
TAIL = 0.45
PUNCH_Y = 0.5         # tiada muka

END = 29.63
CAPTION_Y = 680
CAPTION_Y_RANGES = [(11.9, 12.7, 890), (12.75, 13.7, 775)]   # logo terang di belakang kapsyen
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # mesin hitam/biru di belakang kapsyen
BRIGHTEN = {"exposure": 0.25, "shadows": 0.25, "blacks": 0.05}   # bilik malap (YAVG ~95), produk hitam

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.36, W_(("Mesin", 0.00, False), ("gunting", 0.46, True), ("rambut", 0.88, True))),
    (1.98, W_(("Kemei.", 1.36, True),)),
    (2.62, W_(("Tengok,", 2.00, False), ("beli", 2.40, False))),
    (3.52, W_(("satu", 2.62, True), ("set", 2.92, True), ("terus.", 3.14, False))),
    (4.58, W_(("Pelapik", 3.58, True), ("dia,", 4.14, False))),
    (5.44, W_(("minyak", 4.76, True), ("dia,", 5.08, False))),
    (6.56, W_(("kabel tu", 5.56, True), ("nak", 6.02, False), ("cas,", 6.28, False))),
    (7.46, W_(("dan", 6.66, False), ("berus", 6.92, True), ("dia", 7.24, False))),
    (8.70, W_(("untuk kita", 7.46, False), ("nak", 7.84, False), ("cuci.", 8.04, True))),
    (9.82, W_(("Lepas", 8.84, False), ("buat", 9.26, False), ("kerja,", 9.52, False))),
    (10.52, W_(("potong", 9.84, False), ("rambut.", 10.08, True))),
    (11.24, W_(("Sesuai", 10.56, True), ("untuk", 10.86, False), ("nak", 11.04, False))),
    (12.00, W_(("gunting", 11.24, False), ("rambut", 11.58, False))),
    (12.76, W_(("anak-anak,", 12.00, True),)),
    (13.62, W_(("terutama", 12.80, False), ("sekali", 13.16, False))),
    (14.96, W_(("yang dah", 13.78, False), ("bersekolah", 14.10, True), ("tu.", 14.70, False))),
    (16.02, W_(("Tak payah", 15.00, True), ("nak", 15.40, False), ("serabut", 15.56, True))),
    (16.80, W_(("dengan", 16.02, False), ("wire.", 16.28, True))),
    (17.90, W_(("Kita", 16.86, False), ("cas", 17.20, True), ("saja.", 17.46, True))),
    (19.02, W_(("Ni kabel", 18.02, True), ("dah ada", 18.48, False), ("ni,", 18.86, False))),
    (20.06, W_(("terus", 19.06, False), ("boleh", 19.24, False), ("potong.", 19.44, True))),
    (20.92, W_(("Bunyi", 20.10, True), ("dia", 20.44, False), ("pun", 20.72, False))),
    (22.04, W_(("memang", 20.92, False), ("smooth", 21.22, True), ("saja.", 21.64, False))),
    (22.86, W_(("Tengok,", 22.08, False), ("aku", 22.36, False), ("buat.", 22.62, False))),
    (24.10, W_(("Memang", 23.28, False), ("lembut.", 23.60, True))),
    (25.62, W_(("Ada", 24.20, False), ("indikator", 24.42, True), ("bateri", 24.92, True), ("lagi.", 25.30, False))),
    (26.52, W_(("Berminat", 25.70, False), ("dengan", 26.24, False))),
    (27.24, W_(("mesin", 26.54, True), ("rambut", 26.86, True))),
    (28.36, W_(("daripada", 27.24, False), ("Kemei", 27.70, True), ("ni,", 28.10, False))),
    (29.63, W_(("dapatkan", 28.40, False), ("di beg", 28.78, True), ("kuning.", 28.96, True))),
]
HOOK = dict(end=3.50, y=1080, title_color=(255, 255, 255), kicker="mesin gunting rambut", title="kemei",
            options=[("Gunting rambut", "01"), ("Beli satu set", "02")], select_at=[0.46, 2.40])
SECTIONS = [
    (3.55, 8.74, "kelebihan", "1 / 4", "lengkap satu set"),
    (8.80, 14.96, "kelebihan", "2 / 4", "sesuai rambut anak-anak"),
    (15.00, 20.06, "kelebihan", "3 / 4", "cas saja, tak serabut"),
    (20.10, 25.66, "kelebihan", "4 / 4", "smooth & lembut"),
]
STICKERS = [
    (3.70, 8.66, "pelapik ✓", 50, 1300, 2.0),
    (4.84, 8.66, "minyak ✓", 80, 1380, -1.5),
    (5.64, 8.66, "kabel cas ✓", 50, 1460, 1.5),
    (6.92, 8.66, "berus cuci ✓", 80, 1540, -1.5),
    (12.00, 14.90, "anak-anak ✓", 50, 260, 2.0),
    (14.10, 14.90, "dah sekolah ✓", 80, 340, -1.5),
    (15.56, 20.00, "serabut wire ✗", 50, 260, 2.0),
    (17.20, 20.00, "cas saja ✓", 80, 340, -1.5),
    (21.22, 25.60, "bunyi smooth ✓", 50, 260, 2.0),
    (23.60, 25.60, "lembut ✓", 80, 340, -1.5),
    (24.42, 25.60, "indikator bateri ✓", 50, 420, 1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=1.4, text_up=-520, name="Mesin Rambut Kemei", points=["Lengkap satu set", "Cas saja", "Bunyi smooth"]),
    dict(at=34.5, text_up=-560, name="Mesin Rambut Kemei", points=["Indikator bateri", "Tak serabut wire", "Sesuai anak-anak"]),
]
CTA = dict(title="lembut", title_at=25.70, title_y=230, card_at=26.54, card_y=1460,
           card_label="Mesin Rambut", name="Kemei", tags="satu set · cas saja · smooth",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
