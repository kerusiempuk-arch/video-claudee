# Pewangi poket aer 5 bau (Drive 1DrVKuf2jvMNpLlqyl77k230b5g0BrXM6) — Style 3 (produk sama: style-1/pewangi_poket, _v2, style-2/perfume_poket, style-4/pewangi_poket, _perisa; video lain)
# Bina: python3 -I styles/style-3/build.py work/new/raw.mp4 styles/style-3/projects/pewangi_poket.py work/new/hf

REMOVE = [
    (2.00, 2.69),    # "aa ni"
    (4.98, 5.26),    # "haa" sebelum "lemon"
    (12.55, 13.22),  # "okay"
    (15.66, 16.57),  # "okay" + "haa"
    (20.05, 20.39),  # "haa" sebelum "letak dalam poket"
    (23.40, 27.56),  # "okay" + "berminat … dapatkan" pertama (diulang penuh selepas ni)
]
SRC_END = 30.45      # selepas "beg kuning"; 30.6 dia mula jalan keluar
TAIL = 0.1
BRIGHTEN = {"exposure": 0.25, "shadows": 0.35, "blacks": 0.05}  # dinding kuning terang, orang gelap (sama macam style-1/pewangi_poket_v2)

# Kepala di atas frame → tajuk, CTA & gradien di BAWAH
POSITION = "bottom"

END = 19.98
HEADS = [
    dict(start=0.0, end=1.98, kicker="Nak rumah", title="Sentiasa wangi."),
    dict(start=1.98, end=4.24, kicker="Penyelesaian", title="Pewangi poket.", pills=[(2.80, "Pelbagai perisa")]),
    dict(start=4.24, end=10.04, kicker="Perisa", title="Semua ada.",
         pills=[(4.30, "Lemon"), (5.29, "Rose"), (6.27, "Sea breeze"), (7.24, "Berry"), (8.60, "Jasmine")]),
    dict(start=10.04, end=11.56, kicker="Pelbagai", title="Pilihan bau."),
    dict(start=11.56, end=13.10, kicker="Senang dibawa", title="Ke mana-mana."),
    dict(start=13.10, end=17.26, kicker="Letak mana", title="Semua boleh.",
         pills=[(13.30, "Dalam kereta"), (14.36, "Dalam poket"), (15.26, "Bawa motor")]),
]
IMAGES = [  # gambar listing owner (guna semula dari style-1/pewangi_poket)
    dict(src="styles/style-1/projects/pewangi_poket_assets/6_perisa.jpg", start=10.04, end=11.44),  # "pelbagai pilihan bau"
]
CTA = dict(start=17.26, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/new/raw.mp4 20.6 work/new/cover.png --style 3 --title "Pewangi Poket." \
#   --kicker "5 bau · Senang dibawa" --pills "Dalam kereta,Dalam poket,Bawa motor" --pos bottom --y 1180   # bawah tangan, 5 paket jelas
