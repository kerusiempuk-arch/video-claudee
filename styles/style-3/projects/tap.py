# Set tap / drat M6–M12 (Drive 1reAPMDcgSXuzKfqkLtB4eIJgNkIxbAJn) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw_blur.mp4 styles/style-3/projects/tap.py work/v1/hf

REMOVE = [
    (0.0, 5.74),     # ambil pertama "tengok, size daripada M6 sampai M12" (diulang 20.5 s)
    (16.24, 16.44),  # "aa"
    (19.68, 20.48),  # "okey"
]
SRC_END = 33.27
TAIL = 1.9

# Kepala di bahagian atas frame → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 23.72
HEADS = [
    dict(start=0.0, end=5.9, kicker="Guna untuk", title="Buat thread.",
         pills=[(2.6, "Buka nat"), (3.95, "Skru patah dalam lubang")]),
    dict(start=5.9, end=12.0, kicker="Masalah", title="Skru loose.",
         pills=[(8.3, "Thread dah loose"), (10.43, "Boleh buat balik")]),
    dict(start=12.0, end=15.6, kicker="Saiz · dari", big=[(14.1, "M6"), (14.75, "M12")], sub="pelbagai saiz."),
    dict(start=15.6, end=19.6, kicker="Siap ada", title="Pemegang.", pills=[(17.6, "Tak payah alat lain")]),
    dict(start=19.6, end=21.5, kicker="Satu set", title="Dah lengkap."),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/p2.jpg", start=1.6, end=5.9),    # tap dalam lubang — buat thread
    dict(src="work/v1/img/p3.jpg", start=10.4, end=12.0),  # buat balik drat
    dict(src="work/v1/img/p5c.jpg", start=15.9, end=19.6),  # pemegang T
    dict(src="work/v1/img/p1.jpg", start=19.6, end=21.5),  # set lengkap M6–M12
]
CTA = dict(start=21.5, text="Beli di beg kuning")
# Logo baju dikaburkan dulu: projects/tools_tap/track_logo.py + blur_logo.py → work/v1/raw_blur.mp4 (guna sebagai RAW)
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw_blur.mp4 8.0 work/v1/cover.png --style 3 --title "Set Tap Thread." \
#   --kicker "M6 – M12 · Ada pemegang" --pills "Buat thread,Baiki skru loose,Satu set lengkap" --pos bottom --y 600
