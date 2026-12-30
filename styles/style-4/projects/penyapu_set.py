# Set Penyapu + penyodok (Drive 1_I1DNgIXbFhgRaseZKobJ79Ee2pfmog9)
# produk sama dengan styles/style-2/projects/penyapu.py (video lain)
# RAW = raw_m.mp4: bunyi kamera selepas "beg kuning" disenyapkan
#   ffmpeg -i raw.mp4 -c:v copy -af "volume=0:enable='gte(t,44.50)'" -c:a aac -b:a 192k raw_m.mp4
# RAW akhir = raw_b.mp4: label botol air + nama dapur gas di latar dikaburkan (tools/blur_label.py):
#   raw_m → b1: --scene 8.35,11.25,9.4:60,800,120,130:-110,670,255,150 --scene 15.2,18.2,16.7:160,940,110,60:-10,930,130,70
#     --scene 27.25,28.35,27.5:40,690,180,50:50,680,135,70 --scene 29.1,30.4,29.3:110,725,230,50:165,713,125,70
#     --scene 31.0,32.85,31.6:130,850,230,50:180,838,125,70 --scene 33.9,36.75,35.6:90,890,220,50:138,878,126,70
#   b1 → b2: --scene 8.13,10.3,9.294:90,185,230,60:78,170,136,90 --fix 9.67,10.3:60,-40,170,170
#     --scene 12.2,13.05,12.659:65,272,200,84:-150,360,245,178 --scene 13.12,13.75,13.392:0,95,240,60:-30,72,130,95 --fix 13.1,13.27:-10,-50,150,130
#   b2 → raw_b: --scene 8.1,8.36,8.33:100,1000,150,120:0,1000,150,200 --fix 8.05,8.36:-40,1040,170,340
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.17, 1.43),    # "haa" sebelum "tengok"
    (4.72, 5.49),    # bunyi barang + "haa" sebelum "buka"
    (11.20, 12.29),  # "okey" + "haa" sebelum "selain" ("s" mula 12.30)
    (15.60, 16.24),  # "okey" + bunyi berus sebelum "buat"
    (18.68, 19.02),  # "haa" sebelum "sapu" ("s" mula 19.03)
    (24.55, 27.32),  # demo + "okey" + "haa" sebelum "lepas guna"
    (28.25, 29.18),  # "ni" sebelum "kita lekat"
    (32.75, 34.01),  # bunyi lipat + "ni" sebelum "sekiranya"
    (38.38, 38.66),  # "haa" sebelum "kita buat"
]
SRC_END = 45.20
PAD = 0.12
MIN_SILENCE = 0.42   # 0.36 memotong pergerakan lipat jadi serpihan < 0.6 s
TAIL = 0.75
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 34.04
HEAD_Y = 700          # dada (kepala dekat atas dalam kebanyakan shot)
LABEL_Y = 46
CAPTION_Y = 1640
CAPTION_PILL = True   # lantai cerah
PHOTO = dict(at=8.6, crop=(150, 1290, 700, 532))
G = lambda *p: list(p)
CAPTIONS = [
    (1.16, [("Set", 0.24, False), ("penyapu", 0.50, True)]),
    (2.32, [("tengok", 1.18, False), ("satu tempat", 1.62, True)]),
    (3.70, [("saja", 2.32, False), ("melekat", 2.70, True), ("kat sini", 3.18, False)]),
    (4.60, [("Nak", 3.76, False), ("guna", 3.96, True)]),
    (5.40, [("buka", 4.64, True), ("ni", 4.92, False)]),
    (7.05, [("ini kita", 5.46, False), ("tanggalkan", 5.98, True), ("saja", 6.56, False)]),
    (7.70, [("Lepas tu", 7.22, False)]),
    (8.72, [("kita", 7.72, False), ("boleh guna", 7.98, False)]),
    (10.00, [("untuk nak", 8.72, False), ("sapu lantai", 9.06, True)]),
    (11.42, [("Selain nak", 10.06, False), ("sapu lantai", 10.44, False)]),
    (12.60, [("kita nak", 11.48, False), ("sapu dinding", 11.76, True)]),
    (13.28, [("pun", 12.60, False), ("boleh", 12.80, True)]),
    (14.38, [("Buat", 13.38, False), ("macam tu", 13.60, False)]),
    (15.60, [("dia akan jadi", 14.42, False), ("macam ni", 14.92, True)]),
    (17.10, [("Sapu", 15.72, False), ("bahagian", 16.02, False), ("dinding", 16.36, True)]),
    (17.88, [("buang", 17.30, False), ("habuk", 17.46, True)]),
    (19.06, [("buang", 17.90, False), ("sarang labah-labah", 18.10, True)]),
    (20.34, [("ke apa semua", 19.06, False), ("boleh", 19.72, True)]),
    (21.34, [("Lepas", 20.40, False), ("guna", 20.64, True)]),
    (22.50, [("kita", 21.40, False), ("lekat", 21.58, True), ("kat sini", 21.94, False)]),
    (23.95, [("Ini kita", 22.56, False), ("lipat", 23.18, True)]),
    (25.10, [("Sekiranya", 24.24, False)]),
    (26.40, [("ada apa-apa", 25.10, False), ("yang melekat", 25.76, True)]),
    (27.42, [("kat", 26.42, False), ("bawah ni", 26.80, False)]),
    (28.66, [("kita buat", 27.50, False), ("macam tu", 27.98, True)]),
    (30.18, [("dia akan", 28.70, False), ("tanggal", 29.10, True), ("sendiri", 29.58, True)]),
]
HOOK = dict(end=2.70, x=40, y=14, kicker="Senang simpan", title="Set penyapu.", title_at=0.24,
            sub=[(G(("Melekat ", False), ("satu tempat", True), (".", False)), 1.62)])
LABELS = [
    (3.76, 7.05, "cara guna"),
    (7.22, 13.28, "kegunaan"),
    (13.38, 17.10, "sapu dinding"),
    (20.40, 22.50, "lepas guna"),
    (22.60, 23.95, "boleh lipat"),   # tiada tajuk: berus + penyodok di paras tajuk
    (24.24, 27.42, "bersihkan berus"),
]
HEADLINES = [
    (5.98, 7.05, G(("Tanggal", True), (" saja.", False))),
    (9.06, 10.02, G(("Sapu ", False), ("lantai", True), (" ✓", True))),
    (11.76, 13.28, G(("Sapu ", False), ("dinding", True), (" ✓", True))),
    (20.64, 21.36, G(("Lepas ", False), ("guna?", True))),
    (21.58, 22.50, G(("Lekat", True), (" kat sini.", False))),
    (25.76, 27.42, G(("Ada yang ", False), ("melekat?", True))),
    (29.00, 30.12, G(("Tanggal ", False), ("sendiri.", True))),
]
PANELS = [
    dict(start=17.10, end=20.36, label="sapu dinding", title=("Semua", "boleh."),
         items=[(17.22, "01", G(("Bahagian ", False), ("dinding", True))),
                (17.50, "02", G(("Buang ", False), ("habuk", True))),
                (18.10, "03", G(("Sarang ", False), ("labah-labah", True)))]),
]
CTA = dict(at=30.22, y=1190, photo_y=780, kicker="MELEKAT SATU TEMPAT",
           name=[G(("Set", False)), G(("Penyapu", True))],
           desc=G(("Sapu lantai & dinding. ", False), ("Senang simpan", True), (".", False)),
           button="Tekan beg kuning", button_at=31.40)
COVERS = [  # at = masa video ASAL
    dict(at=42.4, y=730, label="penyapu + penyodok", kicker="Melekat satu tempat", name=[G(("Set", False)), G(("Penyapu", True))],
         points=[]),
    dict(at=20.3, y=1100, label="sapu dinding", kicker="Lantai & dinding", name=[G(("Set", False)), G(("Penyapu", True))],
         points=[G(("Buang ", False), ("habuk", True)), G(("Sarang ", False), ("labah-labah", True))]),
]
