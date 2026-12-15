# Frame magnetik sijil/gambar (Drive 1jxZ08FW7LXnwI_T5xdZs1KML28W0HWoc) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/frame_magnet.py work/v1/hf

REMOVE = [
    (3.88, 4.20),    # "aa"
    (5.72, 6.62),    # "okay, aa"
    (7.70, 8.40),    # "aa / dan"
    (12.40, 12.88),  # "aa"
    (14.95, 15.25),  # "aa"
]
SRC_END = 31.5
TAIL = 0.1

# Kepala di y ~5–30 % (dalam jalur tajuk), frame dipegang di dada–pinggang → tajuk, CTA & gradien di BAWAH (kepala di atas menang).
POSITION = "bottom"

END = 23.63
HEADS = [
    dict(start=0.0, end=5.0, kicker="Frame magnetic", title="Harga murah.",
         pills=[(2.36, "Tak masuk akal"), (3.85, "Macam sedekah")]),                  # "harga memang tak masuk akal… macam nak bagi sedekah"
    dict(start=5.0, end=10.1, kicker="Dia bermagnet", title="Sijil · gambar.",
         pills=[(6.82, "Letak sijil"), (8.04, "Letak gambar"), (8.89, "Sangat sesuai")]),
    dict(start=10.1, end=13.4, kicker="Contoh", title="Sijil anak.", pills=[(10.63, "Aku letak sendiri")]),  # "macam ini contoh aku letak… sijil anak aku"
    dict(start=13.4, end=16.1, kicker="Nampak lagi", title="Kemas.", pills=[(14.57, "Jatuh pun tak rosak")]),
    dict(start=16.1, end=20.6, kicker="Berbanding", title="Frame lama.", pills=[(18.40, "Jatuh · terus rosak")]),
]
IMAGES = [  # screenshot listing dari owner (crop-listing.py → crop). Dilangkau: 2/9 & 3/9 (magnet/pelekat — demo ditunjuk sendiri / tak disebut),
            # 4/9 & 5/9 cara pasang (tak disebut), 7/9 saiz A3/A4/A6 (tak disebut), 8/9 (tak disebut).
    dict(src="work/v1/img/p1c.jpg", start=2.0, end=3.4),     # 1/9 hero tanpa header kedai, "A3/A4/A5/A6" & jalur "Fast delivery" → "Frame magnetic, harga…"
    dict(src="work/v1/img/p9c.jpg", start=8.04, end=9.44),   # 9/9 jubin gambar di dinding → "letak gambar · sangat sesuai"
    dict(src="work/v1/img/p6c.jpg", start=14.57, end=15.97), # 6/9 PVC lembut digulung (tanpa label) → "kalau jatuh pun dia tak rosak"
]
CTA = dict(start=20.6, text="Beli di beg kuning")   # "Berminat dengan magnetic frame, dapatkan di beg kuning ni"
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 31.1 work/v1/cover.png --style 3 --title "Magnetic." \
#   --kicker "Frame sijil · Harga murah" --pills "Letak sijil,Letak gambar,Jatuh tak rosak" --pos bottom --y 650
#   (kepala di atas, frame sijil dipegang dada–pinggang → teks di dada di atas frame; "Frame Magnetic." sentuh tepi → 1 perkataan)
