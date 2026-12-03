# Kasut berlubang (Drive 1CbviFRb5FaUkVjYog8BspuvTa-iNi87C) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/kasut_lubang.py work/v1/hf

REMOVE = [
    (0.0, 8.55),     # sembang setup ("sini dulu", "dekat-dekat biar nampak", "baiklah", "ya")
    (12.98, 14.78),  # "tengok dia punya" (ulangan pertama)
    (22.58, 23.95),  # "okey" x2
    (31.20, 32.20),  # bunyi kecil selepas "tapak"
    (34.32, 34.85),  # "okey"
    (37.58, 38.45),  # "okey"
]
SRC_END = 44.75
TAIL = 0.1

# Kepala di bahagian atas frame (y ~5–25 %), kasut di paras pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 27.61
HEADS = [
    dict(start=0.0, end=4.9, kicker="Kasut ni", title="Istimewa.",
         pills=[(0.8, "Sangat istimewa"), (3.3, "Pakai tak panas")]),
    dict(start=4.9, end=10.9, kicker="Cover dia", title="Berlubang.",
         pills=[(6.9, "Lubang-lubang"), (8.2, "Udara lebih lancar")]),
    dict(start=10.9, end=14.2, kicker="Rasa dia", title="Selesa.", pills=[(13.1, "Sangat selesa")]),
    dict(start=14.2, end=17.75, kicker="Kalau kotor", title="Boleh buka.",
         pills=[(15.2, "Tapak dalam"), (16.6, "Terus cuci")]),
    dict(start=17.75, end=22.2, kicker="Tapak dia", title="Anti-slip.",
         pills=[(18.9, "Tak licin"), (19.9, "Simen basah · OK")]),
    dict(start=22.2, end=24.6, kicker="Harga dia", title="Sangat murah."),
]
IMAGES = [  # screenshot listing owner (crop-listing.py)
    dict(src="work/v1/img/hero.jpg", start=0.8, end=4.9),     # EVA – kasut ni istimewa
    dict(src="work/v1/img/grey.jpg", start=7.7, end=10.9),    # jaring berlubang – pengudaraan
    dict(src="work/v1/img/khaki.jpg", start=12.9, end=14.2),  # sangat selesa
    dict(src="work/v1/img/steps.jpg", start=19.8, end=22.2),  # jalan atas simen – tak licin
    dict(src="work/v1/img/black.jpg", start=22.2, end=24.6),  # harga murah
]
CTA = dict(start=24.6, text="Beli di beg kuning")
