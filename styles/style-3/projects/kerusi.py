# Kerusi lipat Super Tribe (Drive 1GEAYqztX4Ju4LKgDVIUENl2K_WyZvbU1) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/kerusi.py work/v1/hf

REMOVE = [
    (3.40, 4.28),    # "okay"
    (16.18, 16.72),  # "okay, aa"
    (25.40, 26.00),  # "okay"
    (28.32, 28.52),  # "aa"
    (30.55, 31.43),  # "okay"
    (38.55, 39.30),  # "okay"
]
SRC_END = 43.75
TAIL = 0.1
# Kerusi (kepala/headrest) & muka di separuh atas frame → tajuk & CTA di BAWAH.
POSITION = "bottom"

END = 35.24
HEADS = [
    dict(start=0.0, end=3.17, kicker="Duduk di rumah", title="Santai-santai.", pills=[(1.23, "Malam-malam")]),
    dict(start=3.17, end=5.28, kicker="Guna kerusi ni", title="Sangat selesa."),
    dict(start=5.28, end=11.72, kicker="Kerusi ni ada", title="Span.",
         pills=[(7.09, "Belakang"), (7.94, "Tempat duduk"), (9.08, "Tangan kanan · kiri"), (10.77, "Kepala")]),
    dict(start=11.72, end=16.68, kicker="Duduk lama", title="Tak terasa.", pills=[(14.13, "Sampai boleh terlena")]),
    dict(start=16.68, end=21.48, kicker="Lagi satu", title="Ada poket.",
         pills=[(18.22, "Letak telefon"), (19.63, "Cawan air")]),
    dict(start=21.48, end=25.51, kicker="Tak nak guna", title="Boleh lipat.",
         pills=[(23.65, "Senang"), (24.28, "Jimat ruang")]),
    dict(start=25.51, end=31.12, kicker="Bahagian kaki", title="Ada level.", pills=[(28.23, "Adjust ketinggian")]),
]
IMAGES = []
CTA = dict(start=31.12, text="Beli di beg kuning")
