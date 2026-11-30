# Lampu kepala / headlamp LED (Drive 1t9KVxHuan80sXcvL_FYqrubw-_d8RD0r) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/headlamp.py work/v1/hf

REMOVE = [
    (6.20, 6.62),    # "okey"
    (12.75, 20.60),  # "okey lampu ni" (tak habis) + sembang dengan perakam ("sini", "nampak muka apa")
    (27.85, 28.30),  # "okey"
    (30.08, 31.42),  # "aa, dia ada," (ulangan)
    (33.95, 39.35),  # "sini" + "okey" (sembang)
    (43.30, 44.55),  # "warna kuning" pertama (ulangan)
    (47.00, 61.20),  # "okey" + senyap panjang + "okey lagi, emm, haa"
    (65.10, 66.70),  # "warna merah" pertama (ulangan)
    (68.30, 80.10),  # "sini belakang" + "dah dah dah" (sembang, jalan masuk rumah)
]
SRC_END = 85.9
TAIL = 1.9

# Kepala di bahagian atas frame + tompok cahaya lampu di atas (39–45 s) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 29.84
HEADS = [
    dict(start=0.0, end=4.85, kicker="Lampu kepala", title="Sangat terang.",
         pills=[(0.11, "Zoom in · zoom out"), (2.72, "Kawasan luas nampak")]),
    dict(start=4.85, end=9.36, kicker="Tengok sini", title="Memang terang.", pills=[(7.76, "Boleh zoom")]),
    dict(start=9.36, end=11.6, kicker="Bateri", title="Ada indikator."),
    dict(start=11.6, end=13.68, kicker="Tali dia", title="Lembut."),
    dict(start=13.68, end=16.68, kicker="Mod cahaya", title="Beberapa mod."),
    dict(start=16.68, end=20.4, kicker="Mod cahaya", title="Lain warna.",
         pills=[(18.1, "Putih"), (18.6, "Kuning"), (19.0, "Biru")]),
    dict(start=20.4, end=24.9, kicker="Lagi satu", title="Lampu tepi.",
         pills=[(22.12, "Putih"), (23.5, "Merah · berkelip")]),
    dict(start=24.9, end=26.55, kicker="Boleh laras", title="Atas · bawah.",
         pills=[(25.0, "Tunduk · dongak")]),
]
IMAGES = []   # tiada gambar produk diberi
CTA = dict(start=26.55, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 22.0 work/v1/cover.png --style 3 --title "Lampu Kepala LED." \
#   --kicker "Sangat terang · Boleh zoom" --pills "Indikator bateri,Tali lembut,Lampu tepi merah" --pos bottom --y 600   # produk di pinggang
