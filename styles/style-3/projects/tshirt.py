# T-shirt hitam (Drive 1VBDYr-zweZSShH-2iPUMDEgbCEwjIQoi) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/tshirt.py work/v1/hf

REMOVE = [
    (4.08, 5.33),    # "okay" + "haa"
    (9.40, 9.97),    # "okay"
    (11.45, 12.12),  # "okay"
    (13.30, 21.86),  # "method dia" (tak jelas) + "okay baju ni / okay baju ni tak ada" (ulangan) — simpan "baju ni sangat selesa"
]
SRC_END = 28.45
TAIL = 0.3

# Kepala di bahagian atas frame (y ~15–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 16.82
HEADS = [
    dict(start=0.0, end=4.05, kicker="Kain dia", title="Sangat lembut.", pills=[(2.55, "Pakai tak panas")]),
    dict(start=4.05, end=8.05, kicker="Sesuai untuk", title="Santai-santai.",
         pills=[(5.2, "Lepak dengan kawan-kawan")]),
    dict(start=8.05, end=9.6, kicker="Baju t-shirt", title="Hitam."),
    dict(start=9.6, end=11.3, kicker="Saiz · dari", big=[(9.6, "M"), (10.3, "4XL")], sub="pelbagai size."),  # carta saiz listing (owner)
    dict(start=11.3, end=13.1, kicker="Rasa dia", title="Sangat selesa."),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/p4.jpg", start=0.9, end=2.5),    # hitam & putih (kain)
    dict(src="work/v1/img/p3.jpg", start=5.3, end=7.4),    # gaya santai
    dict(src="work/v1/img/p1.jpg", start=8.1, end=9.6),    # hitam
    dict(src="work/v1/img/p2.jpg", start=9.7, end=11.3),   # carta saiz M–4XL
]
CTA = dict(start=13.1, text="Beli di beg kuning")
