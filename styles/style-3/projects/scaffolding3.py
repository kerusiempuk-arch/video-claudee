# Scaffolding / staging lipat — video ketiga (Drive 1Gev0NtcdcT0TV5mQnXU1AAhcSNl0m9QR) — Style 3
# Bina: python3 -I styles/style-3/build.py work/scaffolding3/raw.mp4 styles/style-3/projects/scaffolding3.py work/scaffolding3/hf

REMOVE = [
    (0.0, 0.82),     # bunyi sebelum "Scaffolding"
    (3.06, 3.52),    # "okay" selepas "staging"
    (8.30, 9.89),    # "Okay, aa, nak buat kerja" (diulang penuh selepas ini)
    (12.60, 13.02),  # "aa" selepas "contohnya" (tamat 13.02 supaya "nak" tak terpotong)
    (17.90, 18.63),  # "Okay, aa"
    (19.60, 20.29),  # "boleh nak," (mula semula → "boleh nak adjust")
    (24.86, 25.21),  # "aa" sebelum "tengok senang"
]
SRC_END = 33.02      # sebelum kamera zoom / orang berpaling
TAIL = 0.1
POSITION = "bottom"  # muka di y ~17–35 % → tajuk di bawah

END = 26.24
HEADS = [
    dict(start=0.0, end=2.42, kicker="Ini", title="Scaffolding.", pills=[(1.0, "Atau staging")]),
    dict(start=2.42, end=6.66, kicker="Foldable", title="Boleh lipat.", pills=[(4.31, "Senang simpan · kemas")]),
    dict(start=6.66, end=9.2, kicker="Nak buat kerja", title="Tempat tinggi."),
    dict(start=9.2, end=13.3, kicker="Contohnya", title="Sangat sesuai.",
         pills=[(9.45, "Ikat batu-bata"), (10.85, "Pasang zink"), (11.85, "Mengecat")]),
    dict(start=13.3, end=17.7, kicker="Ketinggian", title="Boleh adjust.",
         pills=[(15.1, "Nak tinggi · rendah"), (16.25, "Ada level")]),
    dict(start=17.7, end=21.3, kicker="Dia", title="Ringan.",
         pills=[(18.7, "Senang angkat"), (19.9, "Bawa ke mana-mana")]),
    dict(start=21.3, end=23.1, kicker="Sekiranya", title="Dah siap."),
]
IMAGES = [  # gambar listing owner, disimpan dalam repo (assets/products/scaffolding/README.md)
    dict(src="assets/products/scaffolding/p5.jpg", start=3.5, end=4.9),     # cara lipat pada "boleh lipat"
    dict(src="assets/products/scaffolding/p4t.jpg", start=11.85, end=13.25), # cat dinding pada "mengecat"
    dict(src="assets/products/scaffolding/p7.jpg", start=16.2, end=17.6),   # 4 aras pada "dia ada level dia"
]
# CTA pada "nak simpan, boleh lipat" → ~3 s ("berminat, klik beg kuning" sahaja < 2 s)
CTA = dict(start=23.1, text="Beli di beg kuning")
# Selepas build.py: bash styles/style-3/scripts/boost-start.sh work/scaffolding3 1.00 0.86 0.98 0.8   ("S" pada "Scaffolding" tenggelam oleh denoise)
# Cover: python3 -I tools/cover/make_cover.py work/scaffolding3/raw.mp4 32.8 work/scaffolding3/cover.png --style 3 --title "Scaffolding." \
#   --kicker "Ringan · Boleh lipat" --pills "Boleh adjust,Senang angkat,Senang simpan" --pos bottom --y 1400
