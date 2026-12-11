# Payung auto (Drive 1X6nV-p6aBh1f2-U74Pg6RNwDZyLzRJV0) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/payung.py work/v1/hf

REMOVE = [
    (5.95, 6.48),    # "okay" selepas "payung tetap berguna"
    (11.00, 12.05),  # "aa" selepas "tengok aku tutup"
    (16.62, 17.62),  # "okay" selepas "tali dia kita ikat saja"
]
SRC_END = 32.24      # "…klik link di bawah" habis betul-betul di hujung klip
TAIL = 0.1

# Kepala di atas frame (y ~10–30 %), payung terbuka di atas pada awal → tajuk di BAWAH.
POSITION = "bottom"

END = 25.56
HEADS = [
    dict(start=0.0, end=5.23, kicker="Hujan · panas", title="Tetap payung.",
         pills=[(0.1, "Musim hujan"), (1.1, "Musim panas"), (2.95, "Tetap berguna")]),
    dict(start=5.23, end=8.52, kicker="Payung ini", title="Auto.",
         pills=[(6.35, "Senang buka"), (7.1, "Senang tutup")]),
    dict(start=8.52, end=11.54, kicker="Tengok", title="Tutup sendiri."),
    dict(start=11.54, end=14.52, kicker="Lepas tutup", title="Terus simpan.",
         pills=[(11.6, "Ikat tali saja")]),
    dict(start=14.52, end=17.78, kicker="Pemegang · design", title="Sangat menarik.",
         pills=[(15.3, "Lain daripada lain")]),
    dict(start=17.78, end=22.32, kicker="Pemegang", title="Boleh gantung.",
         pills=[(19.3, "Gantung kat tali"), (20.8, "Senang pegang")]),
]
IMAGES = [  # screenshot listing dari owner (crop-listing.py + buang jalur hitam); 2 kad sahaja, ~1.4 s
    dict(src="work/v1/img/cara_c.jpg", start=5.35, end=6.75),   # "payung ni auto, nak buka nak tutup" → Cara Penggunaan Payung (BM)
    dict(src="work/v1/img/hook.jpg", start=19.3, end=20.7),     # "boleh gantung kat tali" → payung pemegang cangkuk (tile tengah listing 6/9)
]
# Dilangkau: saiz 95/105 cm, rib, UV, "4 models", LEXUZ hero, One-Click/cap — tak disebut dalam video.
CTA = dict(start=22.32, text="Beli di beg kuning")   # "Berminat dengan payung auto ni, klik link di bawah"
