# Kasut berlubang v2 (Drive 1DjSrn7S1TIvkovTpt38NEXmXAcI1EmKH) — Style 3 (produk sama dgn projects/kasut_lubang.py)
# Bina: python3 -I styles/style-3/build.py work/v3new/raw.mp4 styles/style-3/projects/kasut_lubang2.py work/v3new/hf

REMOVE = [
    (1.08, 1.62),    # "aa" selepas "Kasut senikah"
    (8.45, 9.12),    # "okay" selepas "memang top"
    (12.30, 14.52),  # "aa, dia tak, apa ni" (tersangkut) → "lantai licin, dia melekat"
    (18.12, 18.60),  # "okay" selepas "tak jatuh"
    (23.32, 23.93),  # "okay" selepas "nak cuci"
]
SRC_END = 32.70
TAIL = 0.1

# Kepala kebanyakannya terpotong di atas frame, kasut di paras dada–pinggang → tajuk di ATAS (atas dada, tak tutup kasut).
POSITION = "top"

END = 23.43
HEADS = [
    dict(start=0.0, end=4.8, kicker="Kasut ni", title="Berlubang.",
         pills=[(1.0, "Dia berlubang"), (2.6, "Bahagian kain")]),
    dict(start=4.8, end=8.0, kicker="Tapak dia", title="Memang top.",
         pills=[(6.2, "Tapak basah"), (7.45, "Simen basah")]),
    dict(start=8.0, end=11.2, kicker="Lantai licin", title="Anti-slip.",
         pills=[(9.09, "Dia melekat"), (10.0, "Tak jatuh")]),
    dict(start=11.2, end=15.5, kicker="Span dalam", title="Boleh buka.",
         pills=[(12.25, "Span dia"), (13.72, "Buka · cuci")]),
    dict(start=15.5, end=20.2, kicker="Pakai dia", title="Lebih selesa.",
         pills=[(16.5, "Lebih selesa"), (17.95, "Udara lebih lancar")]),
]
IMAGES = []  # tiada screenshot listing lagi (tanya owner)
CTA = dict(start=20.2, text="Beli di beg kuning")
