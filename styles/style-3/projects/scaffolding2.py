# Scaffolding / staging lipat — video kedua (Drive 1CxFWDp8_2OyATc1bzabl_pN_k8pW4EQ2) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1cx/raw.mp4 styles/style-3/projects/scaffolding2.py work/v1cx/hf

REMOVE = [
    (9.50, 9.73),    # "aa" selepas "rumah aku"
    (18.50, 19.90),  # "aa, dia, ya spesial ni" (tersangkut) → terus "Dia ringan"
    (28.10, 28.84),  # "Okay, aa"
    (35.40, 35.88),  # "okay" sebelum "harga pun sangat murah"
]
SRC_END = 40.65
TAIL = 0.1
POSITION = "bottom"   # kepala di y ~15–35 % → tajuk di bawah

END = 32.98
HEADS = [
    dict(start=0.0, end=2.72, kicker="Sangat membantu", title="Memudahkan."),
    dict(start=2.72, end=5.40, kicker="Ini", title="Scaffolding.", pills=[(3.08, "Atau staging")]),
    dict(start=5.40, end=8.48, kicker="Aku beli", title="Untuk cat rumah."),
    dict(start=8.48, end=14.88, kicker="Tempat tinggi", title="Senang.",
         pills=[(11.45, "Cat siling"), (12.96, "Dinding atas")]),
    dict(start=14.88, end=19.80, kicker="Dia", title="Ringan.", pills=[(17.55, "Senang kemas · buka")]),
    dict(start=19.80, end=23.08, kicker="Boleh", title="Lipat.", pills=[(21.45, "Senang simpan")]),
    dict(start=23.08, end=26.19, kicker="Kaki dia", title="Ada level."),
    dict(start=26.19, end=29.96, kicker="Ketinggian", title="Boleh laras.",
         pills=[(27.32, "Ada lubang-lubang"), (28.55, "Harga murah")]),
]
IMAGES = [  # listing owner (crop-listing.py); kad ~1.4 s, tidak bersambung
    dict(src="work/v1cx/img/p4t.jpg", start=6.0, end=7.4),    # 4/9 tile "Interior decoration" pada "nak mengecat rumah"
    dict(src="work/v1cx/img/p8.jpg", start=15.9, end=17.3),   # 8/9 "lightweight… easy to carry and store" pada "dia ringan"
    dict(src="work/v1cx/img/p5.jpg", start=21.2, end=22.6),   # 5/9 "Usage demonstration" (lipat/buka) pada "boleh lipat, buka, simpan"
]
# CTA pada "berminat dengan scaffolding ni" → 2.9 s
CTA = dict(start=29.96, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1cx/raw.mp4 40.2 work/v1cx/cover.png --style 3 --title "Scaffolding." \
#   --kicker "Ringan · Boleh lipat" --pills "Untuk cat rumah,Boleh laras,Senang simpan" --pos bottom --y 1380
