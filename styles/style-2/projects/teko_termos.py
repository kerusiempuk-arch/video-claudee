# Teapot termos TYESO dengan filter teh/kopi (Drive 1uVUs16DxKADvPTMxjINm_xoRXNCaIkRC)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (9.27, 9.92),    # "okay"
    (15.96, 16.50),  # "okay" + "ah"
    (28.18, 28.91),  # "okay, aa"
    (29.70, 30.56),  # "aa"
    (31.74, 33.30),  # "okay" + jeda
    (35.47, 35.70),  # "a-" (gagap "air air keluar") – "picu ni" kekal penuh (owner: picu sebutan tak habis)
]
SRC_END = 44.93       # klip habis terus selepas "beg kuning"
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 37.43
CAPTION_Y = 655   # bawah dagu; teko di atas dulang (~1300–1560) / dipegang paras dada (~750–1250)

CAPTIONS = [
    (1.00, [("Pagi-pagi", 0.32, "box")]),
    (2.14, [("nak", 1.00, ""), ("buat", 1.38, ""), ("air,", 1.98, "")]),          # "buat IT" – SAHKAN "air"
    (2.90, [("petang", 2.14, ""), ("ke,", 2.65, "")]),
    (4.07, [("malam", 2.90, "box"), ("ke,", 3.53, "")]),
    (5.32, [("menggunakan", 4.07, "")]),
    (6.17, [("teapot", 5.32, "serif"), ("ni,", 5.78, "")]),                          # "tipuk" – teapot (owner)
    (7.16, [("lagi", 6.17, ""), ("senang,", 6.32, "box")]),
    (8.08, [("lagi", 7.16, ""), ("memudahkan.", 7.40, "serif")]),
    (10.16, [("Saiz", 8.08, ""), ("dia", 8.62, ""), ("1000 ML.", 9.29, "box")]),   # "sila cibu ML" – SAHKAN 1000 ML
    (12.15, [("Ada", 10.16, ""), ("lagi", 10.57, ""), ("saiz", 10.74, ""), ("lain-lain,", 11.18, "serif")]),  # SAHKAN
    (12.92, [("warna", 12.15, ""), ("pun", 12.32, ""), ("ada", 12.59, "")]),
    (14.25, [("pelbagai", 12.92, "box"), ("warna.", 13.64, "")]),
    (15.25, [("Belah", 14.25, ""), ("dalam", 14.57, ""), ("ni,", 14.94, "")]),
    (16.41, [("dia", 15.25, ""), ("ada", 15.31, ""), ("filter", 15.53, "box"), ("dia,", 15.97, "")]),
    (17.64, [("ini", 16.41, ""), ("special", 17.02, "serif"), ("dia.", 17.40, "")]),
    (18.36, [("Kita", 17.64, ""), ("taruh", 17.97, "")]),
    (19.24, [("serbuk", 18.36, ""), ("teh", 18.97, "box"), ("ke,", 19.08, "")]),
    (20.20, [("serbuk", 19.24, ""), ("kopi", 19.72, "box"), ("ke,", 20.13, "")]),
    (21.40, [("serbuk", 20.20, ""), ("Nescafe", 20.74, "box"), ("ke", 21.23, "")]),
    (22.37, [("dalam", 21.40, ""), ("ni,", 21.80, ""), ("dan", 22.04, "")]),
    (22.95, [("kita", 22.37, ""), ("rendam.", 22.53, "serif")]),
    (24.07, [("Dalam", 22.95, ""), ("ni", 23.37, ""), ("kita", 23.44, ""), ("taruh", 23.72, "")]),
    (25.14, [("air", 24.07, ""), ("panas", 24.49, "box"), ("dulu,", 24.63, "")]),
    (26.80, [("dia", 25.14, ""), ("akan", 25.30, ""), ("jadi", 25.52, ""), ("sendiri.", 26.10, "serif")]),
    (27.82, [("Nak", 26.80, ""), ("tuang", 27.13, ""), ("air,", 27.43, "")]),
    (29.00, [("kena", 27.82, ""), ("tekan", 28.13, ""), ("picu", 28.35, "box"), ("ni,", 28.72, "")]),
    (30.09, [("air", 29.00, ""), ("keluar.", 29.46, "serif")]),
    (30.79, [("Kalau", 30.09, ""), ("tak", 30.16, ""), ("tekan,", 30.40, "")]),
    (31.88, [("air", 30.79, ""), ("tak", 31.10, ""), ("keluar,", 31.27, "box")]),
    (33.21, [("jadinya", 31.88, ""), ("dia", 32.28, ""), ("lebih", 32.46, ""), ("selamat.", 32.87, "serif")]),
    (34.62, [("Terbalik", 33.21, "box"), ("dia", 33.66, ""), ("tak", 33.85, ""), ("tumpah.", 34.04, "serif")]),
    (35.91, [("Berminat,", 34.62, ""), ("dapatkan", 35.22, "")]),
    (37.43, [("di", 35.77, ""), ("beg kuning", 35.91, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **teapot**", x=350, y=1650)  # bawah dulang – tak tutup teko

CARDS = [
    dict(kind="check", start=3.00, end=8.08, kicker="BILA-BILA MASA", title="Lagi *senang*",
         items=[("Pagi-pagi", 3.05), ("Petang & malam", 3.53), ("Lagi memudahkan", 7.40)]),
    dict(kind="check", start=8.08, end=14.25, kicker="PILIHAN", title="Saiz & *warna*",
         items=[("1000 ML", 9.29), ("Saiz lain-lain", 11.18), ("Pelbagai warna", 13.64)]),   # SAHKAN saiz
    dict(kind="check", start=14.25, end=22.95, kicker="01 · FILTER", title="Ada *filter*",
         items=[("Serbuk teh", 18.97), ("Serbuk kopi", 19.72), ("Nescafe", 20.74), ("Rendam", 22.53)]),
    dict(kind="icon", start=22.95, end=26.80, kicker="02 · AIR PANAS", title="Jadi *sendiri*", icon="bolt"),
    dict(kind="check", start=26.80, end=33.21, kicker="03 · PICU", title="Lebih *selamat*",
         items=[("Tekan, air keluar", 29.46), ("Tak tekan, tak keluar", 31.27), ("Lebih selamat", 32.87)]),
]
RAIL = dict(start=14.25, end=33.21, steps=[(14.25, "Filter"), (22.95, "Air panas"), (26.80, "Picu")])
CTA = dict(start=33.21, button_at=35.22, button="Tekan *beg kuning*",
           items=["Ada filter teh & kopi", "Tekan picu, air keluar", "Lebih selamat", "Terbalik tak tumpah"])
# Cover: python3 -I tools/cover/make_cover.py <raw> 41.5 cover.png --style 2 --kicker "teh · kopi" --title "Teapot *ada filter*" --pills "Tekan picu,Lebih selamat,Tak tumpah" --y 1500
