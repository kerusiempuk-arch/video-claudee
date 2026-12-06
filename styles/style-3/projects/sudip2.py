# Set 5 sudip stainless, pemegang kayu (Drive 1oE8fAK735IWstvoRHUBfvothD7iZLLR7) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/sudip2.py work/v1/hf

REMOVE = [
    (0.0, 0.32),     # "aa"
    (4.80, 5.79),    # "okay, aa"
    (7.22, 7.41),    # "aa" (ekor "berkarat" 7.10–7.20 dikekalkan)
    (9.04, 9.50),    # "okay"
    (13.45, 14.92),  # "aa, cukup" (ulang — kekal "cukup lengkap")
    (16.05, 16.54),  # "aa"
]
SRC_END = 24.75      # selepas "…beg kuning"
TAIL = 0.1

# Tiada muka (tangan + sudip sahaja); sudip di tengah frame, ruang atas = kerusi/rak → tajuk di ATAS.
POSITION = "top"

END = 19.50
HEADS = [
    dict(start=0.0, end=2.52, kicker="Sekali beli", big=[(0.45, "5")], sub="pieces sekali."),
    dict(start=2.52, end=4.52, kicker="Nak jimat", title="Satu harga.", pills=[(2.88, "Satu set")]),
    dict(start=4.52, end=7.28, kicker="Kualiti", title="Tak berkarat.", pills=[(5.55, "Lebih selamat")]),
    dict(start=7.28, end=11.05, kicker="Untuk masak", title="Semua ada.",
         pills=[(7.67, "Nasi"), (8.63, "Sayur"), (9.51, "Kuah"), (10.16, "Goreng-goreng")]),
    dict(start=11.05, end=14.38, kicker="Cukup", title="Lengkap.", pills=[(12.12, "Tak payah beli satu-satu")]),
    dict(start=14.38, end=15.87, kicker="Pemegang", title="Selesa."),
]
IMAGES = []
# CTA mula pada "sangat-sangat berbaloi" supaya butang >= 2 s (footage tamat terus selepas "beg kuning")
CTA = dict(start=15.87, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 1.7 work/v1/cover.png --style 3 --title "Set 5 Sudip." \
#   --kicker "Satu set · Satu harga" --pills "Tak berkarat,Pemegang selesa,Cukup lengkap" --pos bottom --y 1480   # teks di bawah sudip (atas karpet)
