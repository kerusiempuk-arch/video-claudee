# Seluar trek anak sekolah (Drive 1GPAP3qhRclaceLMWS800V8z2VrhFqBnY) — Style 3
# Bina: python3 -I styles/style-3/build.py work/seluar_trek/raw.mp4 styles/style-3/projects/seluar_trek.py work/seluar_trek/hf

REMOVE = [
    (0.00, 0.60),    # "haa"
    (8.42, 9.34),    # "okay" (selepas "ke sekolah")
    (17.10, 18.86),  # "okay" + "aa" (selepas "tak jatuh")
    (24.10, 24.90),  # "okay" (selepas "sangat kuat")
    (26.36, 27.80),  # "okay" + "aa" (sebelum "kain tebal")
]
SRC_END = 33.05      # terus selepas "beg kuning ni"
TAIL = 0.1

# Kepala di bahagian atas frame → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 24.03
HEADS = [
    dict(start=0.0, end=4.26, kicker="Seluar trek", title="Musim sekolah.", pills=[(1.08, "Tak lama lagi")]),
    dict(start=4.26, end=7.34, kicker="Beli untuk anak", title="Seluar trek.", pills=[(5.70, "Pakai ke sekolah")]),
    dict(start=7.34, end=10.14, kicker="Belah kanan", title="Poket berzip.", pills=[(8.32, "Ada poket")]),
    dict(start=10.14, end=13.84, kicker="Letak duit", title="Tak jatuh.",
         pills=[(11.10, "Duit syiling"), (12.10, "Duit seringgit")]),
    dict(start=13.84, end=16.52, kicker="Kanan · kiri", title="Dua-dua ada.", pills=[(14.90, "Kiri pun ada poket")]),
    dict(start=16.52, end=19.24, kicker="Getah dia", title="Sangat kuat.", pills=[(17.80, "Masih ada tali")]),
    dict(start=19.24, end=21.16, kicker="Kain dia", title="Tebal."),
]
IMAGES = []  # tiada gambar listing dihantar
CTA = dict(start=21.16, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/seluar_trek/raw.mp4 7.1 work/seluar_trek/cover.png --style 3 --title "Seluar Trek." \
#   --kicker "Untuk anak sekolah" --pills "Poket berzip,Getah kuat,Kain tebal" --pos bottom --y 1380
