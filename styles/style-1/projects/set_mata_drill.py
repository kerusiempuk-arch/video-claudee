# Set Mata Drill 10 pieces (Drive 14uYDdi4VL6z2WXA_9wzMymN_WmdzrFra) — duduk bersila, muka atas; close-up set terbuka di tengah. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# Produk diturunkan sebaik habis "kuning" -> bekukan gambar dari 35.50 (suara kekal), guna raw_e.mp4:
#   ffmpeg -i raw.mp4 -vf "trim=0:35.5,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.7" -t 36.2 -c:v libx264 -crf 13 -pix_fmt yuv420p -c:a copy raw_e.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.58),
    (3.02, 5.48),     # "haa, ini" + klik buka kes + "dengan s-" (ulangan pertama)
    (8.98, 9.30),     # "mataaa" – pendekkan tarikan "aaa"
    (11.76, 12.65),   # "haa" sebelum "sangat"
    (13.52, 14.09),   # "haa" sebelum "nak tebuk"
    (17.20, 17.69),   # "haa" sebelum "nak buka"
    (18.62, 19.235),  # "haa" sebelum "lubang"
    (22.92, 23.17),   # "haa" sebelum "mata magnet"
    (25.42, 26.20),   # "haa" sebelum "kes"
    (28.36, 28.75),   # klik kes
    (32.90, 33.34),   # jeda + bunyi
]
SRC_END = 36.16
TAIL = 0.45
PUNCH_Y = 0.12

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 26.82
CAPTION_Y = 900       # duduk, muka tinggi; dada bawah tajuk putih
CAPTION_Y_RANGES = [(3.0, 4.0, 1330), (4.2, 4.82, 430), (4.83, 18.30, 1400)]   # close-up kes terbuka -> kapsyen di bawah produk
CARD_Y = 1520
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju kelabu-biru + produk oren -> kuning
BRIGHTEN = {"exposure": 0.2, "shadows": 0.3, "blacks": 0.05}   # bilik malap, muka gelap

CAPTIONS = [
    (0.94, [("Setiap", 0.03, False), ("rumah", 0.50, True)]),
    (1.60, [("patut", 0.96, False), ("ada", 1.38, False)]),
    (2.45, [("benda", 1.62, False), ("macam", 1.86, False), ("ni", 2.20, False)]),
    (3.04, [("Dengan", 2.50, False), ("set", 2.84, False)]),
    (4.02, [("10", 3.06, True), ("pieces", 3.38, True)]),
    (4.80, [("Mata", 4.25, False), ("drill", 4.46, True)]),
    (6.40, [("mata", 4.85, False), ("screwdriver", 5.62, True)]),
    (7.46, [("yang", 6.65, False), ("bermagnet", 6.90, True)]),
    (8.42, [("sangat", 7.50, False), ("sesuai", 7.86, True)]),
    (9.34, [("Nak", 8.47, False), ("tebuk", 8.60, False), ("lubang", 8.92, False)]),
    (10.22, [("pada", 9.36, False), ("kayu", 9.58, True)]),
    (11.42, [("nak tebuk", 10.25, False), ("pada", 10.76, False), ("zinc", 11.02, True)]),
    (12.44, [("nak", 11.46, False), ("buka", 11.66, False), ("skru", 11.90, True)]),
    (13.84, [("Lubang", 12.50, False), ("terutama", 12.94, False), ("sekali", 13.46, False)]),
    (15.14, [("lubang", 13.90, False), ("sempit-sempit", 14.24, True), ("pun", 15.02, False)]),
    (16.08, [("yang", 15.18, False), ("susah", 15.40, True), ("tu", 15.90, False)]),
    (17.10, [("Mata", 16.12, False), ("magnet", 16.46, True), ("ni", 16.88, False)]),
    (18.30, [("dia", 17.25, False), ("melekat", 17.46, True), ("skru", 17.88, False)]),
    (19.04, [("Kes", 18.34, True), ("dia", 18.66, False), ("pun", 18.88, False)]),
    (19.86, [("sangat", 19.06, False), ("menarik", 19.34, True)]),
    (20.50, [("Nak", 19.90, False), ("simpan", 20.06, False)]),
    (21.20, [("lagi", 20.55, False), ("kemas", 20.84, True)]),
    (22.26, [("lagi", 21.24, False), ("tersusun", 21.50, True)]),
    (23.32, [("Menjimatkan", 22.30, False), ("ruang", 22.92, True)]),
    (24.18, [("Berminat", 23.36, False), ("dengan", 23.84, False)]),
    (25.50, [("set", 24.27, False), ("mata drill", 24.56, True), ("ni", 25.18, False)]),
    (26.82, [("dapatkan", 25.56, False), ("di beg", 25.98, True), ("kuning", 26.23, True)]),
]
HOOK = dict(end=4.02, y=660, title_color=(255, 255, 255), kicker="set mata", title="drill",
            options=[("Setiap rumah", "01"), ("10 pieces", "02")], select_at=[0.03, 3.06])
SECTIONS = [
    (4.20, 8.40, "kelebihan", "1 / 4", "drill & screwdriver"),
    (8.46, 12.44, "kelebihan", "2 / 4", "kayu, zinc & skru"),
    (12.50, 18.28, "kelebihan", "3 / 4", "lubang sempit pun boleh"),
    (18.34, 23.30, "kelebihan", "4 / 4", "kes kemas, jimat ruang"),
]
STICKERS = [
    (4.46, 7.46, "mata drill ✓", 50, 225, 2.0),
    (5.62, 7.46, "mata screwdriver ✓", 80, 295, -1.5),
    (6.90, 7.46, "bermagnet ✓", 50, 365, 1.5),
    (9.58, 12.40, "kayu ✓", 50, 225, 2.0),
    (11.02, 12.40, "zinc ✓", 80, 295, -1.5),
    (11.90, 12.40, "buka skru ✓", 50, 365, 1.5),
    (14.24, 18.24, "lubang sempit ✓", 50, 1210, 2.0),
    (17.46, 18.24, "melekat skru ✓", 80, 1285, -1.5),
    (20.84, 23.26, "kemas ✓", 810, 260, 2.0),
    (21.50, 23.26, "tersusun ✓", 795, 340, -1.5),
    (22.30, 23.26, "jimat ruang ✓", 785, 420, 1.5),
]
CIRCLES = []
COVERS = [
    dict(at=35.2, name="Set Mata Drill", points=["10 pieces", "Bermagnet", "Kes kemas"], text_up=-690),
    dict(at=15.5, name="Set Mata Drill", points=["Kayu & zinc", "Buka skru", "Lubang sempit"], text_up=-560),
]
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="kemas", title_at=23.40, title_y=690, title_color=(255, 255, 255), card_at=24.27, card_y=1520,
           card_label="Set Mata Drill", name="Set Mata Drill", tags="10 pcs · magnet · kemas",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
