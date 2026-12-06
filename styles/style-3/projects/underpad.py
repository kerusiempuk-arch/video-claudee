# Underpad dewasa Company Love (Drive 1S7Pa9Y8kmc3kBHRuO3EJI38gG_6WiYUx) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/underpad.py work/v1/hf

REMOVE = [
    (2.05, 3.86),    # "okay, aa"
    (11.20, 11.59),  # "aa" (sebelum "ini sangat sesuai")
    (12.86, 14.87),  # "okay, haa, dia tak buat" (ayat tak habis) → terus "dia susah nak bocor"
    (16.45, 18.20),  # "okay, aa"
    (20.26, 21.50),  # "okay, haa"
]
SRC_END = 26.85
TAIL = 0.1

# Kepala di bahagian atas frame (y ~8–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 18.15
HEADS = [
    dict(start=0.0, end=1.95, kicker="Untuk dewasa", title="Underpad."),
    dict(start=1.95, end=5.5, kicker="Sesuai untuk", title="Warga emas.",
         pills=[(2.84, "Orang tua"), (4.66, "Yang uzur")]),
    dict(start=5.5, end=9.0, kicker="Susah nak", title="Ke tandas.", pills=[(7.87, "Susah bergerak")]),
    dict(start=9.0, end=12.0, kicker="Ini sangat", title="Sesuai.", pills=[(10.57, "Susah nak bocor")]),
    dict(start=12.0, end=15.13, kicker="Super", title="Leak proof.", pills=[(13.24, "Bahan berkualiti")]),
]
IMAGES = []
CTA = dict(start=15.13, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 0.5 work/v1/cover.png --style 3 --title "Underpad." \
#   --kicker "Dewasa · Super leak proof" --pills "Untuk warga emas,Susah nak bocor,Bahan berkualiti" --pos bottom --y 1270   # teks bawah tangan, produk nampak
