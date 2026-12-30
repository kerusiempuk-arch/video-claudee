# Jag air Tyeso 2,500 ml (Drive 1ujyo4iPaYJrZc5-HJb_umC5WQInIhggd)
# Bina: python3 -I styles/style-3/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (2.03, 2.66),    # "aaa" selepas "Tyeso"
    (12.48, 13.15),  # "aaa" sebelum "yang aku ni"
]
SRC_END = 31.25      # terus selepas "…beg kuning ni"
TAIL = 0.1
POSITION = "bottom"  # muka di 10–30 % atas frame

# --- overlay, masa SELEPAS dipotong
END = 26.65
HEADS = [
    dict(start=0.0, end=1.8, kicker="Jag air", title="Tyeso."),
    dict(start=1.8, end=4.68, kicker="Boleh", title="Berpusing.", pills=[(2.95, "Bawah macam ada roda")]),
    dict(start=4.68, end=7.6, kicker="Lebih selamat", title="Tak tumpah.", pills=[(6.12, "Terbalik pun tak tumpah")]),
    dict(start=7.6, end=10.75, kicker="Nak tuang air", title="Tekan picu.", pills=[(9.2, "Baru air keluar")]),
    dict(start=10.75, end=13.72, kicker="Saiz dia", big=[(11.3, "2,500")], sub="ml."),
    dict(start=13.72, end=16.28, kicker="Ada pelbagai", title="Saiz · warna."),
    dict(start=16.28, end=19.48, kicker="Air panas · tahan", big=[(17.0, "12")], sub="jam."),
    dict(start=19.48, end=23.0, kicker="Air sejuk · tahan", big=[(19.75, "24")], sub="jam.", pills=[(22.0, "Sangat lama")]),
]
IMAGES = []
CTA = dict(start=23.0, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/flask/raw.mp4 22.0 work/flask/cover.png --style 3 --title "Jag Tyeso." --kicker "2,500 ml · Tak tumpah" --pills "Panas 12 jam,Sejuk 24 jam,Boleh berpusing" --pos bottom --y 1500
