# Payung auto besar (Drive 1RsP_zweXANqmdxk44CNZeNj5C4kq2eTr) — Style 3
# Plat kereta (biru 'VDA…' 2–6 s & 16–26 s, perak 0–2.5 s) dikaburkan dulu:
#   python3 -I styles/style-3/projects/payung2_tools/blur_plate_tm.py work/v1/raw.mp4 work/v1/rawb.mp4 work/v1/tm.log 1.1,450,1032,25,9,0,3.0
#   (kereta perak: template-match; kereta biru: kesan warna biru, kabur dari atas bumper — plat di situ)
# Bina: python3 -I styles/style-3/build.py work/v1/rawb.mp4 styles/style-3/projects/payung2.py work/v1/hf

REMOVE = [
    (7.74, 8.00),    # "aa" sebelum "tengok aku tutup"
    (11.18, 13.22),  # "aa, okey, aa, nak" selepas "lipat dengan sendiri" — tinggal "nak kemas…"
    (16.30, 16.53),  # "okey" sebelum "sangat mudah"
    (19.97, 20.60),  # "aa" selepas "pemegang dia pun", sebelum "tengok sangat cantik"
]
SRC_END = 25.85      # "…klik beg kuning" habis
TAIL = 0.1

# Kepala di atas frame (y ~10–30 %) → tajuk di BAWAH (sama macam projects/payung.py).
POSITION = "bottom"

END = 19.54
HEADS = [
    dict(start=0.0, end=3.80, kicker="Musim hujan", title="Sangat sesuai.",
         pills=[(1.92, "Guna payung ni")]),
    dict(start=3.80, end=6.24, kicker="Payung ni", title="Sangat besar.",
         pills=[(5.72, "Auto")]),
    dict(start=6.24, end=8.72, kicker="Tengok", title="Lipat sendiri.",
         pills=[(6.81, "Tutup · terus lipat")]),
    dict(start=8.72, end=11.88, kicker="Nak kemas", title="Ikat balik.",
         pills=[(9.92, "Ikat macam tu saja")]),
    dict(start=11.88, end=15.45, kicker="Sangat mudah", title="Design menarik.",
         pills=[(14.00, "Pemegang pun")]),
    dict(start=15.45, end=17.20, kicker="Tengok", title="Sangat cantik."),
]
IMAGES = []   # belum ada screenshot listing dari owner
CTA = dict(start=17.20, text="Beli di beg kuning")   # "Berminat, klik beg kuning"
# Cover: python3 -I tools/cover/make_cover.py work/v1/rawb.mp4 1.1 work/v1/cover.png --style 3 --title "Payung Auto." \
#   --kicker "Sangat besar · Lipat sendiri" --pills "Musim hujan,Senang ikat,Design menarik" --pos bottom --y 1180
