# Kipas kereta triple fan, video ke-2 (Drive 1AVpOKzdNqV1OaWe3e0CR8aXL_lZi3l8c) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v3/raw.mp4 styles/style-3/projects/kipas2.py work/v3/hf

REMOVE = [
    (2.99, 3.70),    # "haa"
    (5.50, 6.23),    # "okay"
    (17.00, 19.98),  # "haa ni, haa macam tu" (pengisi)
    (23.22, 23.70),  # "okay"
]
SRC_END = 27.40       # video asal berakhir pada "…klik beg ni"
TAIL = 0.1
# Kipas di dashboard (separuh atas frame) → tajuk & CTA di BAWAH (macam projects/kipas.py).
POSITION = "bottom"

END = 22.50
HEADS = [
    dict(start=0.0, end=2.99, kicker="Kipas kereta", title="Triple fan.", pills=[(1.3, "Angin sangat kuat")]),
    dict(start=2.99, end=4.79, kicker="Tengok", title="Kertas melayang."),
    dict(start=4.79, end=6.85, kicker="Satu set", big=[(5.04, "3")], sub="kipas."),
    dict(start=6.85, end=13.31, kicker="Boleh pusing", title="Ikut arah.",
         pills=[(6.93, "Ke kanan"), (7.99, "Orang sebelah"), (9.64, "Orang depan"), (10.88, "Kita pun boleh")]),
    dict(start=13.31, end=15.56, kicker="Boleh adjust", title="Dekat · depan."),
    dict(start=15.56, end=18.80, kicker="Lagi satu", title="Boleh ketatkan."),
]
IMAGES = [  # screenshot listing owner (2/9, 8/9) → scripts/crop-listing.py
    dict(src="work/v3/img/p2.jpg", start=5.0, end=6.4),    # "ada tiga kipas" → Three-head fan
    dict(src="work/v3/img/p8.jpg", start=10.9, end=12.3),  # "kita pun boleh" → Three heads blow five seats
]
# Video asal tamat pada "…klik beg ni" → CTA mula pada "Agak sangat murah" (tajuk harga digugurkan) supaya butang >= 2 s.
CTA = dict(start=18.80, text="Beli di beg kuning")
