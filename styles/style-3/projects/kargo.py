# Seluar kargo hijau (Drive 1-fyYuTpL7bCeLCyFppblNQ7MJzx9yiJf) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/kargo.py work/v1/hf

REMOVE = [
    (2.17, 2.72),    # "okay"
    (9.33, 9.94),    # "aa"
    (11.15, 11.40),  # "aa"
    (14.22, 14.46),  # "aa"
    (15.45, 18.49),  # "okay. Seluar ni, noo. Aa, okay" (cubaan pertama, ulang)
    (21.65, 22.05),  # "aa"
]
SRC_END = 31.40   # ayat terakhir habis ~30.7
TAIL = 1.9

# Kepala tak nampak (kamera fokus seluar, baju di atas) → tajuk di ATAS (default).
END = 21.28
HEADS = [
    dict(start=0.0, end=7.40, kicker="Seluar", title="Kargo.",
         pills=[(1.02, "Poket belakang · 2"), (2.82, "Poket peha · kanan kiri")]),
    dict(start=7.40, end=11.35, kicker="Sangat", title="Banyak poket.",
         pills=[(7.79, "Poket biasa · kanan kiri")]),
    dict(start=11.35, end=14.20, kicker="Kain dia", title="Tebal.",
         pills=[(11.95, "Tahan lasak"), (12.75, "Heavy duty")]),
    dict(start=14.20, end=17.55, kicker="Sesuai untuk", title="Aktiviti lasak.",
         pills=[(14.47, "Camping"), (15.37, "Memancing"), (16.00, "Naik motor")]),
]
IMAGES = []   # tiada gambar produk diberi
CTA = dict(start=17.55, text="Beli di beg kuning")
