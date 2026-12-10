# Stand / pelapik peti sejuk & mesin basuh boleh laras (Drive 11_8NjUu0FSOYlFNF3uRMuxq9Cxd8uJHm) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/stand_peti.py work/v1/hf

REMOVE = [
    (0.0, 0.72),     # bunyi sebelum "Pelapik"
    (10.05, 10.20),  # "aa" sebelum "kita nak gerakkan"
    (11.15, 14.50),  # "contoh, aa, kita letak…" (ulangan pertama + hum)
    (21.40, 37.95),  # cubaan pertama "dia boleh laras, panjang…" + kelam-kabut; ambil ulang dari 37.98
    (38.79, 38.98),  # "Ha" sebelum "nak panjang"
]
SRC_END = 49.0
TAIL = 0.1

# Kepala di bahagian atas frame (y ~10–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 25.76
HEADS = [
    dict(start=0.0, end=2.27, kicker="Pelapik", title="Mesin basuh."),
    dict(start=2.27, end=4.19, kicker="Bahagian bawah", title="Ada roda."),
    dict(start=4.19, end=8.28, kicker="Boleh juga", title="Peti sejuk.",
         pills=[(6.38, "Apa-apa barang")]),
    dict(start=8.28, end=12.32, kicker="Nak gerak", title="Senang.",
         pills=[(9.81, "Peti sejuk letak atas")]),
    dict(start=12.32, end=16.08, kicker="Senang", title="Nak cuci.",
         pills=[(13.08, "Bawah"), (14.01, "Belakang")]),
    dict(start=16.08, end=21.0, kicker="Boleh laras", title="Ikut barang.",
         pills=[(17.08, "Panjang"), (17.76, "Pendek")]),
]
IMAGES = []   # tiada gambar listing diberi
CTA = dict(start=21.0, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 6.4 work/v1/cover.png --style 3 --title "Stand Beroda." \
#   --kicker "Mesin basuh · Peti sejuk" --pills "Boleh laras,Senang gerak,Senang cuci" --pos bottom --y 760
