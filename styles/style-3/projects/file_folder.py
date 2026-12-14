# File folder plastik berbutang (Drive 1EfMP2rbibo0PI9VY1DnCBB1qi-LbFG1V) — Style 3
# Bina: python3 -I styles/style-3/build.py work/vid/raw.mp4 styles/style-3/projects/file_folder.py work/vid/hf

REMOVE = [
    (10.08, 10.36),  # "aa" sebelum "dia ada batang sini"
    (11.72, 12.37),  # "aa" sebelum "jadinya"
]
SRC_END = 19.3       # tamat terus selepas "…beg kuning ni"
TAIL = 0.3          # CTA >= 2 s (owner-approved, paip_singki)

# Kepala di atas frame (y ~10–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 17.03
HEADS = [
    dict(start=0.0, end=5.14, kicker="File folder", title="Simpan semua.",
         pills=[(1.04, "Nota"), (2.37, "Kertas"), (3.49, "Sijil")]),
    dict(start=5.14, end=6.44, kicker="Kena hujan", title="Tak basah."),
    dict(start=6.44, end=9.76, kicker="Ada beberapa", title="Warna.", pills=[(8.73, "Banyak jenis")]),
    dict(start=9.76, end=14.85, kicker="Ada butang", title="Tak jatuh.",
         pills=[(11.2, "Lebih selamat"), (13.32, "Harga murah")]),
]
IMAGES = []   # tiada gambar listing diberi
CTA = dict(start=14.85, text="Beli di beg kuning")   # mula pada "murah" supaya CTA >= 2 s
