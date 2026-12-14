# Paip drain sinki + filter (Drive 1Hsb2WrZUwy1oEmMC4K8F1LSOMPj1Vrr0) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/drain_sinki.py work/v1/hf

REMOVE = [
    (4.40, 5.98),    # "okay, aa,"
    (12.60, 13.40),  # "aa"
]
SRC_END = 19.25
TAIL = 0.3

# Kepala di y ~15–35 % (dalam jalur tajuk) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 15.54
HEADS = [
    dict(start=0.0, end=3.85, kicker="Drain sinki", title="Siap filter.", pills=[(2.43, "Ada penapis")]),   # "Drain sinki … siap ada filter lagi"
    dict(start=3.85, end=6.2, kicker="Boleh laras", title="Fleksibel.", pills=[(4.80, "Bengkok · lurus")]),  # "boleh nak laras, nak bengkok, nak lurus"
    dict(start=6.2, end=10.4, kicker="Paip rumah", title="Tukar sendiri."),                                  # "aku nak tukar … rumah aku ni, aku … sendiri"
    dict(start=10.4, end=13.2, kicker="Yang penting", title="Sangat murah.", pills=[(10.45, "Lebih berkualiti")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py). Dilangkau: 1/8 "Motor Parts", 3/8 & 4/8 anti-bau (tak disebut),
            # 5/8 & 6/8 ukuran (tak disebut), 8/8 tahan panas/tikus (tak disebut). Filter & bengkok ditunjuk sendiri dalam video → tiada kad.
    dict(src="work/v1/img/p7.jpg", start=6.9, end=8.3),    # "aku nak tukar paip rumah aku" (dia tunduk) → 7/8 paip terpasang bawah sinki
    dict(src="work/v1/img/p2.jpg", start=10.5, end=11.9),  # "lebih berkualiti" → 2/8 Stainless steel bellows
]
CTA = dict(start=13.2, text="Beli di beg kuning")   # dari "murah" → "Berminat, dapatkan di beg kuning ni"
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 1.2 work/v1/cover.png --style 3 --title "Drain Sinki." \
#   --kicker "Siap filter · Fleksibel" --pills "Lebih berkualiti,Sangat murah" --pos bottom --y 740
#   (muka di atas, filter dipegang di pinggang kiri → teks di dada, 2 pil sahaja supaya pil tak sentuh filter)
