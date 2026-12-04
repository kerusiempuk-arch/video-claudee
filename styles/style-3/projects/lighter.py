# Lighter USB (Drive 1KgqgrYRwN1e9sTV4-ApzC5swLlGuuoR7) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/lighter.py work/v1/hf

REMOVE = [
    (4.00, 4.56),    # "okay"
    (10.85, 13.25),  # "ya ini tak ada masalah semua" (ulangan pertama)
    (18.60, 21.17),  # "aa ini biasa sahaja okay"
    (24.86, 25.27),  # "okay"
]
SRC_END = 26.75
TAIL = 0.1

# Kepala di bahagian atas frame (y ~10–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 19.04
HEADS = [
    dict(start=0.0, end=2.3, kicker="Ini lighter", title="Yang biasa."),
    dict(start=2.3, end=4.68, kicker="Ini pula", title="Lighter USB.", pills=[(3.33, "Boleh charge")]),
    dict(start=4.68, end=8.72, kicker="Lighter gas", title="Tak hidup.",
         pills=[(5.58, "Habis gas"), (6.15, "Tangan basah"), (7.23, "Udara berangin")]),
    dict(start=8.72, end=12.84, kicker="Lighter USB", title="Tiada masalah.", pills=[(10.69, "Charge sahaja")]),
    dict(start=12.84, end=14.08, kicker="Design", title="Menarik."),
    dict(start=14.08, end=16.6, kicker="Cara guna", title="Tolak belakang.", pills=[(15.07, "Api terus keluar")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/usb.jpg", start=2.6, end=4.68),         # "ini USB … boleh charge" → USB convenient charging
    dict(src="work/v1/img/windproof.jpg", start=8.8, end=10.6),   # "tak ada masalah" (angin) → Windproof lighter
    dict(src="work/v1/img/mini.jpg", start=12.84, end=14.08),     # "desain sangat menarik" → Mini lighter
    dict(src="work/v1/img/slide.jpg", start=14.1, end=15.95),     # "tolak ke belakang" → sliding switch; api sebenar nampak lepas ni
]
CTA = dict(start=16.6, text="Beli di beg kuning")   # mula pada "kat sini" supaya CTA >= 2 s
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 26.2 work/v1/cover.png --style 3 --title "Lighter USB." \
#   --kicker "Boleh charge · Tahan angin" --pills "Tak perlu gas,Tolak terus menyala,Design menarik" --pos bottom --y 1180
#   (lighter di paras dada → teks di bawah tangan supaya produk tak tertutup)
