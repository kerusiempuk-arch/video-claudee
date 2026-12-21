# Drain sinki double bowl #2 (Drive 1KkU-2LVS4xYzWe_Zg_AV2X68RP2U5grh) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1Kk/raw.mp4 styles/style-3/projects/drain_double2.py work/v1Kk/hf
# Produk sama dengan projects/drain_double.py (Style 3) & style-1 sink_double_bowl — video lain (ID lain).

REMOVE = [
    (4.85, 5.45),    # "okey" selepas "dua sink"
    (24.35, 24.95),  # "okey" sebelum "lagi spesialnya"
]
SRC_END = 44.75      # selepas "…dapatkan di beg kuning ni" (suara habis ~44.24)
TAIL = 0.5           # owner: "beg kuning terputus" — fade-out audio 0.4 s di segmen akhir makan "kuning"; hujung dibiar sampai 44.75 supaya fade lepas perkataan

# Kepala di atas/tengah-atas frame (dalam jalur tajuk), produk di tengah-bawah → tajuk, CTA & gradien di BAWAH (macam drain_double).
POSITION = "bottom"

END = 36.40
HEADS = [
    dict(start=0.0, end=3.95, kicker="Sinki rumah", title="Dua sinki.",
         pills=[(2.14, "Double bowl")]),                                       # "ini sinki rumah aku, double bowl, dua sink"
    dict(start=3.95, end=9.95, kicker="Dah beli", title="Drain baru.",
         pills=[(4.58, "Sinki custom sendiri")]),                              # "custom sendiri … ini aku dah beli baru"
    dict(start=9.95, end=20.35, kicker="Spesialnya", title="Flexible.",
         pills=[(13.65, "Pendekkan"), (16.44, "Panjangkan"), (19.0, "Ikut jarak sinki")]),
    dict(start=20.35, end=26.4, kicker="Lagi spesial", title="Ada valve.",
         pills=[(23.70, "One way")]),                                           # "dia ada valve dia, one way, kat sini pun dia ada"
    dict(start=26.4, end=31.25, kicker="Tabung", title="Warna cerah.",
         pills=[(28.14, "Nampak tersumbat"), (29.51, "Nampak kelodak")]),     # "tersumbat ke, ada kelodak ke, kita boleh nampak"
    dict(start=31.25, end=33.0, kicker="Berkualiti", title="Sangat murah."),  # "agak sangat murah, barang sangat berkualiti"
]
IMAGES = [  # produk/drain_sink_double_bowl/crop (listing owner)
    dict(src="work/v1Kk/img/selepas_c.jpg", start=8.0, end=9.4),   # "ini aku dah beli baru" → selepas dipasang (jalur "lebih kemas & jimat ruang" dipotong — tak disebut)
    dict(src="work/v1Kk/img/laras.jpg", start=17.0, end=18.4),     # "ikut kesesuaian" → Mudah dilaras
    dict(src="work/v1Kk/img/injap_c.jpg", start=22.8, end=24.2),   # "valve dia, one way" → injap tutup automatik (tajuk "INJAP ANTI-BAU" dipotong — anti-bau tak disebut)
]
CTA = dict(start=33.0, text="Beli di beg kuning")   # dari "sangat berkualiti" → "berminat dapatkan di beg kuning" (CTA >= 2 s)
# Cover: python3 -I tools/cover/make_cover.py work/v1Kk/raw.mp4 43.4 work/v1Kk/cover.png --style 3 --title "Drain Sinki." \
#   --kicker "Double bowl · Flexible" --pills "Ada valve,Tabung cerah,Sangat murah" --pos bottom --y 1580
#   (muka pandang kamera, drain dipegang dada–pinggang → teks di lantai bawah produk)
