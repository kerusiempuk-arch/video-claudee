# Kuali non-stick + penutup, versi 3 (Drive 1QfOKCeMvT-g1I8KNhnfK7PNtnuio1woD) — Style 3
# Bina: python3 -I styles/style-3/build.py work/new/raw.mp4 styles/style-3/projects/kuali3.py work/new/hf

REMOVE = [
    (7.15, 7.50),    # "okay" (selepas "tak melekat")
    (12.10, 14.05),  # "Penutup, pemegang dia panjang." — ulangan "pemegang dia pun panjang"
]
SRC_END = 24.5
TAIL = 0.1

# Kepala di bahagian atas frame (y ~5–25 %), kuali di bawah → tajuk, CTA & gradien di BAWAH (macam kuali.py).
POSITION = "bottom"

END = 16.65
HEADS = [
    dict(start=0.0, end=3.4, kicker="Lama vs baru", title="Kuali terbaru.",
         pills=[(0.3, "Kuali biasa"), (1.75, "Kuali terbaru")]),
    dict(start=3.4, end=5.2, kicker="Non-stick", title="Tak melekat."),
    dict(start=5.2, end=9.32, kicker="Yang spesial", title="Ada penutup.",
         pills=[(6.6, "Siap sekali"), (8.1, "Pemegang panjang")]),
    dict(start=9.32, end=11.03, kicker="Kuali biasa", title="Tiada penutup."),
    dict(start=11.03, end=13.63, kicker="Dia tebal", title="Tak kemik.", pills=[(12.0, "Jatuh pun tak kemik")]),
]
IMAGES = [  # screenshot listing owner (skip: 5/9 "diamond pot vs poor coating" & 4/9 span — tak disebut; 9/9 kuali merah)
    dict(src="work/new/img/p1c.jpg", start=3.55, end=5.05),  # 8/9 telur dadar licin → "non-stick, tak melekat" (teks + bendera Jerman dipotong)
]
CTA = dict(start=13.63, text="Beli di beg kuning")   # mula pada "Harga sangat berbaloi" supaya CTA ~3 s
# Cover: python3 -I tools/cover/make_cover.py work/new/raw.mp4 4.6 work/new/cover.png --style 3 --title "Non-Stick." \
#   --kicker "Kuali terbaru · Tak melekat" --pills "Siap ada penutup,Pemegang panjang,Jatuh tak kemik" --pos bottom --y 600
