# Beg Aluminium Foil (Drive 14sheOBU5ADzpX_LhUh5Nl1WFzydgQ7Ju) — Style 3
# Bina: python3 -I styles/style-3/build.py work/vid/raw.mp4 styles/style-3/projects/beg_foil2.py work/vid/hf
# (produk sama, video lain: styles/style-3/projects/beg_foil.py, styles/style-1/projects/beg_foil*.py)

REMOVE = [
    (0.00, 0.82),    # bunyi latar sebelum "aluminium"
    (2.42, 3.04),    # "okay"
    (4.02, 4.99),    # jeda + "aa" sebelum "contoh"
    (10.46, 10.98),  # "okay"
    (14.55, 15.76),  # "okay" + jeda
    (19.17, 20.06),  # "okay"
    (21.10, 23.79),  # "dia sangat… susah" ayat tak habis, disebut semula
    (25.47, 25.90),  # "okay"
    (26.76, 27.84),  # jeda "dengan … aluminium"
]
SRC_END = 30.50      # tamat terus selepas "beg kuning ni"
TAIL = 0.1

# Kepala di atas frame → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 20.99
HEADS = [
    dict(start=0.0, end=2.62, kicker="Nak simpan lauk", title="Foil bag.", pills=[(0.9, "Aluminium foil")]),
    dict(start=2.62, end=7.84, kicker="Contoh", title="Satu bag.",
         pills=[(3.39, "Ikan"), (4.62, "Ayam"), (5.55, "Daging"), (6.80, "Sotong")]),
    dict(start=7.84, end=12.0, kicker="Makanan", title="Lebih bersih.",
         pills=[(8.22, "Bag berlainan"), (10.55, "Lebih selamat")]),
    dict(start=12.0, end=14.74, kicker="Bukaan dia", title="Ada zip."),
    dict(start=14.74, end=17.50, kicker="Nak buka", title="Senang.",
         pills=[(15.95, "Susah nak bocor")]),   # "bocor" disahkan owner
]
IMAGES = []          # owner: tanpa gambar
CTA = dict(start=17.50, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/vid/raw.mp4 29.1 work/vid/cover.png --style 3 --title "Foil Bag." \
#   --kicker "Simpan lauk · Ada zip" --pills "Lebih bersih,Senang buka,Susah nak bocor" --pos bottom --y 1400
#   (beg dipegang di pinggang → teks di BAWAH beg supaya kedua-dua beg nampak penuh)
