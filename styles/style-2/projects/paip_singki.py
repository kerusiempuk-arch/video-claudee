# Paip singki fleksibel (Drive 1-8MzIwqtz2IqNgi-bLRygMId2j5RBzAJ)
REMOVE = [
    (7.96, 8.29),   # "okay" selepas "terbaru"
    (9.33, 9.85),   # "okay" selepas "futuristik"
    (10.27, 11.26), # "setakat" (ayat tak habis, ambil "bukan setakat")
    (15.90, 17.44), # "okay, kita dongak nak, di sini" (mula semula)
    (21.82, 22.79), # "okay" (termasuk hujung "-kay")
    (35.28, 36.31), # "keseluruhan" (ulangan pertama)
]
SRC_END = 42.36       # hujung klip (~0.4 s selepas "kuning")
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 34.88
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
    (17.58, [("akan", 16.63, ""), ("lagi", 17.03, ""), ("jauh.", 17.34, "box")]),
    (18.61, [("Boleh", 17.58, ""), ("nak", 18.13, ""), ("pusing", 18.16, "box")]),
    (19.37, [("ke", 18.61, ""), ("kanan,", 18.76, "")]),
    (20.12, [("ke", 19.37, ""), ("kiri,", 19.52, "")]),
    (20.59, [("ke", 20.12, ""), ("atas,", 20.13, "")]),
    (21.33, [("ke", 20.59, ""), ("bawah.", 20.75, "")]),
    (22.54, [("Muncung", 21.33, "box"), ("dia", 21.77, ""), ("ni", 22.00, ""), ("pun,", 22.20, "")]),
    (23.72, [("kita", 22.54, ""), ("boleh", 23.03, ""), ("juga", 23.23, "")]),
    (25.21, [("nak", 23.72, ""), ("pusing", 23.77, ""), ("360°.", 24.31, "serif")]),
    (26.21, [("Kita", 25.21, ""), ("nak", 25.52, ""), ("pilih", 25.82, "box")]),
    (26.81, [("air", 26.21, ""), ("keluar,", 26.35, "")]),
    (28.26, [("ikut", 26.81, ""), ("lubang", 27.11, ""), ("tengah,", 27.41, "box")]),
    (30.25, [("ataupun", 28.26, ""), ("keseluruhan", 28.90, "serif"), ("lubang", 29.89, "")]),
    (31.51, [("semua", 30.25, ""), ("boleh.", 30.71, "")]),
    (33.00, [("Desain", 31.51, ""), ("sangat", 31.89, ""), ("menarik,", 32.26, "box")]),
    (33.96, [("berminat,", 33.00, ""), ("dapatkan", 33.44, "")]),
    (34.88, [("di", 33.96, ""), ("beg kuning.", 34.09, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **paip singki**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=5.49, end=8.68, kicker="01 · DESAIN", title="Desain *terbaru*", icon="star"),
    dict(kind="check", start=8.68, end=13.79, kicker="02 · CUCI", title="Sampai *hujung*",
         items=[("Cuci pinggan", 9.84), ("Cuci singki", 10.72), ("Sampai ke hujung", 11.92)]),
    dict(kind="icon", start=13.79, end=17.58, kicker="03 · JARAK", title="Air lagi *jauh*", icon="wind"),
    dict(kind="check", start=17.58, end=25.21, kicker="04 · PUSING", title="Semua *arah*",
         items=[("Kanan & kiri", 18.76), ("Atas & bawah", 20.13), ("Muncung 360°", 24.31)]),
    dict(kind="check", start=25.21, end=31.51, kicker="05 · ALIRAN", title="Pilih *aliran*",
         items=[("Lubang tengah", 27.41), ("Keseluruhan lubang", 28.90)]),
]
RAIL = dict(start=5.49, end=31.51, steps=[(5.49, "Desain"), (8.68, "Cuci"), (13.79, "Jarak"), (17.58, "Pusing"), (25.21, "Aliran")])
CTA = dict(start=31.51, button_at=32.68,  # klip habis terus selepas "beg kuning" – CTA mula pada "Desain sangat menarik"
           button="Tekan *beg kuning*",
           items=["Desain terbaru, futuristik", "Air pergi lebih jauh", "Pusing 360°", "Pilih aliran air"])
