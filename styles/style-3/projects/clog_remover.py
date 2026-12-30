# Clog remover / spring pembuka saluran tersumbat guna drill (Drive 1QGpr912hPrkHaXZV-bDVJQbJ_mdmfzIj) — Style 3
# RAW = work/clog_remover/np.mp4 (3 plat kereta di latar dikaburkan: biru, perak, putih)
# Plat (guna np.mp4 sebagai RAW): python3 styles/style-3/scripts/blur-plate-track.py work/clog_remover/raw.mp4 work/clog_remover/np.mp4 \
#   --ref 14.0 --from 8.6 --to 27.0 --search 400,1360 --car 270,605,175,150:343,676:96,54 --car 112,622,64,130:116,725:76,48 \
#   --follow 1093,801:110,72:10.4-15.95 --point 2:8.6,-15,762 --point 2:8.7,42,783 --point 2:8.8,97,802 --point 2:8.9,138,815 \
#   --point 2:9.0,177,828 --point 2:9.1,210,841 --hold 26.8 --check work/clog_remover/semak.png
# Cover: make_cover.py work/clog_remover/np.mp4 15.1 … --style 3 --title "Clog Remover." --kicker "Buang sumbat · Senang" --pills "Saluran air rumah,Sambung pada drill,Tak payah upah tukang" --pos bottom --y 1430
POSITION = "bottom"   # muka di y 5–25 % sepanjang video → tajuk di bawah
REMOVE = [
    (0.00, 8.20),     # demo tak jadi ("tercabut pula") + "terus kerja" + "haa" — buka terus "Ini adalah clog remover"
    (10.10, 10.62),   # "okay"
    (17.48, 18.10),   # "okay, haa"
    (21.86, 22.72),   # "okay"
    (25.25, 25.37),   # nafas; "tu…kang" habis di 25.21 (whisper baca "-kang" sebagai "okay")
]
SRC_END = 27.32       # 'kuning ni' habis 26.86; ruang 0.4 s supaya tak terputus (gambar ditahan dari 26.80, --hold)
TAIL = 0.5
END = 15.84
HEADS = [
    dict(start=0.0, end=1.95, kicker="Kenalkan", title="Clog Remover."),
    dict(start=1.95, end=7.2, kicker="Fungsi dia", title="Buang sumbat.",
         pills=[(3.7, "Mana-mana yang tersumbat"), (5.55, "Saluran air rumah")]),
    dict(start=7.2, end=10.95, kicker="Sangat senang", title="Sambung.",
         pills=[(9.05, "Pada drill"), (9.5, "Cordless pun boleh")]),
    dict(start=10.95, end=13.0, kicker="Buat sendiri", title="Terus boleh buat.",
         pills=[(11.6, "Tak payah upah tukang")]),
]
IMAGES = []           # tiada gambar listing setakat ni
CTA = dict(start=13.0, text="Beli di beg kuning")   # sebelum "berminat" supaya CTA >= 2 s
