# Beg waterproof (dry bag) dengan injap buang angin (Drive 1hRQQz7syVuhLuTrJfOQ_NgSJq9-bP4t6) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/beg_waterproof.py work/v1/hf

REMOVE = [
    (2.92, 3.42),    # "okey"
    (6.45, 7.14),    # "okey"
    (9.05, 10.08),   # "okey. Nah"
    (14.86, 15.30),  # "aa / ha"
    (18.20, 20.08),  # "okey"
]
SRC_END = 35.95   # "beg kuning" tamat ~35.72
TAIL = 0.1

# Kepala di bahagian atas frame (y ~8–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 28.57
HEADS = [
    dict(start=0.0, end=2.50, kicker="Naik motor", title="Hujan lebat.", pills=[(0.81, "Tiba-tiba")]),
    dict(start=2.50, end=5.82, kicker="Beg ni jadi", title="Penyelamat.", pills=[(4.39, "Barang kita")]),
    dict(start=5.82, end=7.56, kicker="Beg ni", title="Waterproof."),
    dict(start=7.56, end=11.04, kicker="Simpan barang", title="Dalam ni.", pills=[(9.62, "Menggelembung")]),
    dict(start=11.04, end=13.64, kicker="Ada tempat", title="Buang angin."),
    dict(start=13.64, end=17.84, kicker="Buka · tekan", title="Angin keluar.",
         pills=[(13.95, "Buka"), (15.38, "Tekan saja"), (16.76, "Keluar sendiri")]),
    dict(start=17.84, end=20.36, kicker="Saiz dia", title="Lebih kecil."),
    dict(start=20.36, end=25.52, kicker="Nak bawa", title="Senang.",
         pills=[(22.10, "Raga motor"), (23.91, "Sangkut mana-mana")]),
]
IMAGES = []  # belum ada screenshot listing dari owner
CTA = dict(start=25.52, text="Beli di beg kuning")  # "Berminat dengan bag waterproof ni…"
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 5.5 work/v1/cover.png --style 3 --title "Waterproof." \
#   --kicker "Beg · Buang angin" --pills "Penyelamat barang,Jadi lebih kecil,Senang dibawa" --pos bottom --y 1300  # beg di dada–pinggang → teks bawah beg
