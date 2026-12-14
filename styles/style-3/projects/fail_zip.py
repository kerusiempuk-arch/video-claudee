# Fail Zip A4 (Drive 1vFhHXdg3iMClVQ_3xOjWOLx5hPoklAP6) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1vF/raw.mp4 styles/style-3/projects/fail_zip.py work/v1vF/hf

REMOVE = [
    (2.82, 3.19),    # "aa"
    (6.60, 7.03),    # "aa"
    (8.50, 9.20),    # "barang," (gagap — kekal "letak barang penting")
    (12.50, 13.98),  # "apa-apa, atau apa," (ulangan — kekal "atau apa-apa kertas kerja")
    (15.05, 15.78),  # "okey, aa"
    (21.95, 26.30),  # senyap + "okey, nak tutup" (ulangan) + "eh"
]
SRC_END = 32.65
TAIL = 0.1

# Kepala di bahagian atas frame (y ~15–40 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 21.89
HEADS = [
    dict(start=0.0, end=2.2, kicker="Saiz A4", title="Fail Zip."),
    dict(start=2.2, end=7.25, kicker="Kalis air", title="Waterproof.",
         pills=[(3.6, "Plastik"), (4.79, "Hujan tak basah"), (5.81, "Susah nak koyak")]),
    dict(start=7.25, end=10.95, kicker="Simpan", title="Barang penting.",
         pills=[(8.11, "Nota"), (8.62, "Dokumen"), (9.6, "Kertas kerja")]),
    dict(start=10.95, end=15.95, kicker="Zip · bertali", title="Senang guna.",
         pills=[(11.94, "Siap ada tali"), (13.40, "Senang buka"), (14.69, "Senang tutup")]),
    dict(start=15.95, end=18.0, kicker="Harga", title="Sangat murah."),
]
IMAGES = [  # listing owner (crop-listing.py) — hanya yang sepadan dengan apa disebut
    dict(src="work/v1vF/img/waterproof.jpg", start=4.79, end=6.19),  # "hujan tak basah" — listing 4/9 titis air
    dict(src="work/v1vF/img/tali.jpg", start=11.94, end=13.34),      # "siap ada tali" — listing 9/9 zipper + tali
    dict(src="work/v1vF/img/hero.jpg", start=16.1, end=17.5),        # "harga sangat murah" — listing 2/9 pelbagai warna
]
# Dilangkau: 1/9 (20pcs + bendera + fast delivery — tak disebut), 3/9 translucent, 5/9 250 helai, 6/9 corner wear, 7/9 metal zipper, 8/9 anti-static — tak disebut
CTA = dict(start=18.0, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1vF/raw.mp4 31.8 work/v1vF/cover.png --style 3 --title "Fail Zip A4." \
#   --kicker "Waterproof · Susah koyak" --pills "Hujan tak basah,Siap ada tali,Senang buka · tutup" --pos bottom --y 760
