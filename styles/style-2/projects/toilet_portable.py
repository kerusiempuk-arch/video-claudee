# Toilet portable (Drive 1noZq3jfPwBwi6BnypwPS56XKUmuTbcB9)
# Produk sama pernah: style-1 toilet.py / toilet_v2.py, style-3 potty.py / tandas.py, style-4 portable_toilet.py / portable_toilet_baldi.py
# Cover: make_cover.py raw_blur.mp4 20.6 cover.png --style 2 --kicker "ada baldi · tempat tisu" --title "Portable *toilet*" --pills "Orang tua,Sakit lutut,Sangat kuat" --y 1450
# RAW = raw_blur.mp4: plat kereta hitam & putih di latar dikaburkan (jejak ikut bingkai, masa ASAL 7.0-8.6, 10.05-11.7, 28.6-30.2; plat putih tepi kiri 11.1-11.65)
# Plat (skrip umum): track-plate.py raw.mp4 raw_blur.mp4 --ref 8.2 --at 352,637 --auto 7.1,8.6 --auto 28.75,30.2,361,737 --keys "7.02,393,725;7.1,393,736"
#   --keys "28.63,372,730;28.75,361,737" --keys "10.05,519,548;10.2,534,573;10.3,544,588;10.5,556,620;10.7,565,655;10.9,579,680;11.1,597,705;11.2,612,715;11.4,624,733;11.7,622,745" --fixed 11.1,11.65,8,779,60,46
REMOVE = [
    (0.0, 4.20),     # "ya, tu, haa" sebelum "Portable toilet"
    (5.36, 5.97),    # "aa"
    (8.55, 9.38),    # "okay, haa"
    (15.70, 16.02),  # "aa" sebelum "ini dalam ni"
    (28.68, 29.14),  # "okay"
    (30.50, 38.38),  # "ada tempat letak tangan, ada tempat sandar" (ambilan pertama, diulang) + ayat tak jelas
    (42.08, 42.74),  # "okay"
]
SRC_END = 44.69
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 28.39
CAPTION_Y = 655
CAPTION_YS = [(0, 1040), (1.24, 760), (1.98, 600), (2.96, 900), (3.70, 655), (4.60, 710), (5.58, 575), (8.52, 690), (10.06, 575),
              (19.80, 830), (20.60, 940), (21.50, 1000), (22.80, 650)]   # kepala naik turun (berdiri / bongkok / duduk)
CAPTION_Y_CTA = 655

CAPTIONS = [
    (1.24, [("Portable", 0.08, ""), ("toilet", 0.74, "serif")]),
    (1.98, [("nak", 1.24, ""), ("guna,", 1.49, "")]),
    (2.96, [("duduk", 1.98, "box"), ("macam", 2.39, ""), ("ni", 2.80, "")]),
    (3.70, [("sahaja,", 2.96, "")]),
    (4.60, [("sangat", 3.76, ""), ("senang.", 4.13, "serif")]),
    (5.58, [("Sesuai", 4.60, "box"), ("untuk", 4.96, ""), ("orang", 5.26, "")]),
    (6.92, [("yang", 5.58, ""), ("susah", 5.84, ""), ("nak", 6.10, ""), ("bergerak,", 6.28, "serif")]),
    (7.85, [("orang", 6.92, ""), ("sakit", 7.23, ""), ("lutut", 7.54, "box")]),
    (8.52, [("ke", 7.85, ""), ("apa", 8.03, ""), ("semua,", 8.30, "")]),
    (9.20, [("orang", 8.52, ""), ("tua", 8.87, "box"), ("ke,", 9.08, "")]),
    (10.06, [("ini", 9.22, ""), ("dalam", 9.50, ""), ("ni,", 9.78, "")]),
    (11.10, [("dia", 10.06, ""), ("ada", 10.27, ""), ("baldi", 10.47, "box"), ("dia.", 10.83, "")]),
    (11.92, [("Kita", 11.10, ""), ("nak", 11.31, ""), ("guna", 11.47, ""), ("boleh,", 11.68, "serif")]),
    (13.40, [("tak", 11.92, ""), ("nak", 12.16, ""), ("guna", 12.32, ""), ("boleh.", 12.52, "serif")]),
    (13.99, [("Kalau", 13.40, ""), ("nak", 13.60, ""), ("guna,", 13.74, "")]),
    (15.45, [("sarung", 13.99, "box"), ("plastik", 14.43, "box"), ("dulu.", 14.95, "")]),
    (16.80, [("Kalau", 15.45, ""), ("tak", 15.89, ""), ("nak", 16.11, ""), ("guna,", 16.33, "")]),
    (18.28, [("ini", 16.80, ""), ("kita letak", 17.02, ""), ("ke", 17.70, ""), ("atas", 17.84, "")]),
    (19.10, [("lubang", 18.28, "box"), ("jamban", 18.70, "box")]),
    (19.80, [("rumah", 19.10, ""), ("kita,", 19.46, "")]),
    (20.60, [("dan", 19.84, ""), ("terus", 20.00, "")]),
    (21.50, [("boleh", 20.60, ""), ("guna.", 20.99, "serif")]),
    (22.80, [("Dia", 21.53, ""), ("sangat", 21.80, ""), ("kuat.", 22.33, "serif")]),
    (24.16, [("Ada", 22.80, ""), ("tempat", 22.98, ""), ("letak", 23.34, ""), ("tangan,", 23.64, "box")]),
    (25.40, [("ada", 24.16, ""), ("tempat", 24.38, ""), ("sandar,", 24.90, "box")]),
    (26.50, [("ada", 25.40, ""), ("tempat", 25.59, ""), ("tisu.", 25.97, "box")]),
    (27.48, [("Berminat,", 26.50, ""), ("dapatkan", 27.08, "")]),
    (28.39, [("di", 27.48, ""), ("beg kuning.", 27.56, "serif")]),
]

HOOK = dict(start=0.15, end=2.40, text="review **portable toilet**", x=350, y=1360)

CARDS = [
    dict(kind="check", start=1.24, end=4.60, kicker="01 · CARA GUNA", title="Sangat *senang*",
         items=[("Nak guna", 1.49), ("Duduk macam ni sahaja", 2.39)]),
    dict(kind="check", start=4.60, end=9.22, kicker="02 · SESUAI", title="Untuk *siapa*",
         items=[("Susah nak bergerak", 6.28), ("Sakit lutut", 7.54), ("Orang tua", 8.87)]),
    dict(kind="check", start=9.22, end=15.45, kicker="03 · BALDI", title="Ada *baldi*",
         items=[("Nak guna, boleh", 11.68), ("Tak nak guna, boleh", 12.52), ("Sarung plastik dulu", 14.43)]),
    dict(kind="check", start=15.45, end=21.50, kicker="04 · TANPA BALDI", title="Terus *boleh guna*",
         items=[("Letak atas lubang jamban", 18.28), ("Terus boleh guna", 20.99)]),
    dict(kind="check", start=21.50, end=25.40, kicker="05 · KUAT", title="Sangat *kuat*",
         items=[("Tempat letak tangan", 23.64), ("Tempat sandar", 24.90)]),
]
RAIL = dict(side="right", start=1.24, end=25.40, steps=[(1.24, "Cara guna"), (4.60, "Sesuai"), (9.22, "Ada baldi"),
                                         (15.45, "Tanpa baldi"), (21.50, "Kuat")],
            hide=[(1.24, 2.05), (3.60, 4.60), (20.55, 21.50), (22.70, 23.45)])   # muka lalu di kanan
# mula CTA pada "ada tempat tisu" (video habis terus selepas "beg kuning") supaya tiap baris >= 2 s
CTA = dict(start=25.40, button_at=26.19, button="Tekan *beg kuning*",
           items=["Dengan baldi atau tanpa baldi", "Tempat letak tangan & sandar", "Ada tempat tisu"])
