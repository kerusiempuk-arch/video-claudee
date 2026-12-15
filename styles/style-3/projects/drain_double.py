# Drain sinki double bowl (Drive 1uKEJKnXIX-Bevl_hFFBE4htkQ0V91j92) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1uK/raw.mp4 styles/style-3/projects/drain_double.py work/v1uK/hf

REMOVE = [
    (2.17, 2.40),    # jeda selepas "double bowl" (whisper: "aa")
    (26.98, 27.82),  # "okay, aa" selepas "buka dan cuci"
]
SRC_END = 32.62      # selepas "…klik beg kuning ni"
TAIL = 0.1

# Kepala di y ~15–35 % (dalam jalur tajuk) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 28.51
HEADS = [
    dict(start=0.0, end=4.07, kicker="Double bowl", title="Drain Sinki.",
         pills=[(2.22, "Anti bau"), (3.17, "Anti serangga")]),                 # "Drain sink double bowl, anti odour, anti serangga"
    dict(start=4.07, end=10.6, kicker="Dari luar", title="Tak masuk.",
         pills=[(4.12, "Bau"), (5.77, "Serangga"), (6.90, "Binatang berbisa")]),  # "bau … serangga ataupun binatang berbisa … tak masuk ke ruangan dapur"
    dict(start=10.6, end=15.8, kicker="Ikut singki", title="Boleh laras.",
         pills=[(11.66, "Nak panjang"), (12.45, "Nak pendek")]),              # "boleh laras, nak panjang, nak pendek, ikut … jarak singki"
    dict(start=15.8, end=21.9, kicker="Tabung", title="Warna jernih.",
         pills=[(19.68, "Nampak kelodak"), (20.28, "Nampak tersumbat")]),    # "tabung dia warna jernih … kelodak ke, tersumbat ke, kita boleh nampak"
    dict(start=21.9, end=24.3, kicker="Buka terus", title="Boleh cuci."),    # "kita boleh buka dan cuci"
    dict(start=24.3, end=25.76, kicker="Nak pasang", title="Senang."),       # "nak pasang pun senang"
]
IMAGES = [  # screenshot listing owner (crop: scripts/crop-listing.py). Dilangkau: 2/7 (jimat ruang 60 %, 3 lapis — tak disebut;
            # tabung dibuka ditunjuk sendiri), 3/7 kolaj spesifikasi, 4/7 sebelum/selepas "jimat ruang", 6/7 ukur saiz.
    dict(src="work/v1uK/img/p1c.jpg", start=2.2, end=3.6),    # "anti odour, anti serangga" → 1/7 hero, "• JIMAT RUANG" dipadam (tak disebut)
    dict(src="work/v1uK/img/p5c.jpg", start=6.9, end=8.3),    # "binatang berbisa … tak masuk" → 5/7 baris bawah: injap tutup, lipas tak masuk
    dict(src="work/v1uK/img/p7.jpg", start=12.45, end=13.85), # "nak pendek, ikut kesesuaian" → 7/7 Mudah dilaras
]
CTA = dict(start=25.76, text="Beli di beg kuning")   # dari "harga sangat berbaloi" → "berminat klik beg kuning ni"
# Cover: python3 -I tools/cover/make_cover.py work/v1uK/raw.mp4 32.1 work/v1uK/cover.png --style 3 --title "Drain Sinki." \
#   --kicker "Double bowl · Boleh laras" --pills "Anti bau,Anti serangga,Tabung jernih" --pos bottom --y 1580
#   (paip dipegang dada–pinggang, muka pandang kamera → teks di lantai bawah produk, frame paling tajam)
