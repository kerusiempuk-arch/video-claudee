# Kasut lari hitam (Drive 1HMOLFS74s9esC4zGZXHOAzqXVoZWLDO3) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/kasut_lari.py work/v1/hf
# Produk kasut lain pernah diedit (kanvas / berlubang): style-3 kasut*.py — kasut lari belum.

REMOVE = [
    (5.20, 5.95),    # "sangat s…" tergagap (owner) → simpan "sangat sesuai" yang penuh
    (9.45, 10.47),   # "permukaan licin" pertama (ulangan) → simpan yang kedua
    (12.66, 13.60),  # "okay, aa" selepas "tak basah"
]
SRC_END = 22.20
TAIL = 0.1

# Kepala di atas frame, kasut di paras pinggang → tajuk di BAWAH (kepala di atas menang).
POSITION = "bottom"

END = 16.82
HEADS = [
    dict(start=0.0, end=2.14, kicker="Warna hitam", title="Kasut lari."),     # "Kasut lari, warna hitam"
    dict(start=2.14, end=5.48, kicker="Sangat sesuai", title="Naik motor.",
         pills=[(2.47, "Naik motor"), (3.54, "Jalan-jalan")]),            # "pakai naik motor ke, pergi jalan-jalan ke, sangat sesuai"
    dict(start=5.48, end=9.82, kicker="Tapak dia", title="Tebal.",
         pills=[(5.6, "Tapak tebal"), (6.46, "Anti-slip"), (7.40, "Permukaan licin")]),  # "tapak tebal, anti-slip, permukaan licin dia tak basah"
    dict(start=9.82, end=14.24, kicker="Untuk", title="Santai-santai.",
         pills=[(10.18, "Jalan-jalan"), (12.54, "Pergi kedai")]),         # "untuk jalan-jalan, santai-santai, pergi kedai, sangat sesuai"
]
IMAGES = []  # tiada screenshot listing dari owner
CTA = dict(start=14.24, text="Beli di beg kuning")                       # "Berminat dengan kasut lari ni, dapatkan di beg kuning"
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 21.9 work/v1/cover.png --style 3 --title "Kasut Lari." \
#   --kicker "Warna hitam · Tapak tebal" --pills "Anti-slip,Naik motor,Jalan-jalan" --pos bottom --y 760
