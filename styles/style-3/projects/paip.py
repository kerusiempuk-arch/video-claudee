# Paip / saluran buangan sinki (Drive 1fsdcEq_SlWBwGKbrYuFSUI8ZO2ID8G_P) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/paip.py work/v1/hf

REMOVE = [
    (8.40, 8.74),    # "aa ia" (sebelum "lebih baik")
    (13.82, 14.28),  # "okey"
    (21.00, 21.50),  # "okey"
    (24.20, 24.46),  # "aa"
    (33.00, 35.60),  # "okey, aa ini takde semua dah" (penutup)
]
SRC_END = 38.3       # dia mula berdiri ~37.5 tapi masih dalam frame; CTA perlu >= 2 s
TAIL = 1.9

# Kepala di y ~20–35 % (zon tajuk atas) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 32.58
HEADS = [
    dict(start=0.0, end=3.84, kicker="Paip sinki", title="Dah bocor.", pills=[(2.3, "Bocor kat bawah")]),
    dict(start=3.84, end=5.92, kicker="Paip lama", title="Custom sendiri."),
    dict(start=5.92, end=10.64, kicker="Tukar kepada", title="Yang ni.",
         pills=[(8.38, "Lebih baik"), (9.44, "Lebih berkualiti")]),
    dict(start=10.64, end=12.76, kicker="Kelebihan", title="Anti bau.", pills=[(11.71, "Anti serangga")]),
    dict(start=12.76, end=19.12, kicker="Jarak lubang", title="Boleh laras.",
         pills=[(16.66, "Panjang"), (17.42, "Pendek"), (18.13, "Ikut kesesuaian")]),
    dict(start=19.12, end=21.0, kicker="Ini", title="Saluran buang."),
    dict(start=21.0, end=23.04, kicker="Design", title="Lut sinar."),
    dict(start=23.04, end=30.04, kicker="Kalau tersumbat", title="Nampak terus.",
         pills=[(23.84, "Mendapan · tersumbat"), (27.76, "Buka terus"), (28.8, "Senang cuci")]),
]
IMAGES = []   # tiada gambar produk diberi
CTA = dict(start=30.04, text="Beli di beg kuning")
