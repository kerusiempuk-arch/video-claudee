# Kain lap microfiber hijau (Drive 1I1Oc0X4gM6XlCnPx3PrwewBh7PPfQp0v) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/kainlap.py work/v1/hf

REMOVE = [
    (2.90, 3.30),    # bunyi klik pendek (bukan suara)
    (6.90, 7.88),    # "okay"
    (15.00, 15.74),  # "okay"
    (18.10, 19.80),  # "okay, tengok"
    (23.80, 41.50),  # demo bilas air dipendekkan (tiada suara)
    (45.60, 46.12),  # "okay"
    (48.90, 50.45),  # "okay"
    (53.60, 55.60),  # "haa"
    (59.00, 60.20),  # "ini kain lah" (ulang)
    (65.70, 66.25),  # "okay"
    (72.10, 73.15),  # "berminat" pertama (ulang)
]
SRC_END = 75.2
TAIL = 1.9

# Kepala di bahagian atas frame (hujung video) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 32.05
HEADS = [
    dict(start=0.0, end=3.54, kicker="Ujian kotor", title="Kicap & sos.", pills=[(0.68, "Kicap"), (1.20, "Sos")]),
    dict(start=3.54, end=7.78, kicker="Cuci", title="Senang.", pills=[(4.32, "Senang dicuci"), (6.20, "Tanpa sabun")]),
    dict(start=7.78, end=14.92, kicker="Tengok", title="Bilas je.", pills=[(9.0, "Tanpa sabun")]),
    dict(start=14.92, end=17.94, kicker="Kain lap dapur", title="Hasilnya."),
    dict(start=17.94, end=20.64, kicker="Hasil dia", title="Macam baru.", pills=[(19.2, "Senang dicuci")]),
    dict(start=20.64, end=25.90, kicker="Guna untuk", title="Semua boleh.",
         pills=[(22.32, "Pinggan"), (23.26, "Mangkuk"), (24.79, "Dapur")]),
    dict(start=25.90, end=29.80, kicker="Kain dia", title="Lasak.",
         pills=[(27.18, "Sangat lasak"), (28.40, "Susah koyak")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/p5.jpg", start=11.80, end=14.80),   # bilas air terus bersih (hujung demo bilas)
    dict(src="work/v1/img/p1.jpg", start=15.00, end=17.80),   # nama produk: Kain Pembersih Dapur
    dict(src="work/v1/img/p4.jpg", start=21.00, end=25.60),   # satu kain banyak guna (pinggan, mangkuk, dapur)
]
CTA = dict(start=29.80, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 69.8 work/v1/cover.png --style 3 --title "Kain Lap Dapur." \
#   --kicker "Tanpa sabun · Senang dicuci" --pills "Susah koyak,Pinggan · Mangkuk · Dapur,Macam baru" --pos bottom --y 760
