# File folder plastik berbutang (Drive 1EfMP2rbibo0PI9VY1DnCBB1qi-LbFG1V) — Style 3
# Bina: python3 -I styles/style-3/build.py work/vid/raw.mp4 styles/style-3/projects/file_folder.py work/vid/hf

REMOVE = [
    (9.97, 10.42),   # "aa" sebelum "dia ada batang sini"
    (11.72, 12.37),  # "aa" sebelum "jadinya"
]
SRC_END = 19.3       # tamat terus selepas "…beg kuning ni"
TAIL = 0.3          # CTA >= 2 s (owner-approved, paip_singki)

# Kepala di atas frame (y ~10–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 16.90
HEADS = [
    dict(start=0.0, end=5.14, kicker="File folder", title="Simpan semua.",
         pills=[(1.04, "Nota"), (2.37, "Kertas"), (3.49, "Sijil")]),
    dict(start=5.14, end=6.44, kicker="Kena hujan", title="Tak basah."),
    dict(start=6.44, end=9.63, kicker="Ada beberapa", title="Warna.", pills=[(8.73, "Banyak jenis")]),
    dict(start=9.63, end=14.72, kicker="Ada butang", title="Tak jatuh.",
         pills=[(11.07, "Lebih selamat"), (13.19, "Harga murah")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py); kad pendek, tak bertindih
    dict(src="work/vid/img/p5.jpg", start=2.2, end=3.6),     # 5/9 folder berisi kertas — "nota, kertas"
    dict(src="work/vid/img/p7.jpg", start=11.6, end=13.0),   # 7/9 "Button design · prevent files from falling" — "lebih selamat, tak jatuh"
]   # warna: footage dah tunjuk warna → tiada kad; 1/2/3/4/6/9 ada spec tak disebut (A4, 6PCS, 2cm, 300 sheets, side opening)
CTA = dict(start=14.72, text="Beli di beg kuning")   # mula pada "murah" supaya CTA >= 2 s
# Cover: python3 -I tools/cover/make_cover.py work/vid/raw.mp4 17.8 work/vid/cover.png --style 3 --title "File Folder." \
#   --kicker "Butang · Tak jatuh" --pills "Nota · Kertas,Pelbagai warna,Harga murah" --pos bottom --y 1560
#   (folder dikembangkan di dada sampai pinggang → teks di BAWAH produk)
