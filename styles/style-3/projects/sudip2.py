# Set sudip 5 in 1 (Drive 1n8fN7-Y-lHrycaD8G3iNzExWpgL3A8AC) — Style 3 (produk sama dengan projects/sudip.py, video lain)
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/sudip2.py work/v1/hf

REMOVE = [
    (3.40, 4.44),    # "okay, aa"
    (13.60, 14.01),  # "okay"
    (16.08, 16.31),  # "ya" (sebelum "stainless steel")
]
SRC_END = 22.20      # selepas "klik beg kuning ini"; 22.25 dia mula pusing keluar
TAIL = 0.1

# Kepala di bahagian atas frame (y ~0–25 %), sudip di paras pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 18.36
HEADS = [
    dict(start=0.0, end=3.31, kicker="Set sudip", title="5 in 1.", pills=[(2.03, "Satu harga")]),
    dict(start=3.31, end=6.84, kicker="Satu set", title="Lengkap.", pills=[(4.59, "Pelbagai kegunaan dapur")]),
    dict(start=6.84, end=11.44, kicker="Untuk", title="Semua ada.",
         pills=[(6.84, "Nasi"), (7.83, "Goreng"), (8.87, "Gulai"), (9.73, "Kuah")]),
    dict(start=11.44, end=14.44, kicker="Kualiti", title="Tak berkarat.",
         pills=[(11.44, "Pemegang selesa"), (13.04, "Stainless steel")]),
    dict(start=14.44, end=15.97, kicker="Yang penting", title="Harga murah."),
]
IMAGES = [  # screenshot listing owner (crop-listing.py); set_c = 3/9 tanpa jalur teks "Anti-slip, Heat insulation" (tak disebut)
    dict(src="work/v1/img/nasi.jpg", start=6.84, end=8.22),    # "untuk nasi" → Rice Soup
    dict(src="work/v1/img/kuah.jpg", start=9.73, end=11.13),   # "untuk kuah" → Soup Ladle
    dict(src="work/v1/img/set_c.jpg", start=13.04, end=14.44), # "stainless, tak berkarat" → set tergantung
]
CTA = dict(start=15.97, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 18.7 work/v1/cover.png --style 3 --title "Set 5 Sudip." \
#   --kicker "5 in 1 · Satu harga" --pills "Tak berkarat,Pemegang selesa,Nasi · Goreng · Kuah" --pos bottom --y 1260   # bawah tangan, sudip jelas
