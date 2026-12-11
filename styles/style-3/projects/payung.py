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
IMAGES = []   # tiada screenshot listing lagi
CTA = dict(start=22.32, text="Beli di beg kuning")   # "Berminat dengan payung auto ni, klik link di bawah"
