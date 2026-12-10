# Ninjago Block Series (Drive 1lxyl0DeHD-effadSCM_m-N82hziKRMSY) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/ninjago.py work/v1/hf

REMOVE = [
    (6.12, 7.40),    # "aa"
    (9.62, 10.55),   # "nah"
    (11.72, 12.82),  # "okay, aa"
    (20.97, 22.85),  # "aa", "dia"
]
SRC_END = 26.0
TAIL = 0.1
# Kepala di atas frame (muka di zon tajuk) → tajuk & CTA di BAWAH.
POSITION = "bottom"

END = 19.37  # dari --plan
HEADS = [  # masa SELEPAS potong
    dict(start=0.0, end=2.15, kicker="Ini dia", title="Ninjago.", pills=[(0.79, "Block Series")]),
    dict(start=2.15, end=5.25, kicker="Anak aku buat", title="Bangunan."),
    dict(start=5.25, end=8.95, kicker="Siap dengan", title="Pengawal.", pills=[(6.81, "Super hero")]),
    dict(start=8.95, end=15.75, kicker="Macam-macam", title="Boleh buat.",
         pills=[(10.81, "Rumah · Roket"), (12.18, "Kapal terbang"), (13.25, "Kapal · Istana")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py); kad pendek ~1.4 s, tak bersambung
    dict(src="work/v1/img/p1.jpg", start=2.85, end=4.25),    # listing 9/9 – bangunan siap ("buat bangunan")
    dict(src="work/v1/img/p2.jpg", start=6.81, end=8.21),    # listing 1/9 – naga + figura ninja ("super hero")
    dict(src="work/v1/img/p3.jpg", start=14.32, end=15.72),  # listing 3/9 – kuil/istana siap ("nak buat istana")
]
# "anak-anak akan jadi lebih kreatif" → tajuk digugurkan; CTA mula di "semua boleh" supaya butang >= 2 s (video tamat terus selepas "beg kuning")
CTA = dict(start=15.75, text="Beli di beg kuning")
