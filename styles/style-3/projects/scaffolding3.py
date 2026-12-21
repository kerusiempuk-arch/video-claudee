# Scaffolding / staging lipat — video ketiga (Drive 1lvF9PeQl7WzhZ7hS4wsumGU78mfxdFdg) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/scaffolding3.py work/v1/hf

REMOVE = [
    (4.22, 4.50),    # "aa" selepas "staging"
    (5.88, 6.75),    # "Okay" selepas "rumah aku"
    (9.40, 10.17),   # "Haa ni" sebelum "special dia"
    (13.64, 14.18),  # "aa" sebelum "nak buka"
    (16.96, 17.12),  # "aa" selepas "ringan sahaja"
    (18.08, 18.53),  # "aa" selepas "aku angkat"
    (27.80, 28.09),  # "aa" sebelum "dia ada lubang-lubang"
    (30.70, 31.23),  # "aa, ini" → "Dia ada besi dawai"
    (32.33, 33.21),  # "Okay" selepas "besi dawai"
    (34.80, 36.50),  # "aa, ni, barang ni, aa, ni" → "untuk menstabilkan, dia ada penyangga"
]
SRC_END = 39.60
TAIL = 0.1
POSITION = "bottom"   # kepala di y ~5–30 % → tajuk di bawah

END = 28.45
HEADS = [
    dict(start=0.0, end=4.88, kicker="Untuk cat rumah", title="Scaffolding.", pills=[(2.45, "Atau staging")]),
    dict(start=4.88, end=7.68, kicker="Memang sangat", title="Memudahkan.", pills=[(6.68, "Sangat membantu")]),
    dict(start=7.68, end=11.76, kicker="Special dia", title="Boleh lipat.",
         pills=[(9.48, "Senang kemas"), (10.44, "Senang buka")]),
    dict(start=11.76, end=15.08, kicker="Dia", title="Ringan.", pills=[(12.75, "Senang angkat")]),
    dict(start=15.08, end=17.52, kicker="Ke mana-mana", title="Senang dibawa."),
    dict(start=17.52, end=20.92, kicker="Kaki dia", title="Boleh laras.", pills=[(19.68, "Ikut ketinggian")]),
    dict(start=20.92, end=23.37, kicker="Ketinggian", title="Ada level.", pills=[(21.26, "Ada lubang-lubang")]),
    dict(start=23.37, end=26.10, kicker="Ada besi dawai", title="Lebih stabil."),
]
IMAGES = []   # tiada gambar listing lagi — tanya owner
# CTA pada "dia ada penyangga" (dari "berminat" < 2 s, video tamat terus selepas "beg kuning") → 2.35 s
CTA = dict(start=26.10, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 39.3 work/v1/cover.png --style 3 --title "Scaffolding." \
#   --kicker "Ringan · Boleh lipat" --pills "Boleh laras,Senang dibawa,Lebih stabil" --pos bottom --y 1380
