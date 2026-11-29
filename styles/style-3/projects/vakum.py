# Vakum kereta tanpa wayar (Drive 1H02ER7k4nQrfLoY5da_8eD8Ly45jK3GZ) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/vakum.py work/v1/hf

REMOVE = [
    (2.60, 3.45),    # "okay"
    (9.55, 10.27),   # "okay"
    (12.04, 12.50),  # "okay"
    (16.10, 16.58),  # "okey"
    (20.00, 21.90),  # demo vakum panjang tanpa suara (pendekkan)
    (30.30, 31.36),  # "okay, aa"
    (39.00, 39.75),  # "ia lebih," (ayat tak habis)
    (43.60, 44.45),  # "okay"
]
SRC_END = 50.6
TAIL = 2.4
# Kepala di atas frame & vakum di separuh atas masa demo → tajuk & CTA di BAWAH.
POSITION = "bottom"

END = 40.71
HEADS = [
    dict(start=0.0, end=7.3, kicker="Vakum kereta", title="Tanpa wayar.",
         pills=[(2.04, "Lantai kereta"), (2.9, "Tempat sempit"), (5.14, "Lagi mudah")]),
    dict(start=7.3, end=9.4, kicker="Muncung dia", title="Ada berus."),
    dict(start=9.4, end=15.3, kicker="Cuba tengok", title="Tempat sempit."),
    dict(start=15.3, end=23.4, kicker="Kotoran biasa", title="Pasir-pasir.",
         pills=[(16.92, "Budak-budak main")]),
    dict(start=23.4, end=28.9, kicker="Sedutan", title="Sangat kuat.",
         pills=[(26.2, "Sempit-sempit"), (27.38, "Celah-celah")]),
    dict(start=28.9, end=34.5, kicker="Berbanding", title="Lagi senang.",
         pills=[(29.6, "Cara biasa · susah"), (32.79, "Guna vakum ni")]),
    dict(start=34.5, end=38.0, kicker="Dalam dia", title="Ada filter.",
         pills=[(36.56, "Tempat angin keluar")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/p1.jpg", start=0.5, end=3.6),     # Cordless Mini Car Vacuum
    dict(src="work/v1/img/p3.jpg", start=7.5, end=9.4),     # muncung berus
    dict(src="work/v1/img/p7.jpg", start=12.3, end=15.3),   # tempat sempit (masa demo)
    dict(src="work/v1/img/p5.jpg", start=24.0, end=26.6),   # sedutan kuat
    dict(src="work/v1/img/p4.jpg", start=34.8, end=37.9),   # filter
]
CTA = dict(start=37.98, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 5.5 work/v1/cover.png --style 3 --title "Vakum Kereta." \
#   --kicker "Tanpa wayar · Sedutan kuat" --pills "Ada berus,Tempat sempit,Ada filter" --pos bottom --y 1100
#   (vakum dipegang paras dada; y 760 tutup produk → turunkan ke 1100 supaya produk jelas)
