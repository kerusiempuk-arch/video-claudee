# Beg telefon waterproof (Drive 1zW1jx5a5UWZRdftvqHxASi9dla3h5oDG) — Style 3. Produk sama pernah: styles/style-4/projects/sarung_waterproof.py, sarung_telefon_hujan.py
# Bina: python3 -I styles/style-3/build.py work/beg_telefon/raw.mp4 styles/style-3/projects/beg_telefon.py work/beg_telefon/hf
REMOVE = [
    (0.00, 0.35),    # senyap di awal
    (6.33, 7.16),    # "okay" selepas "jalan-jalan"
    (8.63, 8.91),    # "aa" selepas "selamat"
    (14.50, 15.06),  # "okay" selepas "sahaja"
]
SRC_END = 22.00
TAIL = 0.1

# Kepala di atas frame → tajuk di bawah; dirapatkan ke bawah (1320) supaya beg telefon & lubang cas kekal nampak.
POSITION = "bottom"
HEAD_Y = 1320
BRIGHTEN = {"exposure": 0.28, "shadows": 0.3, "blacks": 0.05}   # muka gelap walau dinding kuning terang

END = 17.90
HEADS = [
    dict(start=0.0, end=1.86, kicker="Beg telefon", title="Waterproof."),
    dict(start=1.86, end=5.30, kicker="Letak dalam", title="Poket · beg.", pills=[(3.74, "Naik motor · Jalan-jalan")]),
    dict(start=5.30, end=6.80, kicker="Kalau hujan", title="Lebih selamat."),
    dict(start=6.80, end=9.24, kicker="Nak cas", title="Tak payah buka."),
    dict(start=9.24, end=11.94, kicker="Masukkan", title="Kabel pengecas.", pills=[(10.50, "Sebelah bawah sahaja")]),
    dict(start=11.94, end=14.42, kicker="Siap ada", title="Butang.", pills=[(13.0, "Sangat murah")]),
]
# Gambar listing owner: 9 asal (p1–p9) + potongan (_crop) dalam assets/products/beg_telefon_waterproof/ — disimpan untuk video akan datang (owner).
_A = "assets/products/beg_telefon_waterproof/crop/"
IMAGES = [
    dict(src=_A + "p4_hujan_motor_crop.jpg", start=3.80, end=5.20),   # "naik motor, jalan-jalan"; tajuk + jalur Face ID/Scan (tak disebut) dibuang
    dict(src=_A + "p8_cas_crop.jpg", start=7.70, end=9.10),           # "nak cas, tak payah buka"; tamat sebelum demo tunjuk lubang bawah
    dict(src=_A + "p8_butang_crop.jpg", start=12.45, end=13.85),      # "siap ada butang"
]
CTA = dict(start=14.42, y=1390, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/beg_telefon/raw.mp4 20.2 work/beg_telefon/cover.png --style 3 --title "Beg Telefon." \
#   --kicker "Waterproof · Boleh cas" --pills "Hujan lebih selamat,Siap butang,Sangat murah" --pos bottom --y 1330   # teks bawah tangan, muka + produk nampak
