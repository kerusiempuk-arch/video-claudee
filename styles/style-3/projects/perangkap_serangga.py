# Pelekat serangga kuning (yellow sticky trap) untuk pokok (Drive 1aO2wDQE4_obUVw-onnjFpKRbe0VNOsyY) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/perangkap_serangga.py work/v1/hf

REMOVE = [
    (0.00, 0.28),    # "Ah"
    (4.56, 7.10),    # "Haa, ini, ini perlekak," (ulang) -> simpan "ini perlekak serangga"
    (8.60, 8.90),    # "Haa"
    (12.84, 13.16),  # "Haa"
    (16.82, 17.17),  # "di/jadi" (gagap)
    (18.60, 18.91),  # "ah"
    (22.84, 23.33),  # "Haa"
    (24.52, 24.84),  # "Haa"
    (26.30, 27.66),  # "kita boleh, okay" (ulang)
    (30.88, 31.78),  # "Okay, haa"
]
SRC_END = 38.40
TAIL = 0.1

# Kepala di bahagian atas frame (y ~0–25 %) -> tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 29.05
HEADS = [
    dict(start=0.0, end=4.30, kicker="Untuk pokok", title="Semua jenis.",
         pills=[(0.30, "Pokok bunga"), (1.24, "Pokok sayur"), (2.76, "Pokok buah")]),
    dict(start=4.30, end=9.52, kicker="Perangkap", title="Pelekat serangga.",
         pills=[(6.17, "Ganggu pokok"), (7.73, "Daun · buah")]),
    dict(start=9.52, end=13.08, kicker="Cara guna", title="Gantung.", pills=[(11.40, "Dahan · ranting")]),
    dict(start=13.08, end=19.08, kicker="Serangga", title="Terus melekat.",
         pills=[(14.49, "Yang mengganggu"), (15.91, "Makan daun"), (16.83, "Makan buah")]),
    dict(start=19.08, end=23.60, kicker="Siap ada", title="Tali.",
         pills=[(20.48, "Tarik satu-satu"), (22.00, "Lubang siap ada")]),
    dict(start=23.60, end=25.98, kicker="Hasilnya", title="Sangat berkesan.", pills=[(24.60, "Cicak pun melekat")]),
]
IMAGES = []   # tiada screenshot listing lagi
CTA = dict(start=25.98, text="Beli di beg kuning")   # mula pada "agak sangat murah" supaya CTA >= 3 s
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 37.0 work/v1/cover.png --style 3 --title "Pelekat Kuning." \
#   --kicker "Perangkap serangga · Berkesan" --pills "Untuk pokok,Siap ada tali,Cicak pun melekat" --pos bottom --y 560   # kepala atas, pelekat di dada/pinggang
