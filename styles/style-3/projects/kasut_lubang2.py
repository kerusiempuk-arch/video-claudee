# Kasut berlubang v2 (Drive 1DjSrn7S1TIvkovTpt38NEXmXAcI1EmKH) — Style 3 (produk sama dgn projects/kasut_lubang.py)
# Bina: python3 -I styles/style-3/build.py work/v3new/raw.mp4 styles/style-3/projects/kasut_lubang2.py work/v3new/hf

REMOVE = [
    (8.45, 9.12),    # "okay" selepas "memang top"
    (12.30, 14.52),  # "aa, dia tak, apa ni" (tersangkut) → "lantai licin, dia melekat"
    (18.12, 18.60),  # "okay" selepas "tak jatuh"
    (23.32, 23.93),  # "okay" selepas "nak cuci"
]
SRC_END = 32.70
TAIL = 0.1

# Kepala kebanyakannya terpotong di atas frame, kasut di paras dada–pinggang → tajuk di ATAS (atas dada, tak tutup kasut).
POSITION = "top"

END = 23.97
HEADS = [
    dict(start=0.0, end=5.0, kicker="Kasut sneaker", title="Berlubang.",
         pills=[(2.0, "Dia berlubang"), (3.08, "Bahagian kain")]),
    dict(start=5.0, end=8.6, kicker="Tapak dia", title="Memang top.",
         pills=[(6.71, "Tapak basah"), (7.91, "Simen basah")]),
    dict(start=8.6, end=11.6, kicker="Lantai licin", title="Anti-slip.",
         pills=[(9.40, "Dia melekat"), (10.6, "Tak jatuh")]),
    dict(start=11.6, end=15.9, kicker="Span dalam", title="Boleh buka.",
         pills=[(12.7, "Span dia"), (14.11, "Buka · cuci")]),
    dict(start=15.9, end=20.64, kicker="Pakai dia", title="Lebih selesa.",
         pills=[(17.02, "Lebih selesa"), (18.48, "Udara lebih lancar")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py); 3 dari 9, padan dgn apa yg disebut
    dict(src="work/v3new/img/steps.jpg", start=7.91, end=9.31),   # dipakai atas tangga simen – "simen basah"
    dict(src="work/v3new/img/khaki.jpg", start=16.0, end=17.4),   # dipakai – "pakai kasut ni lebih selesa"
    dict(src="work/v3new/img/light.jpg", start=18.48, end=19.88), # cahaya tembus jaring – "pengaliran udara"
]
CTA = dict(start=20.64, text="Beli di beg kuning")
