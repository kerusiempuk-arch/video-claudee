# Scaffolding lipat dinding (Drive 1OwoZsFR63LC2AEjvk0dISRvut2SD2GmM) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v3/raw.mp4 styles/style-3/projects/scaffolding.py work/v3/hf

REMOVE = [
    (17.60, 23.00),  # take pertama "Ketinggian dia kita boleh menyelaraskan…" + gumam (ulang 23.0)
    (25.28, 26.06),  # "dia ada level dia" (mula semula → "Dia ada empat step"); mula 25.28 supaya "boleh adjust" tak terpotong (owner)
    (33.34, 34.66),  # "senang dia," (mula semula → "senang dia simpan")
]
SRC_END = 40.0
TAIL = 0.1
POSITION = "bottom"   # kepala di y 10–30 % → tajuk di bawah

END = 28.92
HEADS = [
    dict(start=0.0, end=3.44, kicker="Bukan saja", title="Untuk kerja."),
    dict(start=3.44, end=5.68, kicker="Ini", title="Scaffolding.", pills=[(4.59, "Atau staging")]),
    dict(start=5.68, end=11.24, kicker="Boleh juga", title="Simpan barang.",
         pills=[(8.06, "Musim banjir"), (9.45, "Banjir tiba-tiba")]),
    dict(start=11.24, end=14.44, kicker="Letak di atas", title="Lagi selamat.", pills=[(12.0, "Barang ke atas")]),
    dict(start=14.44, end=15.60, kicker="Dia", title="Sangat kuat."),
    dict(start=15.60, end=17.08, kicker="Ketinggian", title="Boleh laras."),
    dict(start=17.08, end=20.24, kicker="Ada", big=[(17.62, "4")], sub="step · nak tinggi, nak rendah."),
    dict(start=20.24, end=23.7, kicker="Dawai", title="Lebih stabil.", pills=[(22.2, "Ada penyangga")]),
    dict(start=23.7, end=24.95, kicker="Senang", title="Simpan · buka."),
]
IMAGES = [  # listing owner (crop-listing.py); kad pendek ~1.4 s, tidak bersambung
    dict(src="work/v3/img/p6.jpg", start=3.6, end=5.0),     # 6/9 hero "Foldable Working Platform" pada "scaffolding"
    dict(src="work/v3/img/p2.jpg", start=14.3, end=15.65),  # 2/9 "Max load 400KG" pada "sangat kuat"
    dict(src="work/v3/img/p9s.jpg", start=20.5, end=21.9),  # 9/9 tile "Steel wire rope" (dipotong segi empat) pada "dawai… stabil"
]
# CTA mula pada "senang dibuka" supaya butang >= 2 s (footage tamat terus selepas "beg kuning")
CTA = dict(start=24.95, text="Beli di beg kuning")
