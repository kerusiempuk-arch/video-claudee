# Kuali + penutup kaca, versi 2 (Drive 1epEBnAIpbNIw9o-_ZpYWdLdyCd4G-whK) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/kuali2.py work/v1/hf

REMOVE = [
    (10.90, 11.23),  # "k(ay)" sebelum "nak masak megi"
    (14.64, 15.40),  # "okay" (selepas "sangat sesuai")
    (15.40, 15.59),  # "haa" sebelum "pemegang"
    (21.24, 21.62),  # "ah" sebelum "penutup dia cerah"
    (26.48, 28.69),  # "aa tak payah" (ulangan pertama) → simpan "Tak payah nak balik-balik…"
]
SRC_END = 35.75
TAIL = 0.1

# Kepala di bahagian atas frame (y ~10–25 %), kuali di bawah → tajuk, CTA & gradien di BAWAH (macam kuali.py).
POSITION = "bottom"

END = 28.06
HEADS = [
    dict(start=0.0, end=4.2, kicker="Ketuk pun", title="Tak kemik.", pills=[(3.5, "Tebal")]),
    dict(start=4.2, end=5.95, kicker="Paling penting", title="Tak berkarat."),
    dict(start=5.95, end=11.95, kicker="Sesuai untuk", title="Orang bujang.",
         pills=[(7.1, "Duduk rumah sewa"), (9.0, "Masak maggi"), (10.3, "Goreng ikan")]),
    dict(start=11.95, end=16.95, kicker="Pemegang", title="Selesa.",
         pills=[(13.3, "Siap ada penutup"), (15.0, "Penutup pun ada pemegang")]),
    dict(start=16.95, end=21.2, kicker="Penutup", title="Cerah.",
         pills=[(17.9, "Nampak isi dalam"), (20.0, "Goreng ikan · ayam")]),
    dict(start=21.2, end=25.6, kicker="Tak payah", title="Buka-buka.",
         pills=[(21.6, "Tak perlu asyik guna sudip"), (24.0, "Tengok dari luar je")]),
]
IMAGES = [  # screenshot listing owner (skip: bendera Jerman, "senang dicuci", "diamond" — tak disebut)
    dict(src="work/v1/img/p1.jpg", start=2.4, end=4.2),     # multi-layer → "dia tebal"
    dict(src="work/v1/img/p2.jpg", start=12.0, end=13.3),   # comfort handle → "pemegang pun selesa"
    dict(src="work/v1/img/p3.jpg", start=13.3, end=15.0),   # wok + lid → "siap ada penutup"
    dict(src="work/v1/img/p4s.jpg", start=17.9, end=20.0),  # glass lid → "nampak daripada dalam"
]
CTA = dict(start=25.6, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 4.0 work/v1/cover.png --style 3 --title "Kuali Wok." \
#   --kicker "Non-stick · Tak berkarat" --pills "Tebal,Pemegang selesa,Penutup cerah" --pos bottom --y 760
