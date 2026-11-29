# Kasut kanvas EVA (Drive 1CXR4s91Dm0aCr7abdPUjYUUEbSed9mOu) — Style 3, TANPA SUARA (video asal tiada pitch)
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/kasut.py work/v1/hf
# Fakta dari listing + owner: kasut sneaker man casual, senang sarung, saiz 39–44 (kaki lebar → pilih 1 saiz besar), hitam, biru, coklat,
# Ship Today, Ready Stock. Suara video dibisukan selepas build (hf/voice.m4a → senyap): tiada suara utama.

SILENCE_DB = -200     # tiada suara → jangan potong "senyap" automatik
REMOVE = [
    (1.0, 4.6),       # dia berpaling ke tepi
]
SRC_END = 21.9
TAIL = 0.0

# Kepala di atas frame → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 18.3
HEADS = [
    dict(start=0.0, end=3.4, kicker="Man casual", title="Kasut sneaker.", pills=[(1.2, "Ready stock")]),
    dict(start=3.4, end=6.8, kicker="Warna", title="3 pilihan.", pills=[(3.8, "Hitam"), (4.5, "Biru"), (5.2, "Coklat")]),
    dict(start=6.8, end=10.2, kicker="Design", title="Senang sarung.", pills=[(7.5, "Tapak putih")]),
    dict(start=10.2, end=13.6, kicker="Saiz · dari", big=[(10.6, "39"), (11.6, "44")],
         sub="kaki lebar? ambil 1 saiz besar."),
    dict(start=13.6, end=15.6, kicker="Order hari ni", title="Ship today."),
]
IMAGES = [
    dict(src="work/v1/img/p1.jpg", start=0.5, end=3.4),
    dict(src="work/v1/img/p4.jpg", start=4.3, end=6.8),
    dict(src="work/v1/img/p2.jpg", start=10.4, end=13.6),
]
CTA = dict(start=15.6, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 7.0 work/v1/cover.png --style 3 --title "Kasut Sneaker." \
#   --kicker "Man casual · Senang sarung" --pills "3 warna,Saiz 39–44,Ready stock" --pos bottom --y 760   # teks di tengah (owner)
# Muzik: tiada dalam video — owner tambah lagu dari TikTok Commercial Music Library masa upload.
