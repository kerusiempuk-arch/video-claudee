# Bekas makanan tak berkarat, satu set + penutup (Drive 1qghl9_wM91fE-JrZnfhwtYxF3ZF_HMo6)
# Cover: make_cover.py raw.mp4 24.2 --style 2 --kicker "BEKAS · TAK BERKARAT" --title "Bekas *makanan*" --pills "Selamat & bersih,Ada penutup,Satu set" --y 1250
REMOVE = [
    (0.00, 0.16),   # bunyi sebelum "ini"
    (6.20, 6.47),   # dengung "a" sebelum "nak letak ulam-ulaman"
    (8.48, 9.21),   # "aa/okay" selepas "pun boleh"
    (14.12, 14.86), # "haa" sebelum "tak nak guna"
    (15.80, 16.25), # gagap "ma-" sebelum "makanan"
    (20.13, 21.79), # "okay" + bunyi sebelum "agak memang"
]
SRC_END = 27.56       # hujung klip (ketukan selepas "beg kuning" dibisukan dengan AUDIO_END)
TAIL = 1.2
AUDIO_END = 26.52     # selepas "kuning" (25.85–26.46); selepas ni bunyi ketukan "tuk tuk tuk" – dibisukan

END = 22.17
CAPTION_Y = 655

CAPTIONS = [
    (1.14, [("Ini", 0.05, ""), ("macam-macam", 0.25, "box")]),
    (2.00, [("boleh", 1.14, ""), ("letak,", 1.55, "")]),
    (3.03, [("nak", 2.00, ""), ("letak", 2.26, ""), ("budu", 2.69, "serif")]),
    (3.48, [("boleh,", 3.03, "")]),
    (4.60, [("nak", 3.48, ""), ("letak", 3.74, ""), ("sayur", 4.17, "box")]),
    (5.05, [("boleh,", 4.60, "")]),
    (6.31, [("nak", 5.05, ""), ("letak", 5.16, ""), ("ulam-ulaman", 5.52, "serif")]),
    (7.09, [("pun", 6.31, ""), ("boleh.", 6.53, "")]),
    (8.22, [("Dengan", 7.11, ""), ("bekas", 7.91, "box")]),
    (9.39, [("yang", 8.22, ""), ("tak", 8.57, ""), ("berkarat", 8.88, "serif")]),
    (10.01, [("macam", 9.39, ""), ("ni,", 9.63, "")]),
    (11.01, [("dia", 10.01, ""), ("lebih", 10.11, ""), ("selamat,", 10.42, "box")]),
    (11.66, [("lebih", 11.01, ""), ("bersih.", 11.28, "serif")]),
    (12.43, [("Tak", 11.66, ""), ("nak", 11.91, ""), ("guna,", 12.21, "")]),
    (13.80, [("makanan", 12.52, "box"), ("belum", 12.99, ""), ("habis", 13.40, "")]),
    (15.07, [("lagi", 13.80, ""), ("kita", 14.19, ""), ("boleh", 14.42, ""), ("tutup", 14.83, "serif")]),
    (16.40, [("menggunakan", 15.07, ""), ("penutup", 15.75, "box"), ("ni.", 16.15, "")]),
    (17.62, [("Agak", 16.42, ""), ("memang", 16.70, ""), ("sangat", 17.16, "")]),
    (18.72, [("berbaloi", 17.62, "serif"), ("dengan", 18.27, "")]),
    (19.76, [("satu", 18.72, ""), ("set", 18.94, "box"), ("macam", 19.15, ""), ("ni.", 19.43, "")]),
    (20.50, [("Berminat,", 19.76, "")]),
    (20.83, [("klik", 20.50, "")]),
    (22.17, [("beg kuning", 20.83, "serif")]),
]

HOOK = dict(start=0.15, end=2.0, text="review **bekas makanan**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.00, end=7.09, kicker="01 · BOLEH LETAK", title="Macam-*macam*",
         items=[("Budu", 2.69), ("Sayur", 4.17), ("Ulam-ulaman", 5.52)]),
    dict(kind="icon", start=7.11, end=10.01, kicker="02 · TAHAN", title="Tak *berkarat*", icon="shield"),
    dict(kind="check", start=10.01, end=11.64, kicker="03 · SELAMAT", title="Lebih *bersih*",
         items=[("Lebih selamat", 10.42), ("Lebih bersih", 11.28)]),
    dict(kind="check", start=11.66, end=16.40, kicker="04 · PENUTUP", title="Boleh *tutup*",
         items=[("Makanan belum habis", 13.40), ("Tutup guna penutup", 15.75)]),
]
RAIL = dict(start=2.00, end=16.40, steps=[(2.00, "Pelbagai"), (7.11, "Tahan"), (10.01, "Selamat"), (11.66, "Penutup")])
CTA = dict(start=16.42, button_at=19.97,  # mula awal: klip habis sejurus selepas "beg kuning"
           button="Tekan *beg kuning*",
           items=["Macam-macam boleh letak", "Tak berkarat", "Selamat & bersih", "Ada penutup", "Berbaloi satu set"])
