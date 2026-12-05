# Mainan blok (Drive 1lcJcEkyiJUJxDFdiq0IMrrALWP0GQRrM) — Style 2
REMOVE = [
    (4.70, 5.49),    # "okay. Aa,"
    (7.25, 9.45),    # ulangan "anak-anak akan kurang" (ambil take kedua)
    (14.00, 14.74),  # "okay"
    (20.00, 21.29),  # "okay. Ah,"
    (22.25, 22.88),  # "aa ini"
    (25.95, 27.02),  # "aa,"
    (29.06, 29.77),  # "aa,"
]
SRC_END = 38.4
TAIL = 1.2
AUDIO_END = 37.7

END = 29.14
CAPTION_Y = 655
CAPTIONS = [
    (1.08, [("Banyak", 0.02, ""), ("manfaat", 0.54, "box")]),
    (2.54, [("sebenarnya", 1.08, ""), ("dengan", 2.00, ""), ("bagi", 2.33, "")]),
    (3.31, [("mainan", 2.54, ""), ("blok", 2.87, "serif"), ("ni", 3.09, "")]),
    (4.00, [("ke", 3.31, ""), ("anak-anak.", 3.36, "")]),
    (5.33, [("Nombor", 4.00, ""), ("satu,", 4.35, ""), ("ya", 4.77, ""), ("kita", 4.98, "")]),
    (6.54, [("boleh", 5.33, ""), ("nampak", 5.54, ""), ("anak-anak", 6.00, "")]),
    (7.14, [("akan", 6.54, ""), ("kurang", 6.78, "")]),
    (8.14, [("bermain", 7.14, ""), ("telefon", 7.59, "box")]),
    (9.17, [("dan", 8.14, ""), ("juga", 8.41, ""), ("akan", 8.94, "")]),
    (10.34, [("kurang", 9.17, ""), ("menonton", 9.45, ""), ("TV.", 10.00, "box")]),
    (11.12, [("Dengan", 10.34, ""), ("bagi", 10.56, ""), ("benda", 10.70, ""), ("ni,", 10.84, "")]),
    (12.02, [("anak-anak", 11.12, ""), ("dia", 11.62, ""), ("akan", 11.79, "")]),
    (12.99, [("jadi", 12.02, ""), ("lebih", 12.25, ""), ("fokus,", 12.53, "box")]),
    (14.14, [("pemikiran", 12.99, ""), ("dia", 13.50, ""), ("pun", 13.67, ""), ("akan", 13.84, "")]),
    (15.17, [("jadi", 14.14, ""), ("lebih", 14.28, ""), ("kreatif", 14.61, "serif")]),
    (16.01, [("Macam-macam", 15.17, ""), ("boleh", 15.55, ""), ("buat.", 15.80, "")]),
    (17.00, [("Anak", 16.01, ""), ("aku", 16.20, ""), ("buat", 16.35, ""), ("rumah.", 16.55, "box")]),
    (17.84, [("Sebelum", 17.00, ""), ("ni,", 17.49, "")]),
    (18.83, [("dia", 17.84, ""), ("buat", 18.05, ""), ("kapal,", 18.34, "box")]),
    (20.04, [("dia", 18.83, ""), ("buat", 19.04, ""), ("bangunan,", 19.33, "box")]),
    (20.89, [("dia", 20.04, ""), ("buat", 20.31, ""), ("roket", 20.59, "box")]),
    (22.18, [("dan", 20.89, ""), ("macam-macam", 21.14, ""), ("lagi", 21.90, "")]),
    (23.00, [("boleh", 22.18, ""), ("buat.", 22.53, "")]),
    (24.47, [("Berminat", 23.00, ""), ("dengan", 23.54, ""), ("mainan", 24.01, "")]),
    (26.31, [("Ninjago", 24.47, "serif"), ("block", 25.23, ""), ("series", 25.54, ""), ("ni", 26.01, "")]),
    (27.14, [("dapatkan", 26.31, ""), ("di", 26.86, "")]),
    (29.14, [("beg kuning", 27.14, "serif")]),
]
HOOK = dict(start=0.15, end=3.3, text="review **mainan blok**", x=350, y=860)
CARDS = [
    dict(kind="check", start=4.0, end=10.34, kicker="01 · KURANG GAJET", title="Kurang *skrin*",
         items=[("Kurang main telefon", 7.59), ("Kurang tonton TV", 10.00)]),
    dict(kind="check", start=10.34, end=15.17, kicker="02 · MINDA", title="Fokus & *kreatif*",
         items=[("Lebih fokus", 12.53), ("Lebih kreatif", 14.61)]),
    dict(kind="check", start=15.17, end=23.0, kicker="03 · KREATIF", title="Macam-macam *boleh buat*",
         items=[("Rumah", 16.55), ("Kapal & bangunan", 19.33), ("Roket", 20.59)]),
]
RAIL = dict(start=4.0, end=23.0, steps=[(4.0, "Gajet"), (10.34, "Fokus"), (15.17, "Kreatif")])
CTA = dict(start=23.0, button_at=26.86, button="Tekan *beg kuning*",
           items=["Kurang telefon & TV", "Lebih fokus & kreatif", "Bina rumah, kapal, roket"])
