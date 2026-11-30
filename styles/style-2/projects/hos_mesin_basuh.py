# Hos / saluran air buang mesin basuh 3 meter (Drive 1ST5gF0tt-TcqN0TZA2HMqq0ipgZyawlK)
REMOVE = [
    (5.42, 5.64),    # "aa" sebelum "dia pendek"
    (6.85, 7.56),    # "okay"
    (9.30, 9.86),    # "aa"
    (15.40, 15.98),  # "aa"
    (18.20, 19.09),  # "okay, aa"
    (25.93, 31.10),  # "aa" + "sampai ke lubang air kat hujung, tak payah tunjuk. Sampai kat lu–" (diulang dalam ayat penuh)
    (32.85, 33.64),  # "okay, aa"
    (34.31, 34.80),  # "dalam" pertama (diulang)
]
SRC_END = 40.65
TAIL = 1.2
END = 28.89
CAPTION_Y = 655

CAPTIONS = [
    (1.43, [("Ini", 0.12, ""), ("saluran", 0.33, "box"), ("air", 1.10, "")]),
    (2.90, [("buang", 1.43, ""), ("untuk", 2.02, ""), ("mesin basuh", 2.30, "serif")]),
    (3.74, [("rumah", 2.90, ""), ("aku,", 3.21, ""), ("yang", 3.57, "")]),
    (5.46, [("asal,", 3.74, ""), ("dia", 4.26, ""), ("pendek", 4.36, "box"), ("sahaja.", 4.96, "")]),
    (6.82, [("Ini", 5.46, ""), ("aku", 5.70, ""), ("dah", 5.94, ""), ("beli", 6.22, "")]),
    (7.70, [("yang", 6.50, ""), ("baru,", 6.82, "serif"), ("ini,", 7.48, "")]),
    (9.18, [("panjang", 7.70, ""), ("dia", 8.26, ""), ("3 meter.", 8.50, "box")]),
    (10.50, [("Siap", 9.18, ""), ("bagi", 9.50, ""), ("dia", 9.93, ""), ("punya", 10.08, "")]),
    (11.46, [("pengikat", 10.50, "serif"), ("dia,", 11.20, "")]),
    (12.98, [("untuk", 11.46, ""), ("nak", 11.82, ""), ("kemaskan", 12.03, "box"), ("dia,", 12.68, "")]),
    (13.74, [("lagi", 12.98, ""), ("senang.", 13.21, "serif")]),
    (15.38, [("Jadinya", 13.74, ""), ("sebelum", 14.50, ""), ("ni", 14.94, ""), ("tak", 15.13, "")]),
    (16.79, [("sampai", 15.38, ""), ("ke", 15.91, ""), ("lubang", 16.04, "box"), ("air,", 16.54, "")]),
    (18.02, [("setakat", 16.79, ""), ("ni", 17.37, ""), ("sahaja.", 17.62, "serif")]),
    (19.65, [("Jadinya", 18.02, ""), ("aku", 18.77, ""), ("beli", 18.88, ""), ("ni,", 19.22, "")]),
    (20.62, [("aku", 19.65, ""), ("nak", 20.04, ""), ("sambung,", 20.19, "box")]),
    (21.50, [("sampai", 20.66, ""), ("ke", 20.95, ""), ("lubang", 21.05, "")]),
    (22.48, [("air", 21.50, ""), ("kat", 21.65, ""), ("hujung", 21.80, "serif"), ("sana.", 22.10, "")]),
    (23.04, [("Dengan", 22.48, ""), ("ada", 22.84, ""), ("ni,", 23.04, "")]),
    (23.96, [("dalam", 23.04, ""), ("bilik air", 23.40, "box")]),
    (24.85, [("rumah", 23.96, ""), ("aku", 24.37, ""), ("tak", 24.63, "")]),
    (26.19, [("akan", 24.85, ""), ("banjir", 25.18, "serif"), ("lagi.", 25.66, "")]),
    (27.53, [("Berminat", 26.19, ""), ("dapatkan", 26.88, "")]),
    (28.89, [("di", 27.53, ""), ("beg kuning", 27.69, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **saluran air**", x=350, y=860)

CARDS = [
    dict(kind="vs", start=3.74, end=9.18, kicker="MESIN BASUH", old="Pendek", new="3 meter", new_at=8.50),
    dict(kind="check", start=9.18, end=13.74, kicker="01 · PENGIKAT", title="Siap *pengikat*",
         items=[("Siap pengikat", 10.50), ("Senang kemas", 13.21)]),
    dict(kind="check", start=13.74, end=22.48, kicker="02 · SAMBUNG", title="Sampai *lubang air*",
         items=[("Boleh sambung", 20.19), ("Sampai lubang air", 21.05), ("Hujung sana", 21.80)]),
    dict(kind="icon", start=22.48, end=26.19, kicker="03 · BILIK AIR", title="Tak *banjir* lagi", icon="shield"),
]
RAIL = dict(start=3.74, end=26.19, steps=[(3.74, "3 meter"), (9.18, "Pengikat"), (13.74, "Sambung"), (22.48, "Tak banjir")])
CTA = dict(start=26.19, button_at=26.88, button="Tekan *beg kuning*",
           items=["Panjang 3 meter", "Siap pengikat", "Sampai ke lubang air", "Tak banjir lagi"])
