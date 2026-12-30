# Sticker Jimny 4Sport – Style 3. Drive: 1FqTr49wiDtK5VcAJCycZVpgDT60ovsCr
REMOVE = [
    (0.0, 0.37),      # bunyi sebelum "sticker"
    (3.05, 3.96),     # "okay" + "haa"
    (10.74, 11.40),   # "okay"
]
SRC_END = 15.35       # "…klik beg kuning ni" habis 15.12; selepas itu bunyi gesekan
TAIL = 0.1
FADE_OUT = 0.4        # pudarkan bunyi gesekan selepas "ni" (sama seperti video akhir yang dihantar)
END = 12.99

# Muka di y 10–36 %, sticker dipegang di pinggang y 56–80 % → teks di dada (antara muka dan produk).
POSITION = "chest"    # HEAD_Y 740, CTA y 780, kad gambar y 190, gradien di belakang teks sahaja

HEADS = [
    {"start": 0.0, "end": 2.30, "kicker": "Sticker", "title": "Jimny 4Sport."},
    {"start": 2.30, "end": 6.10, "kicker": "Geng Jimny", "title": "Pakai sticker.",
     "pills": [(4.65, "Pada kenderaan")]},
    {"start": 6.10, "end": 9.75, "kicker": "Nampak lagi", "title": "Menarik.",
     "pills": [(7.38, "Lagi bergaya"), (8.25, "Lagi garang")]},
]
# Kad kereta di atas teks (tajuk di dada y 740), pada "pada kenderaan".
IMAGES = [{"src": "assets/products/sticker_jimny/crop/kereta.jpg", "start": 4.60, "end": 6.05}]
CTA = {"start": 9.75}
# Cover: make_cover.py --style 3, t 5.6, "Jimny 4Sport.", "Sticker · Geng Jimny", "Lagi menarik,Lagi bergaya,Lagi garang", --pos bottom --y 700
