# Storage bag / beg simpanan besar 3 pieces "Good Luck" (Drive 1Lb64U99SgnZARGmQhXlDCQyAZFUNJHhp) — Style 3
# Bina: python3 -I styles/style-3/build.py work/beg_simpan/raw.mp4 styles/style-3/projects/storage_bag.py work/beg_simpan/hf
# Produk sama, video lain: styles/style-2/projects/storage_bag.py

REMOVE = [
    (0.98, 1.24),    # "aa" sebelum "sekali"
    (3.10, 3.58),    # "aa/ia" sebelum "sangat besar"
    (4.36, 4.71),    # bunyi sebelum "nak susun"
    (7.68, 8.72),    # "aa" sebelum "toto"
    (14.15, 15.08),  # "aa ni" sebelum "zip dia"
    (16.55, 16.87),  # "aa" sebelum "keliling"
    (18.05, 18.70),  # "okay" sebelum "kita buka"
    (20.10, 21.39),  # "okey" + "ke" sebelum "kanan dan kiri"
    (22.43, 23.45),  # "okey" sebelum "buka dia"
    (25.05, 25.32),  # "aa" sebelum "kita boleh"
    (30.32, 30.70),  # "aa" sebelum "letak" ("le-" mula 30.71; 30.08–30.23 = "-pung", dikekalkan)
    (32.75, 33.40),  # "aa" sebelum "lebih senang"
]
SRC_END = 40.85
TAIL = 0.1

# Muka di y ~8–28 % sepanjang video → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 31.18
HEADS = [
    dict(start=0.0, end=1.95, kicker="Saiz besar", title="Storage bag."),
    dict(start=1.95, end=3.62, kicker="Sekali beli · dapat", big=[(2.10, "3")], sub="pieces · sangat besar."),
    dict(start=3.62, end=7.95, kicker="Nak susun", title="Boleh.",
         pills=[(4.95, "Selimut"), (6.0, "Bantal"), (6.55, "Toto")]),
    dict(start=7.95, end=11.66, kicker="Barang besar", title="Lagi kemas.",
         pills=[(9.98, "Letak dalam ni")]),
    dict(start=11.66, end=16.38, kicker="Zip dia", title="Ada dua.",
         pills=[(12.93, "Keliling"), (14.2, "Buka saja zip"), (15.0, "Kanan · kiri")]),
    dict(start=16.38, end=19.78, kicker="Senang simpan", title="Buka penuh.",
         pills=[(18.3, "Simpan barang kat dalam")]),
    dict(start=19.78, end=21.3, kicker="Bahan dia", title="Tebal."),
    dict(start=21.3, end=26.24, kicker="Balik kampung", title="Lebih senang.",
         pills=[(22.66, "Pakaian anak-anak"), (23.8, "Banyak-banyak")]),
    dict(start=26.24, end=28.54, kicker="Siap ada", title="Tangkai.",
         pills=[(27.1, "Kanan · kiri")]),
]
IMAGES = []  # tiada gambar listing dari owner
CTA = dict(start=28.54, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/beg_simpan/raw.mp4 8.4 work/beg_simpan/cover.png --style 3 --title "Storage Bag." \
#   --kicker "3 pieces · Sangat besar" --pills "Zip dua,Tebal,Ada tangkai" --pos top --y 95 --bright 0.12
#   (dinding kosong di atas kepala → teks di atas; --pos bottom menggelapkan beg)
