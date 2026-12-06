# Botol air Tyeso (Drive 1cAhWeOP--GklalR_7CFjli54Kiub06RD) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v3/raw.mp4 styles/style-3/projects/botol.py work/v3/hf

REMOVE = [
    (6.38, 6.86),    # "okay" (selepas "sangat sesuai")
    (12.47, 12.89),  # "okay" (selepas "terus boleh minum")
    (15.89, 16.64),  # "okay" (selepas "Taiso")
]
SRC_END = 25.55
TAIL = 0.1

# Kepala di bahagian atas frame (y ~0–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 21.64
HEADS = [
    dict(start=0.0, end=5.76, kicker="Setiap hari", title="Bawa bekal.",
         pills=[(0.45, "Pergi beriadah"), (1.8, "Pergi kerja"), (4.82, "Sangat sesuai")]),
    dict(start=5.76, end=11.24, kicker="Nak buka", title="Sangat senang.",
         pills=[(7.4, "Tekan · terus terbuka"), (9.61, "Terus boleh minum")]),
    dict(start=11.24, end=14.8, kicker="Botol air", title="Tyeso.", pills=[(13.59, "Design terbaru")]),
    dict(start=14.8, end=18.0, kicker="Harga", title="Berbaloi.", pills=[(16.51, "Barang berkualiti")]),
]
IMAGES = []   # tiada gambar produk diberi
CTA = dict(start=18.0, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v3/raw.mp4 1.6 work/v3/cover.png --style 3 --title "Botol Tyeso." \
#   --kicker "Senang buka · Berkualiti" --pills "Tekan terus terbuka,Design terbaru,Harga berbaloi" --pos bottom --y 560   # teks di dada, atas botol
