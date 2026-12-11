# Payung auto (Drive 1X6nV-p6aBh1f2-U74Pg6RNwDZyLzRJV0) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/payung.py work/v1/hf

REMOVE = [
    (2.95, 4.50),    # "tetap payung" (owner: saat ke-2 buang) — tinggal "musim panas ke, payung tetap berguna"
    (5.95, 6.48),    # "okay" selepas "payung tetap berguna"
    (11.00, 12.05),  # "aa" selepas "tengok aku tutup"
    (16.62, 17.62),  # "okay" selepas "tali dia kita ikat saja"
]
SRC_END = 32.24      # "…klik link di bawah" habis betul-betul di hujung klip
TAIL = 0.1

# Kepala di atas frame (y ~10–30 %), payung terbuka di atas pada awal → tajuk di BAWAH.
POSITION = "bottom"

END = 24.19
HEADS = [
    dict(start=0.0, end=3.86, kicker="Hujan · panas", title="Tetap berguna.",
         pills=[(0.1, "Musim hujan"), (1.1, "Musim panas")]),
    dict(start=3.86, end=7.15, kicker="Payung ini", title="Auto.",
         pills=[(4.98, "Senang buka"), (5.73, "Senang tutup")]),
    dict(start=7.15, end=10.17, kicker="Tengok", title="Tutup sendiri."),
    dict(start=10.17, end=13.15, kicker="Lepas tutup", title="Terus simpan.",
         pills=[(10.23, "Ikat tali saja")]),
    dict(start=13.15, end=16.41, kicker="Pemegang · design", title="Sangat menarik.",
         pills=[(13.93, "Lain daripada lain")]),
    dict(start=16.41, end=20.95, kicker="Pemegang", title="Boleh gantung.",
         pills=[(17.93, "Gantung kat tali"), (19.43, "Senang pegang")]),
]
IMAGES = [  # screenshot listing dari owner (crop-listing.py + buang jalur hitam); 2 kad sahaja, ~1.4 s
    dict(src="work/v1/img/cara_c.jpg", start=3.98, end=5.38),   # "payung ni auto, nak buka nak tutup" → Cara Penggunaan Payung (BM)
    dict(src="work/v1/img/hook.jpg", start=17.93, end=19.33),     # "boleh gantung kat tali" → payung pemegang cangkuk (tile tengah listing 6/9)
]
# Dilangkau: saiz 95/105 cm, rib, UV, "4 models", LEXUZ hero, One-Click/cap — tak disebut dalam video.
CTA = dict(start=20.95, text="Beli di beg kuning")   # "Berminat dengan payung auto ni, klik link di bawah"
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 2.3 work/v1/cover.png --style 3 --title "Payung Auto." \
#   --kicker "Senang buka · Tutup sendiri" --pills "Hujan · panas,Boleh gantung,Design menarik" --pos bottom --y 1180
#   (t 2.3 paling tajam, payung terbuka penuh + muka; teks di bawah tangan supaya pemegang & payung nampak)
