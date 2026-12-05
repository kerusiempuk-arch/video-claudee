# Paip singki fleksibel (Drive 1-8MzIwqtz2IqNgi-bLRygMId2j5RBzAJ)
REMOVE = [
    (7.96, 8.29),   # "okay" selepas "terbaru"
    (9.33, 9.85),   # "okay" selepas "futuristik"
    (10.27, 11.26), # "setakat" (ayat tak habis, ambil "bukan setakat")
    (15.90, 17.44), # "okay, kita dongak nak, di sini" (mula semula)
    (21.82, 22.58), # "okay"
    (35.28, 36.31), # "keseluruhan" (ulangan pertama)
]
SRC_END = 42.36       # hujung klip (~0.4 s selepas "kuning")
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 35.09
CAPTION_Y = 655

CAPTIONS = [
    (1.54, [("Setiap", 0.03, ""), ("rumah,", 0.58, ""), ("kalau", 1.10, "")]),
    (2.56, [("ada", 1.54, ""), ("singki,", 1.80, "box")]),
    (3.76, [("wajib", 2.56, ""), ("ada", 2.90, ""), ("paip.", 3.20, "serif")]),
    (5.49, [("Ini", 3.76, ""), ("paip", 4.20, ""), ("singki.", 4.70, "box")]),
    (6.76, [("Paip", 5.49, ""), ("ni,", 5.81, ""), ("desain", 6.19, "")]),
    (7.63, [("terbaru,", 6.76, "box")]),
    (8.68, [("futuristik.", 7.63, "serif")]),
    (9.67, [("Paip", 8.68, ""), ("ni,", 8.84, ""), ("bukan", 9.05, ""), ("setakat", 9.27, "")]),
    (10.62, [("nak", 9.67, ""), ("cuci", 9.84, ""), ("pinggan,", 10.06, "box")]),
    (11.92, [("kita", 10.62, ""), ("nak", 10.67, ""), ("cuci", 10.72, ""), ("singki,", 11.14, "box")]),
    (13.12, [("sampai", 11.92, ""), ("ke", 12.30, ""), ("hujung", 12.43, "serif"), ("pun", 12.81, "")]),
    (13.79, [("dia", 13.12, ""), ("boleh.", 13.13, "")]),
    (14.98, [("Kita", 13.79, ""), ("dongak", 13.92, "box"), ("ke", 14.34, ""), ("atas,", 14.54, "")]),
    (15.94, [("air", 14.98, ""), ("akan", 15.10, ""), ("jauh,", 15.45, "serif")]),
    (16.63, [("jarak", 15.94, ""), ("air", 16.38, "")]),
    (17.79, [("akan", 16.63, ""), ("lagi", 17.03, ""), ("jauh.", 17.34, "box")]),
    (18.82, [("Boleh", 17.79, ""), ("nak", 18.34, ""), ("pusing", 18.37, "box")]),
    (19.58, [("ke", 18.82, ""), ("kanan,", 18.97, "")]),
    (20.33, [("ke", 19.58, ""), ("kiri,", 19.73, "")]),
    (20.80, [("ke", 20.33, ""), ("atas,", 20.34, "")]),
    (21.54, [("ke", 20.80, ""), ("bawah.", 20.96, "")]),
    (22.75, [("Muncung", 21.54, "box"), ("dia", 21.98, ""), ("ni", 22.21, ""), ("pun,", 22.41, "")]),
    (23.93, [("kita", 22.75, ""), ("boleh", 23.24, ""), ("juga", 23.44, "")]),
    (25.42, [("nak", 23.93, ""), ("pusing", 23.98, ""), ("360°.", 24.52, "serif")]),
    (26.42, [("Kita", 25.42, ""), ("nak", 25.73, ""), ("pilih", 26.03, "box")]),
    (27.02, [("air", 26.42, ""), ("keluar,", 26.56, "")]),
    (28.47, [("ikut", 27.02, ""), ("lubang", 27.32, ""), ("tengah,", 27.62, "box")]),
    (30.46, [("ataupun", 28.47, ""), ("keseluruhan", 29.11, "serif"), ("lubang", 30.10, "")]),
    (31.72, [("semua", 30.46, ""), ("boleh.", 30.92, "")]),
    (33.21, [("Desain", 31.72, ""), ("sangat", 32.10, ""), ("menarik,", 32.47, "box")]),
    (34.17, [("berminat,", 33.21, ""), ("dapatkan", 33.65, "")]),
    (35.09, [("di", 34.17, ""), ("beg kuning.", 34.30, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **paip singki**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=5.49, end=8.68, kicker="01 · DESAIN", title="Desain *terbaru*", icon="star"),
    dict(kind="check", start=8.68, end=13.79, kicker="02 · CUCI", title="Sampai *hujung*",
         items=[("Cuci pinggan", 9.84), ("Cuci singki", 10.72), ("Sampai ke hujung", 11.92)]),
    dict(kind="icon", start=13.79, end=17.79, kicker="03 · JARAK", title="Air lagi *jauh*", icon="wind"),
    dict(kind="check", start=17.79, end=25.42, kicker="04 · PUSING", title="Semua *arah*",
         items=[("Kanan & kiri", 18.97), ("Atas & bawah", 20.34), ("Muncung 360°", 24.52)]),
    dict(kind="check", start=25.42, end=31.72, kicker="05 · ALIRAN", title="Pilih *aliran*",
         items=[("Lubang tengah", 27.62), ("Keseluruhan lubang", 29.11)]),
]
RAIL = dict(start=5.49, end=31.72, steps=[(5.49, "Desain"), (8.68, "Cuci"), (13.79, "Jarak"), (17.79, "Pusing"), (25.42, "Aliran")])
CTA = dict(start=31.72, button_at=32.89,  # klip habis terus selepas "beg kuning" – CTA mula pada "Desain sangat menarik"
           button="Tekan *beg kuning*",
           items=["Desain terbaru, futuristik", "Air pergi lebih jauh", "Pusing 360°", "Pilih aliran air"])
