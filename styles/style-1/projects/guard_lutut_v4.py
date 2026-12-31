# Guard Lutut v4 (Drive 1YwUz_Ay5AvKA-84CtaO8-5IJA_640ntf) — berdiri di luar, langit biru, baju oren
# Senyapkan bunyi selepas "kuning" dulu, build guna raw_mute.mp4:
#   ffmpeg -i raw.mp4 -map 0:v:0 -map 0:a:0 -c:v copy -af "volume=0:enable='gte(t,39.52)'" -c:a aac -b:a 256k raw_mute.mp4
REMOVE = [
    (0.00, 0.84),     # belum mula bercakap (angin)
    (4.18, 4.88),     # jeda (angin) + "aa" sebelum "dia akan tegak"
    (6.42, 6.74),     # "aa" sebelum "sebabnya"
    (7.28, 7.84),     # jeda (angin) selepas "sebabnya"
    (11.20, 11.56),   # jeda (angin) selepas "menyokong"
    (13.38, 16.62),   # "aa, bahagian tempurung lutut" (ulangan pertama) + jeda
    (19.99, 22.06),   # "okey" + jeda
    (27.00, 27.97),   # jeda (angin) selepas "warna"
    (37.02, 37.60),   # jeda selepas "berminat dengan"
]
SRC_END = 39.90
TAIL = 0.45
PUNCH_Y = 0.05

END = 29.26
CAPTION_Y = 800
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju oren + produk ungu

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.02, W_(("Pelindung", 0.00, False), ("lutut", 0.52, True))),
    (2.26, W_(("ataupun", 1.04, False), ("guard", 1.52, True), ("lutut", 1.76, True))),
    (3.32, W_(("Tengok", 2.28, False), ("aku", 2.68, False), ("lipat", 2.94, True))),
    (4.00, W_(("dia", 3.38, False), ("akan", 3.54, False), ("tegak", 3.72, True))),
    (4.84, W_(("dengan", 4.02, False), ("sendiri", 4.26, True))),
    (6.14, W_(("Sebabnya", 4.92, False), ("dalam ni", 5.62, False))),
    (7.56, W_(("dia ada", 6.20, False), ("macam", 6.44, False), ("tulang", 6.80, True))),
    (8.76, W_(("membantu", 7.60, False), ("menyokong", 8.08, True))),
    (9.74, W_(("benda ni", 8.80, False), ("supaya", 9.32, False))),
    (10.62, W_(("tak", 9.76, True), ("menggelebeh", 9.96, True))),
    (11.68, W_(("Bahagian", 10.68, False), ("tempurung", 10.94, True), ("lutut", 11.34, True))),
    (13.12, W_(("dia ada", 11.74, False), ("span", 12.04, True), ("tambahan", 12.42, True))),
    (14.02, W_(("lagi", 13.28, False), ("tebal", 13.56, True))),
    (15.56, W_(("Dia punya", 14.10, False), ("getah", 14.74, True), ("pun", 15.26, False))),
    (16.50, W_(("sangat", 15.58, False), ("kuat", 16.08, True))),
    (17.70, W_(("Ada", 16.58, False), ("pelbagai", 16.74, False), ("saiz", 17.16, True))),
    (19.02, W_(("ada", 17.80, False), ("pelbagai", 17.96, False), ("warna", 18.38, True))),
    (20.10, W_(("Selalu", 19.06, False), ("jogging", 19.38, True))),
    (20.60, W_(("jalan", 20.14, True),)),
    (21.56, W_(("jungle", 20.62, True), ("trekking", 20.94, True))),
    (22.16, W_(("naik", 21.60, False), ("bukit", 21.78, True))),
    (22.92, W_(("turun", 22.20, False), ("bukit", 22.42, True))),
    (23.46, W_(("naik", 22.94, False), ("tangga", 23.08, True))),
    (24.44, W_(("turun", 23.48, False), ("tangga", 23.70, True), ("tu", 24.20, False))),
    (26.14, W_(("ni", 24.50, False), ("sangat", 25.06, False), ("membantu", 25.30, True))),
    (26.90, W_(("Berminat", 26.18, False), ("dengan", 26.58, False))),
    (27.84, W_(("guard", 26.94, True), ("lutut", 27.24, True), ("ni", 27.56, False))),
    (29.26, W_(("dapatkan", 27.88, False), ("di beg", 28.22, True), ("kuning", 28.38, True))),
]
HOOK = dict(end=4.86, y=100, kicker="guard", title="lutut",
            options=[("Bila dilipat", "01"), ("Tegak sendiri", "02")], select_at=[2.94, 3.72])
SECTIONS = [
    (4.92, 10.64, "kelebihan", "1 / 4", "ada macam tulang"),
    (10.68, 14.06, "kelebihan", "2 / 4", "span tempurung lutut"),
    (14.10, 19.02, "kelebihan", "3 / 4", "getah sangat kuat"),
    (19.06, 26.14, "kelebihan", "4 / 4", "jogging, bukit, tangga"),
]
STICKERS = [
    (6.80, 9.70, "macam tulang ✓", 50, 260, 2.0),
    (8.08, 9.70, "menyokong ✓", 80, 340, -1.5),
    (9.76, 10.62, "tak menggelebeh ✓", 685, 260, 2.0),
    (12.04, 14.02, "span tambahan ✓", 50, 260, 2.0),
    (13.56, 14.02, "lagi tebal ✓", 80, 340, -1.5),
    (16.08, 16.54, "getah kuat ✓", 50, 260, 2.0),
    (17.16, 19.00, "pelbagai saiz ✓", 730, 260, 2.0),
    (18.38, 19.00, "pelbagai warna ✓", 720, 340, -1.5),
    (19.38, 21.56, "jogging ✓", 740, 260, 2.0),
    (20.62, 21.56, "jungle trekking ✓", 680, 340, -1.5),
    (21.78, 24.44, "naik turun bukit ✓", 670, 260, 2.0),
    (23.08, 24.44, "naik turun tangga ✓", 650, 340, -1.5),
]
CIRCLES = []
PHOTOS = [  # guna semula gambar listing dari guard_lutut.py
    (6.80, 9.70, "guard_lutut_assets/dalam.jpg", 30, 1440, 380, -2.5),
    (19.38, 21.54, "guard_lutut_assets/jogging.jpg", 680, 440, 345, 2.5),
    (21.78, 24.44, "guard_lutut_assets/bukit.jpg", 680, 440, 345, -2.5),
]
BIG_WORDS = []
COVERS = [
    dict(at=38.0, text_up=110, name="Guard Lutut", points=["Span tambahan", "Tegak sendiri", "Getah kuat"]),
    dict(at=16.3, text_up=600, name="Guard Lutut", points=["Jogging", "Naik bukit", "Naik tangga"]),
]
CTA = dict(title="membantu", title_at=26.18, title_y=200, card_at=26.94, card_y=1520,
           card_label="Guard Lutut", name="Guard Lutut", tags="span tambahan · getah kuat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
