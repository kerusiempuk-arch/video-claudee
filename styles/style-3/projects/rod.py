# Rod kimpalan / welding rod dalam bekas (Drive 1WCsGBS4aknH4Se36yNOpDD9_A8Y5mn-3) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/rod.py work/v1/hf

REMOVE = [
    (13.84, 14.03),  # "Okey?"
]
SRC_END = 17.0
TAIL = 1.9

# Kepala di bahagian atas frame (y ~15–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 15.29
HEADS = [
    dict(start=0.0, end=4.22, kicker="Rod kimpalan", title="Welding Rod."),
    dict(start=4.22, end=6.6, kicker="Tengok", title="Siap bekas.", pills=[(5.11, "Siap dalam bekas")]),
    dict(start=6.6, end=8.7, kicker="Lebih", title="Kemas.", pills=[(7.15, "Lebih tersusun")]),
    dict(start=8.7, end=11.3, kicker="Nak welding", title="Beli ini saja."),
    dict(start=11.3, end=12.6, kicker="Harga", title="Sangat murah."),
]
IMAGES = []   # tiada gambar produk diberi
CTA = dict(start=12.6, text="Beli di beg kuning")
