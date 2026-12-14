# Kasut berlubang v2 (Drive 1DjSrn7S1TIvkovTpt38NEXmXAcI1EmKH) — Style 3 (produk sama dgn projects/kasut_lubang.py)
# Bina: python3 -I styles/style-3/build.py work/v3new/raw.mp4 styles/style-3/projects/kasut_lubang2.py work/v3new/hf

REMOVE = [
    (8.45, 9.12),    # "okay" selepas "memang top"
    (12.30, 14.52),  # "aa, dia tak, apa ni" (tersangkut) → "lantai licin, dia melekat"
    (15.40, 16.42),  # "anti-slip" tak jelas (owner: buang)
    (18.12, 18.60),  # "okay" selepas "tak jatuh"
    (23.32, 23.93),  # "okay" selepas "nak cuci"
]
SRC_END = 32.70
TAIL = 0.1

# Kepala kebanyakannya terpotong di atas frame, kasut di paras dada–pinggang → tajuk di ATAS (atas dada, tak tutup kasut).
POSITION = "top"

END = 23.51
HEADS = [
    dict(start=0.0, end=5.0, kicker="Kasut sneaker", title="Berlubang.",
         pills=[(2.0, "Dia berlubang"), (3.04, "Bahagian kain")]),
    dict(start=5.0, end=8.6, kicker="Tapak dia", title="Memang top.",
         pills=[(6.76, "Tapak basah"), (7.82, "Simen basah")]),
    dict(start=8.6, end=11.14, kicker="Lantai licin", title="Tetap melekat.",
         pills=[(9.6, "Dia tak jatuh")]),
    dict(start=11.14, end=15.44, kicker="Span dalam", title="Boleh buka.",
         pills=[(12.2, "Span dia"), (13.77, "Buka · cuci")]),
    dict(start=15.44, end=20.18, kicker="Pakai dia", title="Lebih selesa.",
         pills=[(16.6, "Lebih selesa"), (18.12, "Udara lebih lancar")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py); 3 dari 9, padan dgn apa yg disebut
    dict(src="work/v3new/img/steps.jpg", start=7.82, end=9.22),   # dipakai atas tangga simen – "simen basah"
    dict(src="work/v3new/img/khaki.jpg", start=15.54, end=16.94), # dipakai – "pakai kasut ni lebih selesa"
    dict(src="work/v3new/img/light.jpg", start=18.12, end=19.52), # cahaya tembus jaring – "pengaliran udara"
]
CTA = dict(start=20.18, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v3new/raw.mp4 31.8 work/v3new/cover.png --style 3 --title "Sneaker." \
#   --kicker "Kasut berlubang · Tetap melekat" --pills "Span boleh cuci,Lebih selesa,Udara lancar" --pos bottom --y 330
