# Perfume poket aer 6 perisa (Drive 1Uy6jQ7FzExVQ6PLgOUaX_3vtA3JImSvQ). Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>

# --- potongan, masa ikut video ASAL
REMOVE = [
    (0.00, 0.53),    # jeda sebelum perkataan pertama
    (3.26, 4.02),    # "okey"
    (27.70, 28.34),  # "ada" pertama + jeda ("dan ada… ada perisa")
    (30.84, 31.80),  # jeda + "okey, aa"
    (34.04, 34.71),  # "okey"
]
SRC_END = 41.18
TAIL = 1.2
AUDIO_END = 40.52    # "kuning" habis 40.37; selepas tu bunyi angin sahaja

# --- overlay, masa ikut video SELEPAS dipotong
END = 37.00
CAPTION_Y = 655
# kamera naik turun: caption ikut dagu (lembaran 0.5 s)
CAPTION_YS = [(0, 750), (2.56, 600), (5.30, 640), (6.36, 680), (8.10, 870), (8.72, 930), (9.64, 1060), (11.10, 930), (11.90, 890),
              (12.90, 740), (14.20, 680), (15.40, 580), (16.32, 770), (17.80, 835), (19.70, 790), (20.50, 730), (22.40, 600), (24.50, 560),
              (27.10, 680), (28.45, 700), (29.56, 670), (31.50, 710)]
CAPTION_Y_CTA = 655

CAPTIONS = [
    (1.16, [("Perfume", 0.10, ""), ("poket", 0.53, "box")]),
    (2.50, [("kecil", 1.16, ""), ("sahaja", 1.64, ""), ("saiznya", 2.18, "serif")]),
    (3.82, [("letak", 2.60, ""), ("dalam", 3.08, ""), ("bilik", 3.30, "box"), ("tidur", 3.56, "box")]),
    (4.94, [("letak", 3.88, ""), ("dalam", 4.14, ""), ("kereta", 4.36, "box")]),
    (6.30, [("letak", 4.98, ""), ("dalam", 5.30, ""), ("poket", 5.54, "box"), ("baju", 5.88, "box")]),
    (8.08, [("ataupun", 6.38, ""), ("kerja", 7.08, ""), ("pejabat", 7.54, "box")]),
    (9.62, [("letak", 8.12, ""), ("ke atas", 8.44, ""), ("meja", 8.76, "box"), ("ofis", 9.12, "box")]),
    (10.80, [("sangat", 9.66, ""), ("sesuai", 9.94, "serif")]),
    (11.88, [("Satu", 11.05, ""), ("pek", 11.46, "box"), ("ni", 11.64, "")]),
    (12.86, [("ketahanannya", 11.90, "")]),
    (14.10, [("30", 12.92, "box"), ("hari", 13.40, "box")]),
    (16.14, [("Ada", 14.26, ""), ("perisa", 14.48, ""), ("rose", 15.44, "box")]),
    (17.76, [("ada", 16.32, ""), ("perisa", 16.54, "")]),
    (19.60, [("jasmine", 17.82, "box"), ("floral", 18.36, "box"), ("delight", 18.80, "box")]),
    (21.10, [("ada", 19.72, ""), ("perisa", 19.98, ""), ("lemon", 20.54, "box")]),
    (23.30, [("ada", 21.22, ""), ("perisa", 21.46, ""), ("berry", 22.38, "box"), ("rush", 22.84, "box")]),
    (25.25, [("ada", 23.44, ""), ("perisa", 23.80, ""), ("sea", 24.56, "box"), ("breeze", 24.78, "box")]),
    (27.05, [("dan", 25.30, ""), ("ada", 25.60, ""), ("perisa", 26.24, "")]),
    (28.42, [("lavender", 27.10, "box"), ("bloom", 27.92, "box")]),
    (29.54, [("Pelbagai", 28.48, ""), ("perisa", 29.00, "serif")]),
    (30.80, [("ada", 29.58, ""), ("6", 29.90, "box"), ("semua", 30.40, "")]),
    (32.24, [("Senang", 30.95, ""), ("dibawa", 31.60, "box")]),
    (33.16, [("ke", 32.26, ""), ("mana-mana", 32.40, "serif")]),
    (34.20, [("Berminat", 33.20, ""), ("dengan", 33.74, "")]),
    (35.12, [("perfume", 34.22, "box"), ("poket", 34.56, "box"), ("ni", 34.80, "")]),
    (36.60, [("dapatkan", 35.16, ""), ("di", 35.48, ""), ("beg", 35.58, "box"), ("kuning", 35.76, "box")]),
]
HOOK = dict(start=0.15, end=2.60, text="review **perfume poket**", x=350, y=1310)  # bawah produk
CARDS = [
    dict(kind="check", start=2.60, end=10.98, kicker="01 · LETAK", title="Sangat *sesuai*",
         items=[("Bilik tidur & kereta", 4.36), ("Poket baju", 5.54), ("Pejabat & meja ofis", 7.54)]),
    dict(kind="icon", start=10.98, end=14.22, kicker="02 · KETAHANAN", title="Tahan *30 hari*", icon="star"),
    dict(kind="check", start=14.22, end=21.18, kicker="03 · PERISA", title="Pilihan *perisa*",
         items=[("Rose", 15.44), ("Jasmine floral delight", 17.82), ("Lemon", 20.54)]),
    dict(kind="check", start=21.18, end=30.90, kicker="04 · LAGI PERISA", title="Ada *6 semua*",
         items=[("Berry rush", 22.38), ("Sea breeze", 24.56), ("Lavender bloom", 27.10)]),
    dict(kind="icon", start=30.90, end=33.18, kicker="05 · MUDAH", title="Senang *dibawa*", icon="wind"),
]
RAIL = dict(start=2.60, end=33.18, side="right", hide=[(2.60, 4.40)],  # muka lalu di tepi kanan
            steps=[(2.60, "Letak"), (10.98, "30 hari"), (14.22, "Perisa"), (21.18, "Lagi"), (30.90, "Mudah")])
CTA = dict(start=33.18, button_at=34.70, button="Tekan *beg kuning*",
           items=["Ada 6 pilihan perisa", "Ketahanan 30 hari", "Senang dibawa"])
