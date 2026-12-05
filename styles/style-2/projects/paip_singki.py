# Paip singki fleksibel (Drive 1-8MzIwqtz2IqNgi-bLRygMId2j5RBzAJ)
# RAW = raw_blur.mp4: tulisan banner dikaburkan – scripts/blur-banner.py raw.mp4 raw_blur.mp4 --dark-strip (di main; asal projects/paip_singki_blur_banner.py)
# Cover: make_cover.py raw_blur.mp4 40.5 --style 2 --kicker "DESAIN TERBARU · FUTURISTIK" --title "Paip *singki*" --pills "Pusing 360°,Pilih aliran air" --y 1420
REMOVE = [
    (3.81, 4.38),   # "ha ini" sebelum "paip singki" (owner: buang)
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
END = 34.33
CAPTION_Y = 655

CAPTIONS = [
    (1.54, [("Setiap", 0.03, ""), ("rumah,", 0.58, ""), ("kalau", 1.10, "")]),
    (2.56, [("ada", 1.54, ""), ("singki,", 1.80, "box")]),
    (3.90, [("wajib", 2.56, ""), ("ada", 2.90, ""), ("paip.", 3.20, "serif")]),
    (4.94, [("Paip", 3.90, ""), ("singki.", 4.15, "box")]),
    (6.21, [("Paip", 4.94, ""), ("ni,", 5.26, ""), ("desain", 5.64, "")]),
    (7.08, [("terbaru,", 6.21, "box")]),
    (8.13, [("futuristik.", 7.08, "serif")]),
    (9.12, [("Paip", 8.13, ""), ("ni,", 8.29, ""), ("bukan", 8.50, ""), ("setakat", 8.72, "")]),
    (10.07, [("nak", 9.12, ""), ("cuci", 9.29, ""), ("pinggan,", 9.51, "box")]),
    (11.37, [("kita", 10.07, ""), ("nak", 10.12, ""), ("cuci", 10.17, ""), ("singki,", 10.59, "box")]),
    (12.57, [("sampai", 11.37, ""), ("ke", 11.75, ""), ("hujung", 11.88, "serif"), ("pun", 12.26, "")]),
    (13.24, [("dia", 12.57, ""), ("boleh.", 12.58, "")]),
    (14.43, [("Kita", 13.24, ""), ("dongak", 13.37, "box"), ("ke", 13.79, ""), ("atas,", 13.99, "")]),
    (15.39, [("air", 14.43, ""), ("akan", 14.55, ""), ("jauh,", 14.90, "serif")]),
    (16.08, [("jarak", 15.39, ""), ("air", 15.83, "")]),
    (17.03, [("akan", 16.08, ""), ("lagi", 16.48, ""), ("jauh.", 16.79, "box")]),
    (18.06, [("Boleh", 17.03, ""), ("nak", 17.58, ""), ("pusing", 17.61, "box")]),
    (18.82, [("ke", 18.06, ""), ("kanan,", 18.21, "")]),
    (19.57, [("ke", 18.82, ""), ("kiri,", 18.97, "")]),
    (20.04, [("ke", 19.57, ""), ("atas,", 19.58, "")]),
    (20.78, [("ke", 20.04, ""), ("bawah.", 20.20, "")]),
    (21.99, [("Muncung", 20.78, "box"), ("dia", 21.22, ""), ("ni", 21.45, ""), ("pun,", 21.65, "")]),
    (23.17, [("kita", 21.99, ""), ("boleh", 22.48, ""), ("juga", 22.68, "")]),
    (24.66, [("nak", 23.17, ""), ("pusing", 23.22, ""), ("360°.", 23.76, "serif")]),
    (25.66, [("Kita", 24.66, ""), ("nak", 24.97, ""), ("pilih", 25.27, "box")]),
    (26.26, [("air", 25.66, ""), ("keluar,", 25.80, "")]),
    (27.71, [("ikut", 26.26, ""), ("lubang", 26.56, ""), ("tengah,", 26.86, "box")]),
    (29.70, [("ataupun", 27.71, ""), ("keseluruhan", 28.35, "serif"), ("lubang", 29.34, "")]),
    (30.96, [("semua", 29.70, ""), ("boleh.", 30.16, "")]),
    (32.45, [("Desain", 30.96, ""), ("sangat", 31.34, ""), ("menarik,", 31.71, "box")]),
    (33.41, [("berminat,", 32.45, ""), ("dapatkan", 32.89, "")]),
    (34.33, [("di", 33.41, ""), ("beg kuning.", 33.54, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **paip singki**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=4.94, end=8.13, kicker="01 · DESAIN", title="Desain *terbaru*", icon="star"),
    dict(kind="check", start=8.13, end=13.24, kicker="02 · CUCI", title="Sampai *hujung*",
         items=[("Cuci pinggan", 9.29), ("Cuci singki", 10.17), ("Sampai ke hujung", 11.37)]),
    dict(kind="icon", start=13.24, end=17.03, kicker="03 · JARAK", title="Air lagi *jauh*", icon="wind"),
    dict(kind="check", start=17.03, end=24.66, kicker="04 · PUSING", title="Semua *arah*",
         items=[("Kanan & kiri", 18.21), ("Atas & bawah", 19.58), ("Muncung 360°", 23.76)]),
    dict(kind="check", start=24.66, end=30.96, kicker="05 · ALIRAN", title="Pilih *aliran*",
         items=[("Lubang tengah", 26.86), ("Keseluruhan lubang", 28.35)]),
]
RAIL = dict(start=4.94, end=30.96, steps=[(4.94, "Desain"), (8.13, "Cuci"), (13.24, "Jarak"), (17.03, "Pusing"), (24.66, "Aliran")])
CTA = dict(start=30.96, button_at=32.13,  # klip habis terus selepas "beg kuning" – CTA mula pada "Desain sangat menarik"
           button="Tekan *beg kuning*",
           items=["Desain terbaru, futuristik", "Air pergi lebih jauh", "Pusing 360°", "Pilih aliran air"])
