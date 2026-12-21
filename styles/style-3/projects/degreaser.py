# Engine degreaser (Drive 1HLf10cUMqIccnpocX4xQbFHxwjO_FYZU) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/degreaser.py work/v1/hf

REMOVE = [
    (2.38, 2.64),    # "aa" (selepas "berminyak")
    (6.18, 7.02),    # "okay, aa" (selepas "engine degreaser")
    (14.75, 15.06),  # "okay" (selepas "tak bersih")
    (15.98, 16.17),  # "aa" (sebelum "beli ni")
    (18.78, 19.62),  # "okay, aa" (selepas "berus lagi" — "lagi" habis 18.75)
    (20.82, 25.30),  # "okay, aa, tengok video aku seterusnya cara nak proses" — ulang, kekal ambilan kedua
]
SRC_END = 29.50
TAIL = 0.1

# Kepala di jalur tajuk atas (y ~0–25 %), botol dipegang paras dada → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 20.56
HEADS = [
    dict(start=0.0, end=3.27, kicker="Engine kereta", title="Berminyak.", pills=[(1.68, "Ini caranya")]),
    dict(start=3.27, end=9.16, kicker="Penyelesaian", title="Degreaser.",
         pills=[(6.40, "Berhabuk"), (7.15, "Melekat banyak")]),
    dict(start=9.16, end=12.03, kicker="Buka bonet", title="Tak bersih.", pills=[(10.52, "Nampak kotor")]),
    dict(start=12.03, end=14.99, kicker="Cuba benda ni", title="Beli ni.", pills=[(13.45, "Siap ada berus")]),
    dict(start=14.99, end=16.31, kicker="Lepas tu", title="Cuci engine."),
]
IMAGES = []  # tiada screenshot listing lagi
CTA = dict(start=16.31, text="Beli di beg kuning")   # mula pada "tengok video aku seterusnya" (dari "berminat" CTA cuma 1.4 s)

# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 26.3 work/v1/cover.png --style 3 --title "Degreaser." \
#   --kicker "Engine kereta · Cuci engine" --pills "Engine berminyak,Habuk melekat,Siap ada berus" --pos bottom --y 1180   # botol di dada, teks bawah tangan
