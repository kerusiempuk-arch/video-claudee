# Soldering Iron tanpa wayar (USB, 3 tahap) (Drive 1qL3IFZFmfWTyyOp98ypYFbnzcD1rLuo1)
# Cover: python3 -I tools/cover/make_cover.py work/soldering_iron3/raw.mp4 92.9 work/soldering_iron3/cover.png --style 3 --title "Soldering Iron." --kicker "Tanpa wayar · Portable" --pills "3 tahap panas,Satu set lengkap" --pos bottom --y 1370
# Bina: python3 -I styles/style-3/build.py work/soldering_iron3/raw.mp4 styles/style-3/projects/soldering_iron.py work/soldering_iron3/hf
# Produk sama (video lain) : styles/style-1/projects/soldering_iron_v2.py
REMOVE = [
    (8.12, 8.34),     # jeda
    (9.56, 9.84),     # "haa"
    (14.82, 17.48),   # "haa ini aku baru nak pasang, haa"
    (21.92, 22.26),   # "haa"
    (24.98, 26.56),   # "okey"
    (29.72, 30.32),   # "haa ni"
    (31.52, 31.76),   # jeda
    (33.08, 39.02),   # "okey, aku baru nak pasang" + ambil pertama "lingkaran timah"
    (43.02, 49.82),   # "haa ini… dekatlah, dekat dulu…" (cakap dengan jurukamera)
    (55.20, 55.90),   # "okey"
    (58.84, 61.78),   # "okey, haa"
    (62.96, 64.98),   # "okey, haa"
    (70.32, 73.92),   # "hmm"
    (74.76, 75.64),   # "okey"
    (84.36, 85.08),   # "haa"
]
MIN_SILENCE = 0.36   # 0.30 memotong "te-" dalam "tekan sini" (56.88)
SRC_END = 93.85
TAIL = 0.3
POSITION = "bottom"   # kepala di atas frame
HEAD_Y = 1330         # turun sikit (biasa 1240) supaya iron + lampu di tangan nampak

END = 48.35
HEADS = [
    dict(start=0.0, end=4.06, kicker="Soldering iron", title="Lagi mudah."),
    dict(start=4.06, end=7.50, kicker="Tak payah sambung", title="Tanpa wayar.", pills=[(5.1, "Tak payah plug")]),
    dict(start=7.50, end=11.98, kicker="Mudah alih", title="Portable.", pills=[(9.26, "Tak payah tarik wayar")]),
    dict(start=11.98, end=18.36, kicker="Cara pasang", title="Sangat senang.",
         pills=[(13.3, "Pemegang"), (15.52, "Muncung"), (16.18, "Pasang macam ni saja")]),
    dict(start=18.36, end=25.36, kicker="Dalam satu kotak", title="Lengkap.",
         pills=[(20.26, "Soldering iron"), (22.10, "Muncung"), (22.92, "Lingkaran timah"), (24.38, "Kabel pengecas")]),
    dict(start=25.36, end=29.02, kicker="Siap ada", title="Stand.", pills=[(27.0, "Tempat cuci muncung")]),
    dict(start=29.02, end=31.94, kicker="Cara guna", big=[(29.02, "Tekan"), (30.94, "5 saat")], pills=[(30.6, "Lebih kurang")]),
    dict(start=31.94, end=35.62, kicker="Lampu menyala", title="3 warna.",
         pills=[(33.2, "Biru"), (34.0, "Merah"), (35.0, "Hijau")]),
    dict(start=35.62, end=38.58, kicker="3 tahap panas", big=[(35.62, "Low"), (36.96, "Medium")], sub="lampu hijau · lampu biru"),
    dict(start=38.58, end=41.34, kicker="Lampu merah · high", title="Paling panas."),
    dict(start=41.34, end=45.36, kicker="Senang guna", title="Semua lengkap."),
]
IMAGES = [            # listing owner; hanya yang sepadan dengan apa disebut
    dict(src="assets/products/soldering_iron_tanpa_wayar/crop/pemegang_muncung.jpg", start=2.3, end=3.7),   # nama produk
    dict(src="assets/products/soldering_iron_tanpa_wayar/crop/set_kotak.jpg", start=18.7, end=20.1),        # "dalam satu kotak ni"
    dict(src="assets/products/soldering_iron_tanpa_wayar/crop/stand.jpg", start=25.4, end=26.85),           # "stand dia" (footage: meja kosong)
]
CTA = dict(start=45.36, text="Beli di beg kuning")   # mula pada "harga pun sangat murah"
