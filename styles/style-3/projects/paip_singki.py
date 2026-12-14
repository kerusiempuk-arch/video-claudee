# Paip singki stainless (Drive 1__kUJRqkfyo1O4JHBsxNYUab0bFgdzHH) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1__kU/raw.mp4 styles/style-3/projects/paip_singki.py work/v1__kU/hf

REMOVE = [
    (4.55, 4.80),    # "aa" (selepas "rumah aku ni")
    (5.74, 6.00),    # "aa"
    (13.28, 13.90),  # "aa" (sebelum "nak buat macam mana ke")
    (17.76, 18.60),  # "okey, aa" (selepas "letak" — "letak" habis 17.75)
    (20.08, 21.06),  # "aa"/"dan"
]
SRC_END = 25.75
TAIL = 0.3   # CTA mula pada "agak murah" → >= 2 s

# Kepala di atas frame (y ~5–25 %), paip dipegang paras pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 19.52
HEADS = [
    dict(start=0.0, end=4.68, kicker="Di rumah", title="Paip singki.",
         pills=[(0.77, "Ada singki?"), (3.82, "Sangat sesuai")]),
    dict(start=4.68, end=7.72, kicker="Stainless steel", title="Tak berkarat.", pills=[(6.96, "Heavy duty")]),
    dict(start=7.72, end=14.52, kicker="Boleh adjust", title="Ikut suka.",
         pills=[(9.14, "Bengkok"), (10.32, "Lurus"), (12.24, "Ikut kesesuaian")]),
    dict(start=14.52, end=17.36, kicker="Siap ada", title="Filter.", pills=[(15.88, "Harga murah")]),
]
IMAGES = [  # screenshot listing owner (crop): 4/9 tajuk + paip, 8/9 tanpa "Anti-clog" & "Universal Fit"
    dict(src="work/v1__kU/img/nama.jpg", start=2.0, end=3.4),        # "Paip singki." — nama produk
    dict(src="work/v1__kU/img/stainless.jpg", start=5.0, end=6.4),   # "stainless tak berkarat"
]   # tiada kad masa "bengkok/lurus" & "filter" — abang tunjuk sendiri dalam footage
CTA = dict(start=17.36, text="Beli di beg kuning")   # mula pada "agak murah" (lepas tu terus "berminat… beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1__kU/raw.mp4 22.6 work/v1__kU/cover.png --style 3 --title "Paip Singki." \
#   --kicker "Stainless · Tak berkarat" --pills "Heavy duty,Boleh bengkok,Ada filter" --pos bottom --y 1580   # teks bawah paip (y 640 tutup penapis)
