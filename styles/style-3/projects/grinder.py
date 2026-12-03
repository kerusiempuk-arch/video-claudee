# Grinder mini (Drive 1YWoOACqpe-yzkw8wcBH1rGaBGPD-aqz6) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/grinder.py work/v1/hf

REMOVE = [
    (0.0, 0.62),     # "haa"
    (10.58, 13.06),  # "aku belum buat habis lagi, okay, haa"
    (21.80, 22.50),  # "okay"
    (25.85, 28.10),  # "berminat dengan grinder" (cubaan pertama)
]
SRC_END = 31.30     # tamat terus selepas "…beg kuning ni"
TAIL = 0.1

# Rakaman POV tanpa muka; grinder di separuh atas frame (y ~15–60 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 24.09
HEADS = [
    dict(start=0.0, end=4.60, kicker="Cuba tengok", title="Senang."),
    dict(start=4.60, end=8.40, kicker="Ini dia", title="Grinder.",
         pills=[(6.95, "Potong bawang")]),
    dict(start=8.40, end=11.50, kicker="Potongan dia", title="Sangat halus.",
         pills=[(10.30, "Untuk menumis")]),
    dict(start=11.50, end=15.40, kicker="Dulu", title="Tumbuk · iris.",
         pills=[(12.50, "Tumbuk"), (13.70, "Iris dengan pisau")]),
    dict(start=15.40, end=21.00, kicker="Sekarang", title="Lebih mudah.",
         pills=[(18.40, "Harga sangat murah"), (20.20, "Sangat berbaloi")]),
]
IMAGES = []   # tiada gambar produk lagi (minta screenshot listing dari owner)
CTA = dict(start=21.00, text="Beli di beg kuning")   # "berminat dengan grinder mini ni, dapatkan di beg kuning"
