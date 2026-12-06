# Beg Guni saiz besar (Drive 1y8sm3c6KuCqC0eGZLNfqPznc5KbWLMVY)
# Bina: python3 -I styles/style-3/build.py work/v3/raw.mp4 styles/style-3/projects/beg_goni.py work/v3/hf

REMOVE = [
    (0.0, 0.85),     # "Aa,"
    (2.70, 3.45),    # "musi" pertama (ulangan)
    (6.34, 6.72),    # "aa"
    (10.26, 10.84),  # "aa"
    (14.05, 14.74),  # "aa"
    (18.30, 19.85),  # "okay. Aa,"
]
SRC_END = 26.05
TAIL = 0.1
POSITION = "bottom"   # kepala di atas frame

END = 19.2
HEADS = [
    dict(start=0.0, end=3.5, kicker="Balik kampung", title="Musim cuti.",
         pills=[(1.6, "Cuti sekolah"), (2.75, "Musim raya")]),
    dict(start=3.5, end=6.0, kicker="Ada beg ni", title="Beg Guni Besar.",
         pills=[(4.5, "Keluarga ramai")]),
    dict(start=6.0, end=12.5, kicker="Lagi senang", title="Muat semua.",
         pills=[(8.0, "Baju anak-anak"), (9.7, "Baju sendiri"), (11.0, "Tersusun · kemas")]),
    dict(start=12.5, end=15.95, kicker="Tak payah", title="Banyak beg.",
         pills=[(12.5, "Satu beg cukup"), (14.5, "Pelbagai saiz")]),
]
IMAGES = []
CTA = dict(start=15.95, text="Beli di beg kuning")
