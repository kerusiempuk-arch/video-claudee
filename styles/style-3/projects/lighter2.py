# Lighter USB vs lighter gas, dalam kereta (Drive 1dVECVYeQRiLe61C3RAfzR0-JZgpaz32z) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/lighter2.py work/v1/hf

REMOVE = [
    (17.47, 18.30),  # "okey" (selepas "macam ni saja")
    (20.58, 21.40),  # "okay" (selepas "macam tu")
]
SRC_END = 24.9       # selepas "…klik beg kuning ni" — audio habis 24.94
TAIL = 0.1

# Tiada muka; lighter di tengah frame (y ~35–60 %), atas = cermin depan → tajuk kekal di ATAS.
POSITION = "top"

END = 19.09
HEADS = [
    dict(start=0.0, end=2.18, kicker="Dua-dua", title="Lighter."),
    dict(start=2.18, end=4.0, kicker="Ini lighter", title="Yang biasa."),
    dict(start=4.0, end=6.2, kicker="Ini pula", title="Lighter USB.", pills=[(4.87, "Tak pakai gas")]),
    dict(start=6.2, end=8.8, kicker="Lighter USB", title="Tiada masalah.",
         pills=[(6.2, "Udara berangin"), (7.01, "Tangan basah")]),
    dict(start=8.8, end=12.3, kicker="Lighter gas", title="Tak hidup.",
         pills=[(9.03, "Udara berangin"), (10.19, "Tangan basah"), (11.01, "Habis gas")]),
    dict(start=12.3, end=15.48, kicker="Cara guna", title="Mudah buka.", pills=[(13.03, "Tolak ke belakang")]),
    dict(start=15.48, end=16.8, kicker="Design", title="Menarik."),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py); kad ~1.4 s, tak bersambung
    dict(src="work/v1/img/usb.jpg", start=4.6, end=6.0),          # "ini lighter USB, tak pakai gas" → USB convenient charging
    dict(src="work/v1/img/windproof.jpg", start=7.4, end=8.8),    # "udara berangin … tak ada masalah" → Windproof lighter
    dict(src="work/v1/img/mini.jpg", start=15.48, end=16.8),      # "design sangat menarik" → Mini lighter
]
# Tak guna kad "sliding switch" — footage sendiri tunjuk tolak ke belakang (bukti).
CTA = dict(start=16.8, text="Beli di beg kuning")   # mula pada "menarik" supaya CTA >= 2 s (footage habis lepas "beg kuning ni")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 22.9 work/v1/cover.png --style 3 --title "Lighter USB." \
#   --kicker "Tak pakai gas · Tahan angin" --pills "Tangan basah pun boleh,Mudah buka,Design menarik" --pos top
#   (t 22.9 paling tajam, lighter USB besar; t 1.9 pil hampir kena lighter gas)
