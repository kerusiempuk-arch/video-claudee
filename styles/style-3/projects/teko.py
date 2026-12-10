# Teko air / jag termos TYESO 2.5 L (Drive 1fDBQxA3bSIsR1kgQIr7ArShk4pg-kfii) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/teko.py work/v1/hf

REMOVE = [
    (2.95, 3.22),    # "aa" (sebelum "sebabnya")
    (6.12, 6.42),    # "aa" (sebelum "macam roda")
    (14.20, 14.45),  # "okay"
    (16.90, 17.20),  # "aa" (sebelum "kena tekan")
    (22.85, 23.05),  # "okay"
]
SRC_END = 31.25   # tamat selepas "beg kuning" (bunyi samar selepasnya dibuang)
TAIL = 0.1

# Kepala di bahagian atas frame (y ~10–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 25.17
HEADS = [
    dict(start=0.0, end=7.76, kicker="Tapak dia", title="Boleh pusing.",
         pills=[(3.48, "Bawah · macam roda"), (6.43, "Tapak berpusing")]),
    dict(start=7.76, end=11.4, kicker="Jangan risau", title="Tak keluar.",
         pills=[(7.96, "Tuang macam ni"), (9.28, "Anak-anak kecil")]),
    dict(start=11.4, end=13.44, kicker="Terbalik pun", title="Tak tumpah."),
    dict(start=13.44, end=15.8, kicker="Cara tuang", title="Tekan dulu.",
         pills=[(13.75, "Tekan sini · air keluar")]),
    dict(start=15.8, end=18.92, kicker="Saiz besar", big=[(17.44, "2.5L")], sub="liter · saiz besar."),
    dict(start=18.92, end=21.7, kicker="Ada", title="Pelbagai.",
         pills=[(19.27, "Pelbagai saiz"), (20.0, "Pelbagai warna")]),
]
IMAGES = [  # listing owner (crop-listing.py): 1/8 hero, 8/8 empat warna
    dict(src="work/v1/img/p1.jpg", start=16.0, end=17.4),    # "Saiz je besar" — sebelum 2.5L muncul
    dict(src="work/v1/img/p8.jpg", start=19.27, end=20.67),  # "pelbagai saiz, pelbagai warna"
]
CTA = dict(start=21.7, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 26.5 work/v1/cover.png --style 3 --title "Teko TYESO." \
#   --kicker "Boleh pusing · Tak tumpah" --pills "2.5 liter,Tekan baru keluar,Pelbagai warna" --pos bottom --y 1260   # teks bawah teko (paras dada)
