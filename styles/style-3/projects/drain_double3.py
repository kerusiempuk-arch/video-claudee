# Drain sinki double bowl #3 (Drive 11rBWzJ0gnsFQTAEEcmKkNaHBDIHcicZD) — Style 3
# Bina: python3 -I styles/style-3/build.py work/new/raw.mp4 styles/style-3/projects/drain_double3.py work/new/hf
# Produk sama dengan projects/drain_double.py — video lain (ID lain).

REMOVE = [
    (1.66, 2.42),    # "okay" selepas "drain sink"
    (14.50, 15.45),  # "okay" sebelum "bahagian ini"
    (23.60, 25.08),  # "aa ni" sebelum "ini dia ada…"
]
# "ada valve" x3 DIKEKALKAN: dia tunjuk 3 tempat berlainan (sambungan paip, mangkuk 1, mangkuk 2), bukan gagap.
SRC_END = 40.55      # selepas "…dapatkan di beg kuning ni" (suara habis ~40.2)
TAIL = 0.35          # fade-out 0.4 s jatuh selepas "kuning ni", bukan atasnya

# Kepala di y ~15–30 % (dalam jalur tajuk) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 33.56
HEADS = [
    dict(start=0.0, end=2.25, kicker="Untuk double", title="Drain Sinki."),
    dict(start=2.25, end=6.6, kicker="Rumah aku", title="Sinki double.", pills=[(5.3, "Sesuai pakai ni")]),
    dict(start=6.6, end=12.45, kicker="Ikut sinki", title="Boleh laras.",
         pills=[(8.06, "Nak panjang"), (8.85, "Nak pendek"), (10.7, "Ikut jarak lubang")]),
    dict(start=12.45, end=16.0, kicker="Bahagian ni", title="Anti bau.", pills=[(14.3, "Anti serangga")]),
    dict(start=16.0, end=19.97, kicker="Dari luar", title="Tak masuk.",
         pills=[(16.9, "Serangga"), (18.25, "Binatang berbisa")]),
    dict(start=19.97, end=23.85, kicker="Ini dia", title="Ada filter.", pills=[(21.6, "Ada valve")]),
    dict(start=23.85, end=30.2, kicker="Tabung", title="Warna jernih.",
         pills=[(26.25, "Nampak kelodak"), (27.7, "Nampak tersumbat")]),
    dict(start=30.2, end=31.5, kicker="Nak cuci", title="Senang."),
]
IMAGES = [  # produk/drain_sink_double_bowl/crop (listing owner)
    dict(src="work/new/img/selepas_c.jpg", start=3.3, end=4.7),   # "sinki double" → dipasang (jalur "lebih kemas & jimat ruang" dipotong — tak disebut)
    dict(src="work/new/img/laras.jpg", start=9.75, end=11.15),    # "ikut kesesuaian" → Mudah dilaras
    dict(src="work/new/img/injap.jpg", start=18.25, end=19.65),   # "binatang berbisa tak masuk" → injap anti-bau, lipas tak lepas
]
CTA = dict(start=31.5, text="Beli di beg kuning")   # "berminat, dapatkan di beg kuning ni"
# Cover: python3 -I tools/cover/make_cover.py work/new/raw.mp4 39.7 work/new/cover.png --style 3 --title "Drain Sinki." \
#   --kicker "Double bowl · Boleh laras" --pills "Anti bau,Anti serangga,Tabung jernih" --pos bottom --y 1330
#   (drain dipegang paras pinggang, dua mangkuk nampak penuh → teks di bawah produk)
