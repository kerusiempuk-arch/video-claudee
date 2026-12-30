# Stokin pelbagai warna (Drive 1CpXJAvztkYOykCQd8lCwRPJswVIUiuNI) — Style 3
# Plat 2 kereta latar dikaburkan dulu:
#   .venv-style1/bin/python -I styles/style-3/scripts/blur-plate-multi.py work/stokin/raw.mp4 work/stokin/raw_blur.mp4 --area 0,850,560,450 \
#     --plate "2.167:84,1108,64,32:0.5-1.76,1.98-2.83,10.7-11.06,14.42-15.46" --plate "0.667:82,1108,64,34:0-1.21" \
#     --edge "11.066,30,1057;11.133,24,1053;11.233,18,1045;11.333,10,1036;11.433,8,1030;11.533,8,1027;11.633,8,1020;11.716,6,1015" \
#     --edge "14.216,6,990;14.266,8,992;14.333,18,985;14.416,26,980" \
#     --edge "15.466,50,1068;15.483,48,1070;15.533,38,1076;15.583,14,1085;15.633,6,1092" --check work/stokin/semak.jpg
# Gambar: assets/products/stokin/crop → work/stokin/img. Produk sama: style-1 stokin.py (video lain).
# Bina: python3 -I styles/style-3/build.py work/stokin/raw_blur.mp4 styles/style-3/projects/stokin.py work/stokin/hf

REMOVE = [
    (1.97, 2.36),    # "aa" sebelum "stokin"
    (7.95, 9.24),    # "aa" selepas "beli baru"
    (13.20, 13.67),  # "okay" sebelum "macam-macam" (12.96–13.10 = "-tai" dari "santai", simpan)
]
SRC_END = 18.50      # selepas "…klik beg kuning" — sebelum orang pusing keluar frame
TAIL = 0.3

# Kepala di atas frame (y ~5–20 %), stokin di paras pinggang → tajuk di BAWAH.
POSITION = "bottom"
HEAD_Y = 1390        # lebih rendah dari biasa (1240) supaya tajuk putih tak tenggelam atas stokin putih

END = 15.75
HEADS = [
    dict(start=0.0, end=1.6, kicker="Stokin", title="Lelong."),                 # "lelong, lelong, lelong"
    dict(start=1.6, end=3.05, kicker="Harga dia", title="Tak masuk akal."),     # "stokin, harga tak masuk akal"
    dict(start=3.05, end=7.05, kicker="Kos nak basuh", title="Lagi tinggi.",
         pills=[(5.35, "Berbanding beli baru")]),
    dict(start=7.05, end=12.05, kicker="Boleh pakai", title="Macam-macam.",
         pills=[(8.32, "Anak sekolah"), (9.26, "Jalan-jalan"), (10.24, "Santai")]),
    dict(start=12.05, end=13.62, kicker="Tak nak basuh?", title="Buang saja."),
]
IMAGES = [  # gambar listing owner (assets/products/stokin/crop di main); teks yang tak disebut dipotong
    dict(src="work/stokin/img/warna.jpg", start=1.72, end=3.05),          # "stokin, harga tak masuk akal" → 6 warna
    dict(src="work/stokin/img/hitam_pakai.jpg", start=8.0, end=9.3),      # "untuk anak sekolah" → hitam dipakai
    dict(src="work/stokin/img/putih_santai.jpg", start=10.1, end=11.45),  # "santai" → putih dipakai, cawan kopi
]
CTA = dict(start=13.62, y=1420, text="Beli di beg kuning")   # mula pada "beli baru" — "berminat" 14.5 terlalu lewat (CTA < 2 s)
# Cover: python3 -I tools/cover/make_cover.py work/stokin/raw_blur.mp4 15.2 work/stokin/cover.png --style 3 --title "Stokin." \
#   --kicker "Harga tak masuk akal" --pills "Anak sekolah,Jalan-jalan,Santai" --pos bottom --y 1480   (teks bawah stokin)
