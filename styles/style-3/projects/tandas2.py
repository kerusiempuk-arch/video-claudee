# Portable toilet (Drive 17Qqy4UWQvilxINNkvnGst1xWic5T1V3o) — Style 3 (produk sama pernah: style-3 tandas.py & potty.py, style-1 toilet.py, style-4 portable_toilet.py)
# Bina: python3 -I styles/style-3/build.py work/tandas2/raw.mp4 styles/style-3/projects/tandas2.py work/tandas2/hf

REMOVE = [
    (0.0, 0.50),     # senyap sebelum "Portable toilet"
    (1.45, 2.17),    # "okay"
    (5.62, 5.83),    # "aa"
    (7.15, 8.77),    # "okay, aa" + "dia" (ulangan: "dia, dia ringan")
    (12.69, 13.32),  # "okay, aa" (blob 12.58 = hujung "mana-mana", simpan)
    (17.66, 18.36),  # "aa"
    (19.55, 20.24),  # "okay"
    (33.27, 33.73),  # "okay"
]
SRC_END = 37.00      # tamat terus selepas "…beg kuning"
TAIL = 0.1

POSITION = "bottom"  # muka di y ~5–25 % frame → tajuk, CTA & gradien di BAWAH

END = 28.53
HEADS = [
    dict(start=0.0, end=4.35, kicker="Portable toilet", title="Sakit lutut?",
         pills=[(2.45, "Nak duduk · susah"), (2.95, "Nak bangun · susah")]),
    dict(start=4.35, end=6.42, kicker="Jangan risau", title="Penyelesaian.", pills=[(4.95, "Ringan sahaja")]),
    dict(start=6.42, end=8.93, kicker="Senang dibawa", title="Ke mana-mana."),
    dict(start=8.93, end=12.60, kicker="Dia ada", title="Lengkap.",
         pills=[(9.35, "Tempat tangan"), (10.25, "Tempat sandar"), (11.15, "Tempat tisu")]),
    dict(start=12.60, end=15.17, kicker="Dalam ni", title="Ada baldi.", pills=[(13.75, "Boleh buka")]),
    dict(start=15.17, end=19.71, kicker="Baldi", title="Ikut suka.",
         pills=[(15.35, "Nak guna · boleh"), (16.20, "Tak guna · boleh"), (18.25, "Sarung plastik dulu")]),
    dict(start=19.71, end=25.85, kicker="Tak guna baldi", title="Terus guna.",
         pills=[(21.30, "Letak betul-betul"), (22.45, "Atas lubang jamban")]),
]
IMAGES = []          # tiada gambar listing dihantar; footage sendiri tunjuk semua ciri
# CTA mula pada "harga… berbaloi" (footage tamat terus selepas "beg kuning") → butang ~2.7 s
CTA = dict(start=25.85, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/tandas2/raw.mp4 35.2 work/tandas2/cover.png --style 3 --title "Portable Toilet." \
#   --kicker "Senang dibawa · Ada baldi" --pills "Tempat tangan,Tempat sandar,Tempat tisu" --pos bottom --y 1450   # teks bawah produk
