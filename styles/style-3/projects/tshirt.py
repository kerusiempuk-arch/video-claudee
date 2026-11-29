# T-shirt hitam (Drive 1VBDYr-zweZSShH-2iPUMDEgbCEwjIQoi) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/tshirt.py work/v1/hf

REMOVE = [
    (0.00, 0.80),    # "di…" gagap di saat pertama (owner minta buang)
    (4.08, 5.33),    # "okay" + "haa"
    (9.40, 9.97),    # "okay"
    (11.45, 12.12),  # "okay"
    (13.30, 21.86),  # "method dia" (tak jelas) + "okay baju ni / okay baju ni tak ada" (ulangan) — simpan "baju ni sangat selesa"
]
SRC_END = 28.04   # tamat sejurus selepas "beg kuning" (owner: buang "ni" di hujung)
TAIL = 0.3

# Kepala di bahagian atas frame (y ~15–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 15.61
HEADS = [
    dict(start=0.0, end=3.25, kicker="Kain dia", title="Sangat lembut.", pills=[(1.75, "Pakai tak panas")]),
    dict(start=3.25, end=7.25, kicker="Sesuai untuk", title="Santai-santai.",
         pills=[(4.4, "Lepak dengan kawan-kawan")]),
    dict(start=7.25, end=8.8, kicker="Baju t-shirt", title="Hitam."),
    dict(start=8.8, end=10.5, kicker="Saiz · dari", big=[(8.8, "M"), (9.5, "4XL")], sub="pelbagai size."),  # carta saiz listing (owner)
    dict(start=10.5, end=12.3, kicker="Rasa dia", title="Sangat selesa."),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/p4.jpg", start=0.3, end=1.7),    # hitam & putih (kain)
    dict(src="work/v1/img/p3.jpg", start=4.5, end=6.6),    # gaya santai
    dict(src="work/v1/img/p1.jpg", start=7.3, end=8.8),    # hitam
    dict(src="work/v1/img/p2.jpg", start=8.9, end=10.5),   # carta saiz M–4XL
]
CTA = dict(start=12.3, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 12.2 work/v1/cover.png --style 3 --title "T-Shirt Hitam." \
#   --kicker "Kain lembut · Tak panas" --pills "Selesa dipakai,Sesuai santai,Saiz M – 4XL" --pos bottom --y 760
