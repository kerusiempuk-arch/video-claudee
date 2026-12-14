# Kasut kanvas hitam slip-on (Drive 1hvsRtMe1rq-8NMKLV_lr1gzBNQK593Y4) — Style 3
# Bina: python3 -I styles/style-3/build.py work/kasut_kanvas/raw.mp4 styles/style-3/projects/kasut_kanvas.py work/kasut_kanvas/hf
# Produk sama pernah diedit: style-2 kasut.py, style-4 kasut.py, style-3 kasut.py (video lain).

REMOVE = [
    (7.10, 7.86),    # "aa" sebelum "pakai buat jalan-jalan"
    (19.12, 19.94),  # "okay" selepas "kaler hitam"
]
SRC_END = 21.9       # suara habis 21.47 ("…beg kuning ni"); fade-out 0.4 s klip akhir mesti jatuh atas senyap, bukan "kuning ni"
TAIL = 0.4           # senyap selepas 21.5 tak dipotong → klip akhir tamat 21.9, fade 21.5–21.9 (owner: "beg kuning sebut tak habis")

# Tiada muka; kasut di separuh atas/tengah frame hampir sepanjang video → tajuk di BAWAH (contoh kipas.py).
POSITION = "bottom"

END = 16.30
HEADS = [
    dict(start=0.0, end=2.97, kicker="Kasut ni", title="Simple."),                  # "Kasut, tengok simple sahaja kasut ni"
    dict(start=2.97, end=5.04, kicker="Tapak dia", title="Bercorak."),                  # "tapak dia, tengok corak dia"
    dict(start=5.04, end=10.72, kicker="Sangat sesuai", title="Ke mana saja.",
         pills=[(5.59, "Jalan-jalan"), (7.04, "Santai"), (8.0, "Pasar raya"), (8.96, "Jumpa kawan")]),
    dict(start=10.72, end=12.17, kicker="Agak sangat", title="Murah."),                  # "agak sangat murah"
    dict(start=12.17, end=13.75, kicker="Ada pelbagai", title="Warna."),                 # "ada pelbagai kaler"
]
IMAGES = [  # screenshot listing owner (crop-listing.py); kad ~1.4 s, tak bersambung; carta saiz dilangkau (saiz tak disebut)
    dict(src="work/kasut_kanvas/img/hero_c.jpg", start=1.6, end=2.97),      # "simple sahaja kasut ni" → 1/8 EVA (jalur Ship Today/bendera dipotong)
    dict(src="work/kasut_kanvas/img/hitam_pakai.jpg", start=7.04, end=8.44), # "santai-santai, pergi pasar raya" → 7/8 hitam dipakai
    dict(src="work/kasut_kanvas/img/warna.jpg", start=12.17, end=13.57),     # "ada pelbagai kaler" → 4/8 biru dipakai + hitam dipegang
]
CTA = dict(start=13.75, text="Beli di beg kuning")   # dalam "yang aku ni kaler hitam" — "berminat" 14.50 terlalu lewat (CTA < 2 s)
# Cover: python3 -I tools/cover/make_cover.py work/kasut_kanvas/raw.mp4 2.8 work/kasut_kanvas/cover.png --style 3 --title "Kasut Simple." \
#   --kicker "Sangat sesuai · Murah" --pills "Tapak bercorak,Jalan-jalan · Santai,Pelbagai warna" --pos bottom --y 1420
#   (t 2.8 paling tajam, dua-dua kasut penuh; --y 1420 supaya teks bawah hujung kasut)
