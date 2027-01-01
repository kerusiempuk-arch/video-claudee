# Kiub rubik – setiap sisi satu colour (Drive 14goTG8z_Z1zXAJj00uIX3l8mS4Co56S-). Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>

# --- potongan, masa ikut video ASAL
REMOVE = [
    (0.00, 1.80),    # "pusing sahaja" pertama (ulangan)
    (5.55, 7.40),    # "satu colour, satu colour" pertama (ulangan, simpan yang terakhir)
    (8.20, 9.14),    # "aa, okey"
    (10.62, 12.45),  # "okey, aa"
    (14.75, 16.37),  # "aa" melekat depan "yang"
    (19.62, 20.66),  # "okey, aa"
    (22.46, 22.77),  # "okey"
]
SRC_END = 27.04
TAIL = 0.2
# Tiada AUDIO_END: bunyi terakhir 26.58–26.80 ialah "ku-ning" (bukan "ni") – jangan potong
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}   # purata okey (113) tapi muka gelap masa kamera dekat / CTA

# --- overlay, masa ikut video SELEPAS dipotong
END = 16.07
CAPTION_Y = 655
CAPTION_YS = [(0, 720), (2.40, 655), (3.40, 1260), (5.00, 655), (5.72, 695), (8.00, 655)]   # 3.4–5.1 kamera dekat pada kiub

CAPTIONS = [
    (1.10, [("Pusing", 0.07, "box"), ("sahaja", 0.49, "serif")]),
    (2.40, [("untuk", 1.28, ""), ("nak", 1.52, ""), ("dapatkan", 1.76, "")]),
    (3.42, [("setiap", 2.43, ""), ("sisi", 2.77, "box"), ("ni", 3.12, "")]),
    (4.22, [("satu", 3.51, "box"), ("colour", 3.78, "box")]),
    (4.98, [("Ini", 4.32, ""), ("mainan", 4.55, "")]),
    (5.68, [("kiub", 5.05, "box"), ("rubik", 5.25, "box")]),
    (7.36, [("sesuai", 5.80, "serif"), ("untuk", 6.69, "")]),
    (8.76, [("yang", 7.41, ""), ("berminat", 8.14, ""), ("dengan", 8.62, "")]),
    (10.04, [("mainan", 8.84, ""), ("kreativiti", 9.28, "box")]),
    (10.72, [("Cara", 10.12, ""), ("nak", 10.34, ""), ("main", 10.52, "")]),
    (11.84, [("kita", 10.78, ""), ("pusing", 10.98, "box"), ("sahaja", 11.40, "serif")]),
    (13.08, [("Harga", 11.91, ""), ("pun", 12.10, ""), ("sangat", 12.30, ""), ("murah", 12.64, "box")]),
    (14.12, [("Berminat", 13.17, ""), ("dengan", 13.64, "")]),
    (14.68, [("kiub", 14.19, "box"), ("rubik", 14.34, "box"), ("ni", 14.56, "")]),
    (16.05, [("dapatkan", 14.71, ""), ("di", 15.26, ""), ("beg", 15.44, "box"), ("kuning", 15.58, "box")]),
]
HOOK = dict(start=0.15, end=2.40, text="review **kiub rubik**", x=350, y=1375)  # bawah kiub
CARDS = [
    dict(kind="check", start=1.25, end=4.23, kicker="01 · SETIAP SISI", title="Satu *colour*",
         items=[("Setiap sisi", 2.77), ("Satu colour", 3.51)]),
    dict(kind="check", start=4.23, end=10.06, kicker="02 · MAINAN", title="Kiub *rubik*",
         items=[("Sesuai untuk yang berminat", 8.14), ("Mainan kreativiti", 9.28)]),
    dict(kind="icon", start=10.06, end=11.88, kicker="03 · CARA MAIN", title="Pusing *sahaja*", icon="wind"),
]
RAIL = dict(start=1.25, end=11.88, side="right", steps=[(1.25, "Sisi"), (4.23, "Mainan"), (10.06, "Cara main")])
CTA = dict(start=11.88, button_at=13.17, button="Tekan *beg kuning*",   # mula pada "Harga pun sangat murah"
           items=["Setiap sisi satu colour", "Mainan kreativiti", "Harga sangat murah"])
# Cover: t=24.2, --y 560, 2 pil (muka + kiub nampak): make_cover.py --style 2 --kicker "pusing · satu colour" --title "Kiub *rubik*" --pills "Setiap sisi,Kreativiti"
