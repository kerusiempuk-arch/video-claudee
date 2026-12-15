# Extension wire 5 soket, video 2 (Drive 1YThWQIe9LU8IfSjOhOQ30I711zFxgXgU) — Style 3. Produk sama: projects/extension.py
# Bina: python3 -I styles/style-3/build.py work/v1YTh/raw.mp4 styles/style-3/projects/extension2.py work/v1YTh/hf
# Cover: python3 -I tools/cover/make_cover.py work/v1YTh/raw.mp4 33.7 work/v1YTh/cover.png --style 3 --title "Extension." --kicker "Wire 5 soket · Cop SIRIM" --pills "Plug 2 kaki pun boleh,Wire tebal" --pos bottom --y 700

REMOVE = [
    (2.20, 3.58),    # "aa, untuk soket tiga," (ulang → "untuk soket tiga kaki")
    (5.40, 6.15),    # "okay, aa"
    (10.30, 10.97),  # "aa"
    (11.80, 12.70),  # "okay, aa"
    (24.68, 26.13),  # "aa"
    (27.05, 31.30),  # "aa" + gumam tak jelas ("abah lama?")
]
SRC_END = 34.85
TAIL = 0.1

END = 24.18
HEADS = [
    dict(start=0.0, end=4.0, kicker="Extension wire", title="5 soket.", pills=[(2.43, "Soket 3 kaki")]),
    dict(start=4.0, end=9.0, kicker="Plug 2 kaki", title="Pun boleh.",
         pills=[(5.54, "Untuk charger"), (7.4, "Terus cucuk")]),
    dict(start=9.0, end=16.88, kicker="Wire biasa", title="Susah.",
         pills=[(12.43, "Plug 2 kaki"), (14.35, "Kena cucuk bumi dulu")]),
    dict(start=16.88, end=19.12, kicker="Yang ni", title="Senang.", pills=[(17.15, "Tiada masalah")]),
    dict(start=19.12, end=21.8, kicker="Wire dia", title="Tebal.", pills=[(20.36, "Ada cop SIRIM")]),
]
IMAGES = [  # listing owner: 9/9 tanpa teks "5 Gang 5 Meter"; 2/9 dipotong (label "Easy for 2pin" / "Sirim Plug Top · Body" sahaja)
    dict(src="work/v1YTh/img/hero.jpg", start=2.0, end=3.4),      # "5 soket"
    dict(src="work/v1YTh/img/pin2.jpg", start=17.15, end=18.55),  # "tak ada masalah, senang saja"
    dict(src="work/v1YTh/img/sirim.jpg", start=20.36, end=21.76), # "ada cop SIRIM"
]
CTA = dict(start=21.8, text="Beli di beg kuning")
