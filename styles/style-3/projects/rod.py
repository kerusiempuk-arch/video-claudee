# Rod kimpalan / welding rod dalam bekas (Drive 1WCsGBS4aknH4Se36yNOpDD9_A8Y5mn-3) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/rod.py work/v1/hf

REMOVE = [
    (13.84, 14.03),  # "Okey?"
]
SRC_END = 16.35     # owner: potong terus selepas "beg kuning"
TAIL = 1.9

# Kepala di bahagian atas frame (y ~15–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 14.64
HEADS = [
    dict(start=0.0, end=2.55, kicker="Rod kimpalan", title="Welding Rod."),
    dict(start=2.55, end=4.22, kicker="Isi", big=[(2.62, "100")], sub="pieces semua."),  # "seratus pieces semua" (owner)
    dict(start=4.22, end=6.6, kicker="Tengok", title="Siap bekas.", pills=[(5.11, "Siap dalam bekas")]),
    dict(start=6.6, end=8.7, kicker="Lebih", title="Kemas.", pills=[(7.15, "Lebih tersusun")]),
    dict(start=8.7, end=11.3, kicker="Nak welding", title="Beli ini saja."),
    dict(start=11.3, end=12.36, kicker="Harga", title="Sangat murah."),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/p1.jpg", start=0.40, end=2.55),   # set kimpalan + rod
    dict(src="work/v1/img/p2.jpg", start=8.70, end=11.30),  # "nak welding ... semua" – pelbagai aktiviti kimpalan
]
CTA = dict(start=12.36, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 8.2 work/v1/cover.png --style 3 --title "Welding Rod." \
#   --kicker "100 pieces · Siap bekas" --pills "Lebih kemas,Lebih tersusun,Sangat murah" --pos bottom --y 760
