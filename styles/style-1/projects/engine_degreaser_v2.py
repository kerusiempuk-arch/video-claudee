# Engine degreaser (Drive 1BBnurXwSmg7LZBDiUc5raCGhXIOhpRYx). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# RAW = raw_noplate.mp4 (plate kereta kecil di garaj belakang, 38.1–39.3 s): blur_plate_track.py --range 38.1:39.3, seed setiap 0.1 s
#   (tengah plate x,y: 38.2 842,1045 · 38.3 881,1046 · 38.4 924,1046 · 38.5 965,1046 · 38.6 1002,1044 · 38.7 1022,1044 · 38.8 1028,1040
#    · 38.9 1028,1035 · 39.0 1035,1030 · 39.1 1042,1025 · 39.16 1050,1021; kotak 34x14)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (7.66, 7.87),    # "okay"
    (8.80, 9.60),    # jeda (bising latar)
    (12.66, 13.06),  # "okay"
    (16.55, 28.60),  # "tengok macam ... kelodak minyak hitam" take pertama (diulang lengkap 28.6 s) + jeda panjang
    (32.40, 33.76),  # jeda + "ah"
    (39.17, 39.87),  # jeda (bising latar) antara "berminat" dan "klik"
]
SRC_END = 40.80       # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.4         # muka di awal & hujung, enjin (close-up) di tengah

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 23.08
CAPTION_Y = 900       # hujung video: muka rendah dalam frame, 740 kena mulut
CAPTION_ACCENT = (255, 212, 59, 255)   # baju gelap ungu-coklat: biru tenggelam
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = {"exposure": 0.2, "shadows": 0.5, "blacks": 0.1}   # lawan cahaya: muka + baju gelap

CAPTIONS = [
    (1.40, [("Sekarang", 0.00, False), ("aku", 0.70, False), ("dah", 0.92, False)]),
    (3.06, [("cuci", 1.70, True), ("minyak", 2.42, False), ("hitam", 2.78, True)]),
    (3.82, [("yang", 3.06, False), ("melekat", 3.18, False), ("pada", 3.56, False)]),
    (4.98, [("engine", 3.82, True), ("kereta", 4.08, False), ("aku", 4.48, False)]),
    (5.86, [("menggunakan", 4.98, False), ("ini", 5.62, False)]),
    (6.84, [("engine", 5.86, True), ("degreaser", 6.16, True)]),
    (7.92, [("Tengok", 6.86, False), ("hasil", 7.16, True), ("dia", 7.50, False)]),
    (8.66, [("Tengok", 8.00, False), ("sini", 8.26, False)]),
    (9.68, [("dah", 8.68, False), ("berkilat", 8.84, True), ("dah", 9.38, False)]),
    (10.32, [("seperti", 9.72, False), ("baru", 10.10, True)]),
    (12.00, [("Tengok", 10.34, False), ("sebelah sini", 10.54, False), ("pula", 11.02, False)]),
    (12.86, [("sini", 12.10, False), ("aku", 12.64, False)]),
    (13.95, [("belum buat", 12.86, True), ("lagi", 13.36, False)]),
    (14.90, [("Tengok", 14.12, False), ("sebelah", 14.40, False), ("sini", 14.64, False)]),
    (16.60, [("macam", 14.92, False), ("kelodak", 15.20, True), ("minyak hitam", 15.60, True)]),
    (17.48, [("masih", 16.66, False), ("ada", 16.98, False), ("lagi", 17.22, False)]),
    (18.28, [("Sangat", 17.54, False), ("senang", 17.86, True)]),
    (19.30, [("nak", 18.28, False), ("cuci", 18.50, False), ("engine", 18.82, True)]),
    (20.46, [("ataupun", 19.30, False), ("bahagian", 19.78, False)]),
    (21.86, [("apa-apa", 20.46, False), ("yang", 20.84, False), ("berminyak", 21.04, True)]),
    (22.42, [("Berminat", 21.90, False)]),
    (23.08, [("klik", 22.44, False), ("beg", 22.64, True), ("kuning", 22.78, True)]),
]
# muka tinggi (tajuk y=100 tutup mata) -> y=540, bawah dagu; tajuk pendek supaya tak kena baju gelap
HOOK = dict(end=6.80, y=540, kicker="engine seperti", title="baru",
            options=[("Minyak hitam", "01"), ("Engine kereta", "02")], select_at=[2.42, 3.82])
SECTIONS = [
    (6.86, 10.32, "kelebihan", "1 / 3", "hasil lepas cuci"),
    (10.34, 17.50, "kelebihan", "2 / 3", "berbanding belum cuci"),
    (17.54, 21.86, "kelebihan", "3 / 3", "sangat senang cuci"),
]
STICKERS = [
    (8.84, 10.28, "dah berkilat ✓", 50, 260, 2.0),
    (9.72, 10.28, "seperti baru ✓", 80, 340, -1.5),
    (12.86, 17.45, "belum cuci ✗", 50, 260, 2.0),
    (15.20, 17.45, "kelodak ✗", 80, 340, -1.5),
    (15.92, 17.45, "minyak hitam ✗", 110, 420, 1.5),
    (18.82, 21.80, "engine ✓", 50, 260, 2.0),
    (21.04, 21.80, "berminyak ✓", 80, 340, -1.5),
]
CIRCLES = []
COVERS = [
    dict(at=40.5, name="Engine Degreaser", points=["Senang cuci", "Berkilat", "Seperti baru"], text_up=-400),
    dict(at=0.8, name="Engine Degreaser", points=["Minyak hitam", "Kelodak", "Senang cuci"], text_up=-660),
]
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="berkilat", title_at=21.90, title_y=200, card_at=22.10, card_y=1460,
           card_label="Engine Degreaser", name="Engine Degreaser", tags="senang cuci · berkilat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
