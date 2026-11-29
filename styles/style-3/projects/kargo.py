# Seluar kargo hijau (Drive 1-fyYuTpL7bCeLCyFppblNQ7MJzx9yiJf) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/kargo.py work/v1/hf

REMOVE = [
    (2.17, 2.72),    # "okay"
    (7.70, 11.40),   # "Poket pusing, aa, luar jadi keras gitu. Aa" (owner: potong)
    (14.22, 14.46),  # "aa"
    (15.45, 18.49),  # "okay. Seluar ni, noo. Aa, okay" (cubaan pertama, ulang)
    (21.65, 22.05),  # "aa"
]
SRC_END = 31.40   # ayat terakhir habis ~30.7
TAIL = 1.9

# Kepala tak nampak (kamera fokus seluar, baju di atas) → tajuk di ATAS (default).
END = 19.04
HEADS = [
    dict(start=0.0, end=4.95, kicker="Seluar", title="Kargo.",
         pills=[(1.02, "Poket belakang · 2"), (2.82, "Poket peha · kanan kiri")]),
    dict(start=4.95, end=9.15, kicker="Sangat", title="Banyak poket.",
         pills=[(5.22, "Poket biasa · kanan kiri")]),
    dict(start=9.15, end=12.00, kicker="Kain dia", title="Tebal.",
         pills=[(9.80, "Tahan lasak"), (10.60, "Heavy duty")]),
    dict(start=12.00, end=15.30, kicker="Sesuai untuk", title="Aktiviti lasak.",
         pills=[(12.14, "Camping"), (13.08, "Memancing"), (13.75, "Naik motor")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/p1.jpg", start=0.60, end=2.40),   # Men's cargo pants, warna
    dict(src="work/v1/img/p2.jpg", start=3.00, end=4.80),   # 6 pocket cargo pants
    dict(src="work/v1/img/p3.jpg", start=5.60, end=7.80),   # detail poket
    dict(src="work/v1/img/p4.jpg", start=9.80, end=11.70),  # size chart / tahan lasak
]
CTA = dict(start=15.30, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 28.5 work/v1/cover.png --style 3 --title "Seluar Kargo." \
#   --kicker "Banyak poket · Kain tebal" --pills "Tahan lasak,Heavy duty,Sesuai aktiviti lasak" --pos bottom --y 760   # teks di dada, bawah muka
