# Laundry Detergent DIY Kit Cozy (Drive 1l4I6slVE3LAxeLgq312eKHdS1rwDfARO)
# RAW = raw_blur.mp4: plate kereta kecil di kiri latar (26.85 s–habis) dikaburkan ikut gerakan kamera
# (phaseCorrelate latar kiri, ref 28.0 s, plate 69,961,27,11) – blur_plate.py (templat) tersilap kesan sebab plate terlalu kecil.
# Cover: make_cover.py raw_blur.mp4 28.0 --style 2 --kicker "DIY KIT · SABUN BASUH" --title "Laundry Detergent *DIY*" --pills "Bahan lengkap,Jimat kos" --y 460
REMOVE = [
    (2.68, 4.12),   # bunyi/"haa" selepas "kit"
    (7.98, 8.60),   # "aa"
    (9.15, 10.25),  # "aa"
    (10.90, 11.95), # "untuk..." tak habis (ambil yang kedua)
    (13.75, 14.12), # "haa" sebelum "daripada"
    (15.32, 16.53), # "haa, okay, haa" selepas "Cozy"
    (21.56, 22.07), # "haa" sebelum "semua"
    (24.28, 25.06), # "okay"
]
SRC_END = 29.88       # hujung klip (~0.5 s selepas "kuning")
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 21.96
CAPTION_Y = 655

CAPTIONS = [
    (1.26, [("Laundry", 0.00, ""), ("detergent", 0.68, "box")]),
    (2.60, [("DIY", 1.26, ""), ("kit.", 1.94, "serif")]),
    (3.48, [("Belah", 2.70, ""), ("belakang", 2.88, ""), ("ni", 3.20, "")]),
    (4.88, [("siap", 3.48, ""), ("bagi", 3.78, ""), ("panduan", 4.30, "box")]),
    (6.06, [("cara", 4.88, ""), ("kita", 5.28, ""), ("nak", 5.58, ""), ("buat.", 5.82, "serif")]),
    (7.34, [("Ini", 6.08, ""), ("adalah", 6.36, ""), ("sabun", 6.78, "box")]),
    (8.74, [("untuk", 7.34, ""), ("basuh", 7.70, ""), ("pakaian", 8.14, "serif")]),
    (10.36, [("daripada", 8.74, ""), ("Cozy.", 9.52, "box")]),
    (11.64, [("Nak", 10.40, ""), ("buat", 10.56, ""), ("sangat", 10.82, ""), ("senang.", 11.16, "serif")]),
    (13.48, [("Kita", 12.16, ""), ("ikut", 12.48, ""), ("panduan", 12.88, "box")]),
    (14.24, [("yang", 13.48, ""), ("diberi", 13.74, ""), ("kat", 14.08, "")]),
    (15.30, [("belakang", 14.24, "box"), ("ni", 14.66, ""), ("saja.", 14.80, "")]),
    (16.54, [("Semua", 15.42, ""), ("segala", 15.56, ""), ("bahan-bahan", 15.98, "box")]),
    (17.50, [("sudah", 16.54, ""), ("diberi.", 16.92, "serif")]),
    (18.54, [("Dengan", 17.54, ""), ("adanya", 17.82, ""), ("ni,", 18.14, "")]),
    (19.88, [("dapat", 18.54, ""), ("menjimatkan", 18.82, ""), ("kos.", 19.62, "serif")]),
    (20.62, [("Berminat,", 19.88, "")]),
    (21.00, [("dapatkan", 20.62, ""), ("di", 20.92, "")]),
    (21.96, [("beg kuning", 21.00, "serif")]),
]

HOOK = dict(start=0.15, end=2.6, text="review **detergent DIY**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.70, end=10.36, kicker="01 · PANDUAN", title="Siap *panduan*",
         items=[("Cara buat di belakang", 4.30), ("Sabun basuh pakaian", 8.14)]),
    dict(kind="icon", start=10.40, end=12.10, kicker="02 · SENANG", title="Sangat *senang*", icon="bolt"),
    dict(kind="check", start=12.16, end=17.50, kicker="03 · LENGKAP", title="Bahan *lengkap*",
         items=[("Ikut panduan belakang", 14.24), ("Semua bahan diberi", 16.92)]),
    dict(kind="icon", start=17.54, end=18.54, kicker="04 · JIMAT", title="Jimat *kos*", icon="tag"),
]
RAIL = dict(start=2.70, end=18.54, steps=[(2.70, "Panduan"), (10.40, "Senang"), (12.16, "Bahan"), (17.54, "Jimat")])
CTA = dict(start=18.54, button_at=19.76,  # mula awal: video asal habis 29.88, senarai CTA perlu >= 2 s
           button="Tekan *beg kuning*",
           items=["Siap panduan cara buat", "Sangat senang buat", "Semua bahan diberi", "Jimat kos"])
