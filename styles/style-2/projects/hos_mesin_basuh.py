# Hos / saluran air buang mesin basuh 3 meter (Drive 1ST5gF0tt-TcqN0TZA2HMqq0ipgZyawlK)
REMOVE = [
    (6.85, 7.56),    # "okay"
    (9.30, 9.86),    # "aa"
    (15.40, 15.98),  # "aa"
    (18.20, 19.09),  # "okay, aa"
    (25.93, 30.24),  # "aa" + "sampai ke lubang air kat hujung, tak payah tunjuk" (diulang dalam ayat penuh)
    (32.85, 33.64),  # "okay, aa"
]
SRC_END = 40.65
TAIL = 1.2
END = 30.46
CAPTION_Y = 655

CAPTIONS = [
    (1.43, [("Ini", 0.12, ""), ("saluran", 0.33, "box"), ("air", 1.10, "")]),
    (2.90, [("buang", 1.43, ""), ("untuk", 2.02, ""), ("mesin basuh", 2.30, "serif")]),
    (3.74, [("rumah", 2.90, ""), ("aku,", 3.21, ""), ("yang", 3.57, "")]),
    (5.68, [("asal,", 3.74, ""), ("dia", 4.32, ""), ("pendek", 4.58, "box"), ("sahaja.", 5.18, "")]),
    (7.04, [("Ini", 5.68, ""), ("aku", 5.92, ""), ("dah", 6.16, ""), ("beli", 6.44, "")]),
    (7.92, [("yang", 6.72, ""), ("baru,", 7.04, "serif"), ("ini,", 7.70, "")]),
    (9.40, [("panjang", 7.92, ""), ("dia", 8.48, ""), ("3 meter.", 8.72, "box")]),
    (10.72, [("Siap", 9.40, ""), ("bagi", 9.72, ""), ("dia", 10.15, ""), ("punya", 10.30, "")]),
    (11.68, [("pengikat", 10.72, "serif"), ("dia,", 11.42, "")]),
    (13.20, [("untuk", 11.68, ""), ("nak", 12.04, ""), ("kemaskan", 12.25, "box"), ("dia,", 12.90, "")]),
    (13.96, [("lagi", 13.20, ""), ("senang.", 13.43, "serif")]),
    (15.60, [("Jadinya", 13.96, ""), ("sebelum", 14.72, ""), ("ni", 15.16, ""), ("tak", 15.35, "")]),
    (17.01, [("sampai", 15.60, ""), ("ke", 16.13, ""), ("lubang", 16.26, "box"), ("air,", 16.76, "")]),
    (18.24, [("setakat", 17.01, ""), ("ni", 17.59, ""), ("sahaja.", 17.84, "serif")]),
    (19.87, [("Jadinya", 18.24, ""), ("aku", 18.99, ""), ("beli", 19.10, ""), ("ni,", 19.44, "")]),
    (20.91, [("aku", 19.87, ""), ("nak", 20.26, ""), ("sambung,", 20.41, "box")]),
    (22.12, [("sampai", 20.91, ""), ("ke", 21.45, ""), ("lubang", 21.60, "")]),
    (23.56, [("air", 22.12, ""), ("kat", 22.55, ""), ("hujung", 22.56, "serif"), ("sana.", 22.98, "")]),
    (24.56, [("Dengan", 23.56, ""), ("ada", 23.92, ""), ("ni,", 24.20, "")]),
    (25.53, [("dalam", 24.56, ""), ("bilik air", 24.97, "box")]),
    (26.42, [("rumah", 25.53, ""), ("aku", 25.94, ""), ("tak", 26.20, "")]),
    (27.76, [("akan", 26.42, ""), ("banjir", 26.75, "serif"), ("lagi.", 27.23, "")]),
    (29.10, [("Berminat", 27.76, ""), ("dapatkan", 28.45, "")]),
    (30.46, [("di", 29.10, ""), ("beg kuning", 29.26, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **saluran air**", x=350, y=860)

CARDS = [
    dict(kind="vs", start=3.74, end=9.40, kicker="MESIN BASUH", old="Pendek", new="3 meter", new_at=8.72),
    dict(kind="check", start=9.40, end=13.96, kicker="01 · PENGIKAT", title="Siap *pengikat*",
         items=[("Siap pengikat", 10.72), ("Senang kemas", 13.43)]),
    dict(kind="check", start=13.96, end=23.56, kicker="02 · SAMBUNG", title="Sampai *lubang air*",
         items=[("Boleh sambung", 20.41), ("Sampai lubang air", 21.60), ("Hujung sana", 22.56)]),
    dict(kind="icon", start=23.56, end=27.76, kicker="03 · BILIK AIR", title="Tak *banjir* lagi", icon="shield"),
]
RAIL = dict(start=3.74, end=27.76, steps=[(3.74, "3 meter"), (9.40, "Pengikat"), (13.96, "Sambung"), (23.56, "Tak banjir")])
CTA = dict(start=27.76, button_at=28.45, button="Tekan *beg kuning*",
           items=["Panjang 3 meter", "Siap pengikat", "Sampai ke lubang air", "Tak banjir lagi"])
