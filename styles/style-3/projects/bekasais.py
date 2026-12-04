# Bekas ais batu silikon + penutup (Drive 1pqsYD4ei3GHJRAwgCaZYIOHjKNG_KERP) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/bekasais.py work/v1/hf

REMOVE = [
    (6.95, 7.40),    # "Aa,"
    (8.12, 8.66),    # "aa"
    (11.81, 12.44),  # "okay. Aa,"
    (16.90, 21.24),  # ulangan "Dekat lah, kita tuangkan air sahaja kat dalam ni, okay. Aa,"
    (28.00, 28.65),  # "okay. Aa"
    (31.20, 37.40),  # ulangan "ni simpan buat benda… nak minum air sejuk apa semua"
    (40.29, 41.38),  # "okay. Aa"
    (46.12, 46.56),  # "okay." (mula selepas hujung "cantik" — owner: jangan potong)
]
SRC_END = 50.4
TAIL = 0.1

# Kepala di bahagian atas frame → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 32.00
HEADS = [
    dict(start=0.0, end=5.32, kicker="Pilihan warna", title="4 warna.",
         pills=[(0.48, "Kuning"), (2.2, "Pink"), (3.6, "Ungu"), (4.62, "Biru")]),
    dict(start=5.32, end=8.84, kicker="Ini adalah", title="Bekas ais.", pills=[(6.14, "9 petak"), (7.32, "Buat air batu")]),
    dict(start=8.84, end=13.12, kicker="Cara guna", title="Tuang air.",
         pills=[(9.16, "Buka penutup"), (11.23, "Isi air sahaja")]),
    dict(start=13.12, end=19.12, kicker="Lepas penuh", title="Tutup.",
         pills=[(14.38, "Guna penutup dia"), (17.38, "Simpan dalam peti sejuk")]),
    dict(start=19.12, end=24.0, kicker="Nak minum", title="Air sejuk.", pills=[(22.74, "Buat sendiri")]),
    dict(start=24.0, end=27.4, kicker="Bekas pun", title="Cantik.", pills=[(25.93, "Ketulan ais lebih cantik")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py)
    dict(src="work/v1/img/p1.jpg", start=5.6, end=8.84),    # 1/9 Acuan ais warna-warni — "Bekas ais."
    dict(src="work/v1/img/p7.jpg", start=17.0, end=19.12),  # 7/9 Boleh disusun kemas — "letak dalam peti sejuk"
    dict(src="work/v1/img/p3.jpg", start=24.4, end=27.4),   # 3/9 Cantik dari setiap sudut — "bekas pun sangat cantik"
]
CTA = dict(start=27.4, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 39.5 work/v1/cover.png --style 3 --title "Acuan Ais Biskut." \
#   --kicker "4 warna · 9 petak" --pills "Ada penutup,Buat air batu sendiri,Bekas cantik" --pos bottom --y 600
