# Kasut lari hitam (Drive 1HMOLFS74s9esC4zGZXHOAzqXVoZWLDO3) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/kasut_lari.py work/v1/hf
# Produk kasut lain pernah diedit (kanvas / berlubang): style-3 kasut*.py — kasut lari belum.

REMOVE = [
    (9.45, 10.47),   # "permukaan licin" pertama (ulangan) → simpan yang kedua
    (12.66, 13.60),  # "okay, aa" selepas "tak basah"
]
SRC_END = 22.20
TAIL = 0.1

# Kepala di atas frame, kasut di paras pinggang → tajuk di BAWAH (kepala di atas menang).
POSITION = "bottom"

END = 17.53
HEADS = [
    dict(start=0.0, end=2.14, kicker="Warna hitam", title="Kasut lari."),                                   # "Kasut lari, warna hitam"
    dict(start=2.14, end=6.22, kicker="Sangat sesuai", title="Naik motor.",
         pills=[(2.48, "Naik motor"), (3.42, "Jalan-jalan")]),            # "pakai naik motor ke, pergi jalan-jalan ke, sangat sesuai"
    dict(start=6.22, end=10.58, kicker="Tapak dia", title="Tebal.",
         pills=[(6.6, "Tapak tebal"), (7.13, "Anti-slip"), (8.14, "Permukaan licin")]),  # "tapak tebal, anti-slip, permukaan licin dia tak basah"
    dict(start=10.58, end=14.94, kicker="Untuk", title="Santai-santai.",
         pills=[(11.09, "Jalan-jalan"), (13.21, "Pergi kedai")]),         # "untuk jalan-jalan, santai-santai, pergi kedai, sangat sesuai"
]
IMAGES = []  # tiada screenshot listing dari owner
CTA = dict(start=14.94, text="Beli di beg kuning")                       # "Berminat dengan kasut lari ni, dapatkan di beg kuning"
