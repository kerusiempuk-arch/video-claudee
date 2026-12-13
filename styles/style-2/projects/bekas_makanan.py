# Bekas makanan tak berkarat, satu set + penutup (Drive 1qghl9_wM91fE-JrZnfhwtYxF3ZF_HMo6)
REMOVE = [
    (0.00, 0.16),   # bunyi sebelum "ini"
    (8.48, 9.16),   # "aa/okay" selepas "pun boleh"
    (14.12, 14.86), # "haa" sebelum "tak nak guna"
    (20.13, 21.79), # "okay" + bunyi sebelum "agak memang"
]
SRC_END = 27.56       # hujung klip (ketukan selepas "beg kuning" dibisukan dengan AUDIO_END)
TAIL = 1.2
AUDIO_END = 26.52     # selepas "kuning" (25.85–26.46); selepas ni bunyi ketukan "tuk tuk tuk" – dibisukan

END = 22.72
CAPTION_Y = 655

CAPTIONS = [
    (1.14, [("Ini", 0.05, ""), ("macam-macam", 0.25, "box")]),
    (2.00, [("boleh", 1.14, ""), ("letak,", 1.55, "")]),
    (3.03, [("nak", 2.00, ""), ("letak", 2.26, ""), ("budu", 2.69, "serif")]),
    (3.48, [("boleh,", 3.03, "")]),
    (4.60, [("nak", 3.48, ""), ("letak", 3.74, ""), ("sayur", 4.17, "box")]),
    (5.21, [("boleh,", 4.60, "")]),
    (6.47, [("nak", 5.21, ""), ("letak", 5.32, ""), ("ulam-ulaman", 5.68, "serif")]),
    (7.30, [("pun", 6.47, ""), ("boleh.", 6.69, "")]),
    (8.43, [("Dengan", 7.32, ""), ("bekas", 8.12, "box")]),
    (9.60, [("yang", 8.43, ""), ("tak", 8.78, ""), ("berkarat", 9.09, "serif")]),
    (10.22, [("macam", 9.60, ""), ("ni,", 9.84, "")]),
    (11.22, [("dia", 10.22, ""), ("lebih", 10.32, ""), ("selamat,", 10.63, "box")]),
    (11.87, [("lebih", 11.22, ""), ("bersih.", 11.49, "serif")]),
    (12.98, [("Tak", 11.87, ""), ("nak", 12.12, ""), ("guna,", 12.42, "")]),
    (14.35, [("makanan", 12.98, "box"), ("belum", 13.54, ""), ("habis", 13.95, "")]),
    (15.62, [("lagi", 14.35, ""), ("kita", 14.74, ""), ("boleh", 14.97, ""), ("tutup", 15.38, "serif")]),
    (16.95, [("menggunakan", 15.62, ""), ("penutup", 16.30, "box"), ("ni.", 16.70, "")]),
    (18.17, [("Agak", 16.97, ""), ("memang", 17.25, ""), ("sangat", 17.71, "")]),
    (19.27, [("berbaloi", 18.17, "serif"), ("dengan", 18.82, "")]),
    (20.31, [("satu", 19.27, ""), ("set", 19.49, "box"), ("macam", 19.70, ""), ("ni.", 19.98, "")]),
    (21.05, [("Berminat,", 20.31, "")]),
    (21.38, [("klik", 21.05, "")]),
    (22.72, [("beg kuning", 21.38, "serif")]),
]

HOOK = dict(start=0.15, end=2.0, text="review **bekas makanan**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.00, end=7.30, kicker="01 · BOLEH LETAK", title="Macam-*macam*",
         items=[("Budu", 2.69), ("Sayur", 4.17), ("Ulam-ulaman", 5.68)]),
    dict(kind="icon", start=7.32, end=10.22, kicker="02 · TAHAN", title="Tak *berkarat*", icon="shield"),
    dict(kind="check", start=10.22, end=11.85, kicker="03 · SELAMAT", title="Lebih *bersih*",
         items=[("Lebih selamat", 10.63), ("Lebih bersih", 11.49)]),
    dict(kind="check", start=11.87, end=16.95, kicker="04 · PENUTUP", title="Boleh *tutup*",
         items=[("Makanan belum habis", 13.95), ("Tutup guna penutup", 16.30)]),
]
RAIL = dict(start=2.00, end=16.95, steps=[(2.00, "Pelbagai"), (7.32, "Tahan"), (10.22, "Selamat"), (11.87, "Penutup")])
CTA = dict(start=16.97, button_at=20.52,  # mula awal: klip habis sejurus selepas "beg kuning"
           button="Tekan *beg kuning*",
           items=["Macam-macam boleh letak", "Tak berkarat", "Selamat & bersih", "Ada penutup", "Berbaloi satu set"])
