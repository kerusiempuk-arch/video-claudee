# Pewangi poket aer (Drive 1x-9Kd_OswYgaBOT0o-cufHkzeqTNGxZe). Bina: python3 -I styles/style-3/build.py <raw.mp4> <fail ini> <work_dir>. Video lain, produk sama: pewangi_poket.py

# --- potongan, masa ikut video ASAL. Senyap > 0.3 s dipotong automatik.
REMOVE = [
    (0.00, 0.44),    # jeda sebelum perkataan pertama
    (4.20, 5.42),    # "aa, letak…" (tak habis; diulang "kalau pergi camping, letak dalam kemah")
    (10.04, 11.02),  # "aa"
    (16.56, 19.46),  # "aa" + "haa, orange" (diulang penuh: "… perisa orange ada")
    (29.36, 30.63),  # "okay, haa"
    (32.63, 33.43),  # "haa"
    (37.08, 38.45),  # "okay, haa"
]
SRC_END = 44.10      # selepas "beg kuning ni", sebelum dia berpaling (44.2)
TAIL = 0.1
POSITION = "bottom"  # kepala di atas frame
HEAD_Y = 1340        # rendah sikit daripada biasa (1240): paket di pinggang (y ~1130–1500) lebih nampak, pil masih atas kapsyen TikTok

# --- overlay, masa ikut video SELEPAS dipotong
END = 31.24
HEADS = [
    dict(start=0.0, end=4.30, kicker="Nak wangi", title="Pewangi poket.", pills=[(1.47, "Dalam kereta"), (2.75, "Bilik tidur")]),
    dict(start=4.30, end=7.87, kicker="Di mana saja", title="Sangat sesuai.",
         pills=[(4.50, "Camping"), (5.15, "Dalam kemah"), (5.97, "Ruang tamu")]),
    dict(start=7.87, end=11.00, kicker="Ada pelbagai", title="Perisa."),
    dict(start=11.00, end=13.20, kicker="Ketahanan dia", big=[(11.30, "30 hari")], sub="sangat lama."),
    dict(start=13.20, end=20.28, kicker="Perisa dia", title="Semua ada.",   # dia sebut "orange", paket tulis "lemon tangy delight" → owner pilih "Lemon"
         pills=[(14.10, "Lemon"), (14.70, "Rose"), (15.55, "Sea Breeze"), (16.72, "Berry Rush"), (18.30, "Jasmine Floral Delight")]),
    dict(start=20.28, end=22.65, kicker="Boleh pilih", title="Ikut selera.", pills=[(21.20, "Masing-masing")]),
    dict(start=22.65, end=25.95, kicker="Benda simple", title="Masuk poket.", pills=[(24.45, "Sambil jalan")]),
    dict(start=25.95, end=28.44, kicker="Hirup bau", title="Nyaman.", pills=[(27.00, "Menyegarkan")]),
]
IMAGES = [  # gambar listing owner (guna semula dari Style 1)
    dict(src="styles/style-1/projects/pewangi_poket_assets/6_perisa.jpg", start=8.30, end=9.70),
    dict(src="styles/style-1/projects/pewangi_poket_assets/rose_blossom.jpg", start=11.60, end=13.00),  # lencana "30 days"
]
CTA = dict(start=28.44, text="Beli di beg kuning", y=1400)
# Cover: make_cover.py <raw> 40.8 cover.png --style 3 --title "Pewangi Poket." --kicker "Pelbagai perisa · Tahan 30 hari" --pills "Dalam kereta,Bilik tidur,Menyegarkan" --pos bottom --y 1500
