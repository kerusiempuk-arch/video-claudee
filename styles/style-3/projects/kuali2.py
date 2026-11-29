# Kuali tak melekat + penutup lutsinar (Drive 1M7I5Kn7zgMSQgSJDA-x9ihoHAsFyekto) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/kuali2.py work/v1/hf

REMOVE = [
    (6.95, 11.30),   # "okey, dia.. dia.. (tak jelas), okey"
    (16.38, 17.65),  # "okey"
    (19.38, 19.64),  # "okey"
]
SRC_END = 26.64
TAIL = 1.9

# Kepala di bahagian atas frame (y ~5–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 17.08
HEADS = [
    dict(start=0.0, end=2.2, kicker="Siap ada", title="Penutup sekali."),
    dict(start=2.2, end=5.78, kicker="Kuali ni", title="Tak melekat.", pills=[(3.69, "Pemegang selesa")]),
    dict(start=5.78, end=11.0, kicker="Kuali biasa", title="Cepat kemek.",
         pills=[(7.82, "Lama-lama jatuh · kemek"), (9.82, "Yang ni tak")]),
    dict(start=11.0, end=14.32, kicker="Penutup", title="Lutsinar.", pills=[(12.83, "Nampak dari luar")]),
]
IMAGES = []   # tiada gambar produk diberi
CTA = dict(start=14.32, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 0.8 work/v1/cover.png --style 3 --title "Kuali Tak Melekat." \
#   --kicker "Siap ada penutup" --pills "Pemegang selesa,Penutup lutsinar,Tak kemek" --pos bottom --y 600   # kuali di paras pinggang
