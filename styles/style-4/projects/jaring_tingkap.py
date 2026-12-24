# Jaring Tingkap DIY (Drive 1vk7dOtVf9SJT0bqii_JLQnhhFhDZrZyO)
# Jenama lain di latar (kotak Shilajit, botol air, pek tisu) dikaburkan DAHULU → guna rb.mp4 sebagai RAW:
#   blur_label.py raw.mp4 rb1.mp4 chk1.jpg --scene 2.7,5.9,4.3:690,1050,150,190:785,1220,130,102 \
#     --scene 12.9,17.3,14.3:40,690,130,150:55,712,130,118 --scene 17.4,31.6,23:160,590,130,150:180,602,132,124
#   blur_label.py rb1.mp4 rb.mp4 chk2.jpg --scene 2.9,5.3,4.3:890,960,120,330:880,1020,320,260
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.36),    # senyap di awal
    (6.66, 7.32),    # "okay" sebelum "jaring ni buat DIY"
    (9.86, 11.24),   # bunyi tergantung + "okay" sebelum "tak payah"
    (18.62, 20.40),  # "okay" + bunyi tergantung sebelum "Nyamuk, serangga…"
    (26.63, 27.36),  # "okay" sebelum "berminat"
]
SRC_END = 31.60
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 24.97
HEAD_Y = 165          # dinding kosong di atas kepala
LABEL_Y = 46
CAPTION_Y = 1380
SHADE = True          # dinding putih di belakang tajuk
PHOTO = dict(at=0.6, crop=(400, 480, 680, 517))   # jaring depan tingkap
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # 1.14–2.26 ("… anak/ukuh?") tak jelas → suara kekal, tiada kapsyen
    (1.14, [("Jaring", 0.12, False), ("tingkap", 0.50, True)]),
    (3.20, [("rumah", 2.52, False), ("aku", 2.78, False)]),
    (4.00, [("tingkap", 3.24, True), ("ni", 3.80, False)]),
    (4.62, [("nanti", 4.02, False), ("aku", 4.34, False), ("nak", 4.52, False)]),
    (5.50, [("pasang", 4.64, False), ("jaring", 4.92, True)]),
    (6.46, [("Jaring", 5.60, False), ("ni", 6.20, False)]),
    (7.18, [("buat", 6.48, False), ("DIY", 6.78, True)]),
    (8.02, [("sendiri", 7.20, True), ("saja", 7.62, False)]),
    (8.90, [("Tak", 8.08, False), ("payah", 8.28, False), ("nak", 8.56, False)]),
    (9.48, [("upah", 8.68, True), ("orang", 8.92, False)]),
    (10.50, [("Dia", 9.50, False), ("sangat", 9.66, False), ("kuat", 10.02, True)]),
    (11.66, [("tapi", 10.52, False), ("dia", 10.86, False), ("lembut", 11.06, True)]),
    (13.00, [("Jadinya", 11.70, False), ("nak", 12.10, False), ("pasang", 12.44, False)]),
    (13.95, [("lagi", 13.02, False), ("senang", 13.26, True)]),
    (14.76, [("lagi", 14.00, False), ("mudah", 14.14, True)]),
    (15.56, [("Nyamuk", 14.88, True)]),
    (16.36, [("serangga", 15.60, True)]),
    (17.30, [("atau", 16.42, False), ("apa-apa", 16.84, False)]),
    (18.12, [("binatang", 17.34, False)]),
    (19.18, [("serangga", 18.16, False), ("yang", 18.62, False), ("terbang", 18.78, True)]),
    (19.56, [("itu", 19.20, False)]),
    (20.10, [("dia", 19.58, False), ("tak", 19.78, False), ("dapat", 19.90, False)]),
    (20.72, [("nak", 20.12, False), ("masuk", 20.30, True)]),
]
HOOK = dict(end=4.25, x=40, y=50, kicker="Untuk tingkap", title="Jaring.", title_at=0.12,
            sub=[(G(("Tingkap ", False), ("rumah aku", True), (".", False)), 2.52)])
LABELS = [
    (5.55, 9.45, "buat sendiri"),
    (14.85, 20.70, "bila dah pasang"),
]
HEADLINES = [
    (4.36, 5.50, G(("Nak pasang ", False), ("jaring.", True))),
    (6.48, 8.02, G(("DIY ", False), ("sendiri.", True))),
    (8.08, 9.48, G(("Tak payah ", False), ("upah.", True))),
    (14.88, 15.58, G(("Nyamuk", True), (" ✗", False))),
    (15.60, 18.60, G(("Serangga", True), (" ✗", False))),
    (19.60, 20.72, G(("Tak dapat ", False), ("masuk.", True))),
]
PANELS = [
    dict(start=9.50, end=14.78, label="jaring ni", title=("Senang", "pasang."),
         items=[(10.02, "01", G(("Sangat ", False), ("kuat", True))), (11.06, "02", G(("Tapi ", False), ("lembut", True))),
                (14.00, "03", G(("Lagi ", False), ("mudah", True)))]),
]
CTA = dict(at=20.78, y=1150, kicker="PASANG SENDIRI", name=[G(("Jaring", False)), G(("Tingkap", True))],
           desc=G(("Kuat tapi lembut. ", False), ("Nyamuk tak masuk", True), (".", False)),
           button="Tekan beg kuning", button_at=21.40)
COVERS = [  # at = masa ASAL
    dict(at=23.0, label="jaring tingkap", kicker="Nyamuk tak dapat masuk", name=[G(("Jaring", False)), G(("Tingkap", True))],
         points=[G(("Pasang ", False), ("sendiri", True)), G(("Kuat ", False), ("tapi lembut", True))]),
    dict(at=0.6, label="diy sendiri", kicker="Tak payah upah orang", name=[G(("Jaring", False)), G(("Tingkap", True))],
         points=[G(("Senang ", False), ("pasang", True))]),
]
