# Kasut hitam slip-on (Drive 1zD5m6NDv7eBp2aBZJS7NivY05vwKzozn) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1zD5/raw.mp4 styles/style-3/projects/kasut_kulit.py work/v1zD5/hf

REMOVE = [
    (0.0, 1.12),     # "aa, kasut" (ulangan pertama "kasut")
    (6.10, 9.50),    # "okey, tapak dia anti grip, aa" (ambilan pertama)
    (12.08, 13.20),  # "okey, aa"
    (16.52, 17.36),  # "okey"
]
SRC_END = 23.95
TAIL = 0.3   # CTA >= 2 s, video tamat terus selepas "beg kuning"

# Tiada muka dalam frame; kasut dipegang di paras pinggang (separuh bawah) → tajuk di ATAS.
POSITION = "top"

END = 16.07
HEADS = [
    dict(start=0.0, end=4.5, kicker="Kasut hitam", title="Serba guna.",
         pills=[(1.19, "Pergi kerja"), (2.86, "Anak-anak · sekolah")]),
    dict(start=4.5, end=7.2, kicker="Tapak dia", title="Anti-slip.", pills=[(5.67, "Tak licin")]),
    dict(start=7.2, end=10.5, kicker="Nampak", title="Lebih menarik.",
         pills=[(8.49, "Boleh polish"), (9.1, "Lagi berkilat")]),
    dict(start=10.5, end=13.7, kicker="Jalan-jalan", title="Sesuai.",
         pills=[(11.19, "Kedai · pasar raya"), (12.2, "Jumpa kawan")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py); skip carta saiz, coklat & "Ship today" (tak disebut)
    dict(src="work/v1zD5/img/hero.jpg", start=2.0, end=3.4),    # kasut hitam – pembuka
    dict(src="work/v1zD5/img/pair.jpg", start=8.6, end=10.0),   # boleh polish, lagi berkilat
    dict(src="work/v1zD5/img/worn.jpg", start=12.2, end=13.6),  # dipakai – jalan-jalan, jumpa kawan
]
CTA = dict(start=13.7, text="Beli di beg kuning")  # mula pada "sangat sesuai" supaya CTA >= 2 s
# Cover: python3 -I tools/cover/make_cover.py work/v1zD5/raw.mp4 2.4 work/v1zD5/cover.png --style 3 --title "Kasut Hitam." \
#   --kicker "Anti-slip · Serba guna" --pills "Pergi kerja,Boleh polish,Lagi berkilat" --pos top
