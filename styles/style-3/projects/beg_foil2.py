# Beg Aluminium Foil (Drive 1pnbVfgIIalQmQ4MsFnfWBtJmYSRrKORA) — Style 3 (produk sama pernah: style-3 beg_foil.py, style-1 beg_foil*.py)
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/beg_foil2.py work/v1/hf

REMOVE = [
    (1.66, 2.44),    # "okey, aa" selepas "Beg Aluminium Foil"
    (9.40, 10.40),   # "okey" selepas "pelbagai saiz"
    (20.15, 21.88),  # "okey" selepas "lebih bersih"
]
SRC_END = 23.40      # tamat terus selepas "berminat, klik beg ini"
TAIL = 0.1

# Kepala di atas frame (y ~8–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 18.71
HEADS = [
    dict(start=0.0, end=3.91, kicker="Aluminium", title="Beg Foil.",
         pills=[(1.71, "Simpan dalam peti sejuk")]),
    dict(start=3.91, end=6.70, kicker="Boleh simpan", title="Semua jenis.",
         pills=[(3.91, "Sayur"), (5.15, "Lauk-pauk")]),
    dict(start=6.70, end=9.40, kicker="Ada", title="Pelbagai saiz."),
    dict(start=9.40, end=14.30, kicker="Senang", title="Asingkan.",
         pills=[(10.65, "Setiap sayur · setiap lauk"), (12.80, "Ikut bag berlainan")]),
    dict(start=14.30, end=16.44, kicker="Makanan", title="Lebih selamat."),
]
IMAGES = []   # tiada screenshot listing dihantar (beg foil kosong, lain dari listing beg_foil lama yang bercorak)
CTA = dict(start=16.44, text="Beli di beg kuning")   # mula pada "lebih bersih" supaya CTA >= 2 s
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 0.4 work/v1/cover.png --style 3 --title "Beg Foil." \
#   --kicker "Aluminium · Peti sejuk" --pills "Sayur · Lauk-pauk,Pelbagai saiz,Lebih bersih" --pos bottom --y 600
