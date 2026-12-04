# Shilajit & Tongkat Ali (Drive 1v1vm8fb-5x_ZRcm5V737GWb6fJMmi_cQ) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/shilajit.py work/v1/hf

REMOVE = [
    (0.0, 0.48),     # "aa"
    (3.82, 6.10),    # "buat kerja berat tu selalu, buat" (cubaan pertama + gagap)
    (9.80, 10.23),   # "okey"
    (13.45, 13.75),  # "okey"
    (17.80, 18.15),  # "dia" (ulang)
    (25.75, 30.25),  # "untuk kaum lelaki, okey, dia akan dapat" (cubaan pertama)
]
SRC_END = 38.0
TAIL = 0.1

# Kepala di bahagian atas frame (y ~5–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 27.13
HEADS = [
    dict(start=0.0, end=7.16, kicker="Selalu penat", title="Badan lemah.",
         pills=[(2.47, "Kelesuan"), (3.69, "Selalu buat kerja berat"), (5.56, "Nak pulihkan tenaga")]),
    dict(start=7.16, end=10.09, kicker="Cuba amalkan", title="Shilajit.", pills=[(9.2, "+ Tongkat Ali")]),
    dict(start=10.09, end=13.47, kicker="Bentuk sachet", big=[(12.25, "10")], sub="pieces satu kotak."),
    dict(start=13.47, end=16.56, kicker="Lagi satu", title="Imun badan.", pills=[(14.06, "Bantu tingkatkan imun")]),
    dict(start=16.56, end=20.16, kicker="Rasa dia", title="Lebih bertenaga.", pills=[(18.74, "Lebih bersemangat")]),
    dict(start=20.16, end=22.92, kicker="Kaum lelaki", title="Lagi banyak manfaat."),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/nama.jpg", start=8.40, end=10.09),     # Shilajit & Tongkat Ali Liquid (nama disebut)
    dict(src="work/v1/img/sachet.jpg", start=10.30, end=13.40),  # 10 sachets
    dict(src="work/v1/img/imun.jpg", start=14.00, end=16.50),    # Supports Immunity / Boosts Energy
    dict(src="work/v1/img/lelaki.jpg", start=20.30, end=22.85),  # Male strength (kaum lelaki)
]
CTA = dict(start=22.92, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 31.9 work/v1/cover.png --style 3 --title "Tongkat Ali." \
#   --kicker "Shilajit · Liquid" --pills "10 sachet sekotak,Bantu imun badan,Lebih bertenaga" --pos bottom --y 980   # teks bawah kotak supaya produk nampak penuh
