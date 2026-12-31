# Glass polishing liquid – cermin belakang kereta (Drive 1lIY1yohzOjy-H4NQ2mzUQ2cKRtbPqBgx). Bina: python3 -I styles/style-1/build.py <raw_noplate.mp4> <fail ini> <work_dir>
# RAW = raw_noplate.mp4 (plate besar kereta sendiri kelihatan hampir sepanjang video, dikaburkan ikut bentuk plate: SIFT + optical flow)
# blur_plate_shape.py <raw> <out> --ref 24:411,1553,964,1520,968,1669,427,1740 --ref 58:485,1598,942,1514,951,1669,518,1827
#   --ref 75:184,1469,815,1359,857,1540,213,1718 --range 18:28.5 --range 34:48.4 --range 56.8:63 --range 74.4:86.4 --range 92.7:104.1
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 18.24),   # bual/arahan sebelum mula ("okay, dah boleh")
    (25.18, 25.47),  # "okay"
    (26.90, 27.66),  # jeda + "dan"
    (28.20, 34.27),  # "okay tengok, berhenti sekejap" + "sebelah sini" kali ketiga
    (35.64, 36.50),  # "apa ni"
    (37.52, 38.75),  # jeda + bunyi pendek
    (42.72, 43.78),  # bunyi pendek
    (48.10, 57.10),  # "okay kita tengok…" + lap (tak jelas)
    (62.78, 74.68),  # siram air, bualan + "okay"
    (78.85, 82.76),  # ayat tak jelas + "okay"
    (86.03, 92.97),  # "sebelah sini… sini atas…" (tak jelas, diulang lengkap 93 s)
    (98.70, 99.62),  # jeda
]
SRC_END = 104.10
TAIL = 0.45
PUNCH_Y = 0.4

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 41.99
CAPTION_Y = 800       # muka kanan: 680 kena dagu masa CTA
CARD_Y = 1420
ZOOM = 0.04
SFX_WHOOSH = "drop"   # produk cuci + siram air
CAPTION_ACCENT = (255, 212, 59, 255)   # cermin gelap / baju biru muda: biru tenggelam

CAPTIONS = [
    (1.48, [("Sekarang", 0.10, False), ("aku", 0.70, False), ("nak", 0.98, False)]),
    (2.86, [("cuci", 1.50, True), ("cermin", 2.16, True), ("kereta", 2.50, False)]),
    (3.86, [("belakang", 2.86, False), ("aku", 3.30, False), ("ni", 3.48, False)]),
    (5.10, [("pakai", 3.66, False), ("glass polishing", 3.88, True), ("liquid", 4.62, True)]),
    (6.86, [("Tengok", 5.14, False), ("watermark", 5.76, True), ("sangat banyak", 6.08, False)]),
    (7.54, [("Tengok", 6.94, False)]),
    (8.72, [("sebelah sini", 7.62, False), ("sebelah sini", 8.18, False)]),
    (10.10, [("Aku", 8.76, False), ("sapu", 9.10, True), ("watermark", 9.40, True)]),
    (11.12, [("glass", 10.14, True), ("polishing", 10.45, True), ("ni", 10.88, False)]),
    (11.95, [("Sebelah", 11.18, False), ("sini", 11.60, False)]),
    (13.12, [("aku", 12.00, False), ("biarkan", 12.30, True), ("dulu", 12.76, False)]),
    (14.85, [("Sekarang", 13.18, False), ("aku", 13.82, False), ("sapu saja", 14.08, True)]),
    (16.44, [("Sapu saja", 14.95, True), ("pada cermin", 15.60, False), ("ni", 16.22, False)]),
    (17.62, [("Kita", 16.48, False), ("tengok", 16.66, False), ("lepas ni", 16.96, False)]),
    (19.06, [("hasil", 17.76, True), ("perbezaan", 18.18, True), ("dia", 18.94, False)]),
    (20.42, [("Sekarang", 19.10, False), ("tengok", 19.64, False)]),
    (21.50, [("perbezaan", 20.46, True), ("dia", 21.15, False)]),
    (23.30, [("Sini", 21.50, False), ("aku dah", 22.26, False), ("polish", 22.76, True)]),
    (24.76, [("Sini", 23.40, False), ("aku belum", 23.86, True), ("polish", 24.44, True)]),
    (26.24, [("Tengok", 24.80, False), ("perbezaan", 25.38, True), ("dia", 26.00, False)]),
    (28.12, [("Watermark", 26.45, True), ("masih", 27.82, False)]),
    (28.88, [("melekat", 28.12, True), ("di sini", 28.54, False)]),
    (30.60, [("Tengok", 28.95, False), ("sini", 29.70, False), ("lancar", 30.06, True)]),
    (32.22, [("air", 30.62, False), ("turun", 30.90, False), ("dengan laju", 31.44, True)]),
    (33.10, [("Sebelah", 32.25, False), ("sini", 32.78, False)]),
    (34.92, [("tengok", 33.15, False), ("watermark", 33.85, True), ("masih", 34.58, False)]),
    (35.84, [("penuh", 34.94, True), ("di sini", 35.28, False)]),
    (37.50, [("Aku", 35.90, False), ("belum sapu", 36.18, True), ("lagi di sini", 36.98, False)]),
    (38.95, [("Berminat", 37.55, False), ("dengan", 38.04, False)]),
    (40.74, [("glass", 38.98, True), ("polishing", 39.48, True), ("liquid ni", 40.10, True)]),
    (41.99, [("dapatkan", 40.76, False), ("di beg", 41.18, True), ("kuning", 41.38, True)]),
]
HOOK = dict(end=5.10, y=100, kicker="cuci cermin", title="kereta",
            options=[("Cermin belakang", "01"), ("Glass polishing", "02")], select_at=[2.16, 3.88])
SECTIONS = [
    (8.76, 19.06, "kelebihan", "1 / 3", "sapu saja pada cermin"),
    (19.10, 28.90, "kelebihan", "2 / 3", "nampak perbezaan"),
    (28.95, 37.50, "kelebihan", "3 / 3", "air turun laju"),
]
STICKERS = [
    (5.76, 8.70, "watermark ✗", 50, 260, 2.0),
    (6.40, 8.70, "sangat banyak ✗", 80, 340, -1.5),
    (9.10, 17.60, "sapu ✓", 50, 260, 2.0),
    (12.30, 17.60, "biarkan dulu ✓", 80, 340, -1.5),
    (14.95, 17.60, "sapu saja ✓", 110, 420, 1.5),
    (22.60, 28.85, "dah polish ✓", 50, 260, 2.0),
    (24.05, 28.85, "belum polish ✗", 80, 340, -1.5),
    (30.06, 32.40, "lancar ✓", 50, 260, 2.0),
    (30.90, 32.40, "air turun laju ✓", 80, 340, -1.5),
    (33.85, 37.45, "watermark ✗", 50, 260, 2.0),
    (36.18, 37.45, "belum sapu ✗", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=102.3, name="Glass Polishing Liquid", points=["Sapu saja", "Watermark", "Air turun laju"], text_up=-380),
    dict(at=41.5, name="Glass Polishing Liquid", points=["Cermin kereta", "Watermark", "Sapu saja"], text_up=-640),
]
CTA = dict(title="polish", title_at=37.55, title_y=200, card_at=38.98, card_y=1460,
           card_label="Glass Polishing Liquid", name="Glass Polishing", tags="cermin kereta · sapu saja",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
