# Kasut kanvas hitam slip-on (Drive 1hvsRtMe1rq-8NMKLV_lr1gzBNQK593Y4) — Style 3
# Bina: python3 -I styles/style-3/build.py work/kasut_kanvas/raw.mp4 styles/style-3/projects/kasut_kanvas.py work/kasut_kanvas/hf
# Produk sama pernah diedit: style-2 kasut.py, style-4 kasut.py, style-3 kasut.py (video lain).

REMOVE = [
    (7.10, 7.86),    # "aa" sebelum "pakai buat jalan-jalan"
    (19.12, 19.94),  # "okay" selepas "kaler hitam"
]
SRC_END = 21.65      # selepas "…klik beg kuning ni" (suara habis ~21.47)
TAIL = 0.1

# Tiada muka; kasut di separuh atas/tengah frame hampir sepanjang video → tajuk di BAWAH (contoh kipas.py).
POSITION = "bottom"

END = 15.94
HEADS = [
    dict(start=0.0, end=2.97, kicker="Kasut ni", title="Simple."),                  # "Kasut, tengok simple sahaja kasut ni"
    dict(start=2.97, end=5.04, kicker="Tapak dia", title="Bercorak."),                  # "tapak dia, tengok corak dia"
    dict(start=5.04, end=10.72, kicker="Sangat sesuai", title="Ke mana saja.",
         pills=[(5.59, "Jalan-jalan"), (7.04, "Santai"), (8.0, "Pasar raya"), (8.96, "Jumpa kawan")]),
    dict(start=10.72, end=12.17, kicker="Agak sangat", title="Murah."),                  # "agak sangat murah"
    dict(start=12.17, end=13.75, kicker="Ada pelbagai", title="Warna."),                 # "ada pelbagai kaler"
]
IMAGES = []   # tiada screenshot listing lagi
CTA = dict(start=13.75, text="Beli di beg kuning")   # dalam "yang aku ni kaler hitam" — "berminat" 14.50 terlalu lewat (CTA < 2 s)
