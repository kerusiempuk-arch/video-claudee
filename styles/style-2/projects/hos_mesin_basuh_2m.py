# Hos mesin basuh 2 meter (Drive 1nzYhN-k9meLpOZrtrlZdsBJzVnRRqBif)
# Cover: make_cover.py t=29.2 --y 1400 (3 cip) --kicker "sambung · terus ke lubang air"
REMOVE = [
    (0.00, 0.28),    # senyap di permulaan
    (18.20, 18.74),  # "aa" sebelum "dia siap bagi"
    (23.38, 24.60),  # "okey" selepas "kedai lagi"
]
SRC_END = 31.50
TAIL = 1.2
END = 28.92
CAPTION_Y = 655
# kamera & kepala naik turun: caption ikut bawah dagu (masa SELEPAS potong)
CAPTION_YS = [(0, 780), (4.12, 900), (4.95, 1180), (6.36, 655), (20.95, 770), (22.16, 700), (23.30, 770)]
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.38, [("Hos", 0.09, ""), ("mesin basuh", 0.30, "box")]),
    (3.10, [("yang", 1.38, ""), ("ni", 1.75, ""), ("2 meter.", 2.17, "serif")]),
    (4.12, [("Aku", 3.17, ""), ("nak", 3.40, ""), ("tukar", 3.60, "box")]),
    (4.95, [("yang", 4.12, ""), ("ni", 4.34, ""), ("daripada", 4.51, "")]),
    (6.36, [("yang", 4.95, ""), ("asal", 5.20, "serif"), ("ni.", 5.75, "")]),
    (7.90, [("Sebabnya", 6.36, ""), ("yang", 7.13, ""), ("asal", 7.34, ""), ("ni", 7.72, "")]),
    (9.08, [("dia", 7.90, ""), ("sangat", 8.02, ""), ("pendek.", 8.36, "box")]),
    (11.00, [("Dia", 9.10, ""), ("tak sampai", 9.24, ""), ("ke", 9.65, ""), ("lubang air.", 9.80, "serif")]),
    (12.00, [("Aku", 11.04, ""), ("nak", 11.28, ""), ("tukar", 11.46, ""), ("yang ni,", 11.76, "")]),
    (12.75, [("aku", 12.00, ""), ("nak", 12.20, ""), ("sambung", 12.38, "box")]),
    (13.74, [("bahagian", 12.75, ""), ("belakang", 13.21, "")]),
    (14.70, [("mesin basuh", 13.74, "serif"), ("tu.", 14.30, "")]),
    (15.68, [("Dan", 14.73, ""), ("yang", 14.95, ""), ("hujung", 15.15, ""), ("ni", 15.42, "")]),
    (17.74, [("terus", 15.70, ""), ("masuk", 16.03, ""), ("ke", 16.40, ""), ("lubang air.", 16.78, "box")]),
    (18.78, [("Dia", 17.76, ""), ("siap", 17.95, ""), ("bagi", 18.25, "")]),
    (20.33, [("pengetat", 18.82, "serif"), ("dia", 19.65, ""), ("sekali.", 19.90, "")]),
    (20.95, [("Tak", 20.35, ""), ("payah", 20.52, ""), ("nak", 20.75, "")]),
    (22.14, [("pergi", 20.95, ""), ("beli", 21.15, ""), ("kedai", 21.38, "box"), ("lagi.", 21.68, "")]),
    (23.30, [("Ada", 22.16, ""), ("pelbagai", 22.40, ""), ("saiz", 22.85, "box")]),
    (24.39, [("kepanjangan", 23.30, "serif"), ("dia,", 23.92, "")]),
    (25.20, [("boleh", 24.41, ""), ("pilih.", 24.69, "box")]),
    (26.38, [("Berminat", 25.22, ""), ("dengan", 25.70, "")]),
    (27.35, [("hos", 26.40, ""), ("mesin basuh", 26.60, ""), ("ni,", 27.15, "")]),
    (28.92, [("dapatkan", 27.35, ""), ("di", 27.72, ""), ("beg kuning", 27.88, "serif")]),
]

HOOK = dict(start=0.15, end=3.1, text="review **hos mesin basuh**", x=350, y=1330)

CARDS = [
    dict(kind="vs", start=3.10, end=6.36, kicker="TUKAR HOS", old="Yang asal", new="2 meter", new_at=4.34),
    dict(kind="check", start=6.36, end=11.00, kicker="MASALAH", title="Yang asal *pendek*",
         items=[("Sangat pendek", 8.36), ("Tak sampai lubang air", 9.80)]),
    dict(kind="check", start=11.00, end=17.72, kicker="01 · SAMBUNG", title="Terus ke *lubang air*",
         items=[("Sambung belakang mesin", 13.21), ("Terus masuk lubang air", 16.78)]),
    dict(kind="check", start=17.72, end=22.12, kicker="02 · PENGETAT", title="Diberi *sekali*",
         items=[("Siap pengetat", 18.82), ("Tak payah beli lagi", 21.15)]),
    dict(kind="check", start=22.12, end=25.18, kicker="03 · PILIHAN", title="Pelbagai *panjang*",
         items=[("Pelbagai saiz", 22.85), ("Boleh pilih", 24.69)]),
]
RAIL = dict(start=11.00, end=25.18, side="right", steps=[(11.00, "Sambung"), (17.72, "Pengetat"), (22.12, "Pilihan")])
CTA = dict(start=25.18, button_at=26.40, button="Tekan *beg kuning*",
           items=["Panjang 2 meter", "Terus ke lubang air", "Siap pengetat", "Boleh pilih panjang"])
