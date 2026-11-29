# Atap nipah (Drive 1logVpWPKtXX82kNbD7iDMHMMT_O96YgT) — Style 2
REMOVE = [
    (1.19, 1.49),    # "aa"
    (3.50, 4.18),    # "okay." (+ "aa")
    (10.15, 11.45),  # "aa gantung pada," — ulangan pertama
    (19.62, 20.60),  # "okay. haa"
]
SRC_END = 27.85
TAIL = 1.2

END = 21.00
CAPTION_Y = 655

CAPTIONS = [
    (1.19, [("Atap", 0.06, ""), ("nipah,", 0.45, "box")]),
    (2.47, [("atap", 1.19, ""), ("ni", 1.55, ""), ("sangat", 1.79, "")]),
    (3.20, [("panjang.", 2.47, "serif")]),
    (4.47, [("Atap", 3.20, ""), ("ni", 3.85, ""), ("3", 4.18, "box")]),
    (4.95, [("meter.", 4.47, "")]),
    (5.69, [("Lebar", 4.95, ""), ("dia", 5.29, "")]),
    (6.88, [("0.5", 5.75, "box"), ("meter.", 6.48, "")]),
    (8.50, [("Sesuai", 6.88, "serif"), ("untuk", 7.62, ""), ("nak", 7.95, ""), ("buat", 8.15, "")]),
    (9.00, [("hiasan,", 8.50, "box")]),
    (10.41, [("gantung", 9.00, ""), ("pada", 9.45, ""), ("serambi", 9.85, "box")]),
    (11.19, [("rumah,", 10.41, "")]),
    (12.48, [("atas", 10.89, ""), ("tingkat,", 11.19, ""), ("atas", 11.73, ""), ("pintu,", 12.05, "box")]),
    (13.44, [("sangat", 12.48, ""), ("sesuai.", 12.94, "serif")]),
    (14.56, [("Ataupun", 13.44, ""), ("nak", 13.83, ""), ("buat", 14.01, ""), ("hiasan", 14.28, "")]),
    (15.21, [("pengantin.", 14.56, "box")]),
    (16.24, [("Dia", 15.21, ""), ("tahan,", 15.39, "box"), ("dia", 15.97, "")]),
    (16.96, [("sangat", 16.24, ""), ("lasak,", 16.59, "serif")]),
    (17.91, [("susah", 16.96, ""), ("nak", 17.29, ""), ("mereput.", 17.45, "box")]),
    (18.80, [("Berminat", 17.96, ""), ("dengan", 18.46, "")]),
    (19.69, [("atap", 18.80, ""), ("nipah", 19.10, "box"), ("ni,", 19.42, "")]),
    (20.29, [("klik", 19.69, ""), ("beg", 20.00, "")]),
    (21.00, [("kuning.", 20.29, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **atap nipah**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.79, end=6.88, kicker="01 · SAIZ", title="Sangat *panjang*",
         items=[("Panjang 3 meter", 4.47), ("Lebar 0.5 meter", 6.48)]),
    dict(kind="check", start=6.88, end=15.21, kicker="02 · SESUAI", title="Untuk *hiasan*",
         items=[("Serambi rumah", 9.85), ("Atas pintu", 12.05), ("Hiasan pengantin", 14.56)]),
    dict(kind="check", start=15.21, end=17.91, kicker="03 · TAHAN", title="Sangat *lasak*",
         items=[("Tahan", 15.39), ("Lasak", 16.59), ("Susah mereput", 17.45)]),
]
RAIL = dict(start=1.79, end=17.91, steps=[(1.79, "Saiz"), (6.88, "Hiasan"), (15.21, "Lasak")])
CTA = dict(start=17.91, button_at=19.69, button="Tekan *beg kuning*",
           items=["Panjang 3 meter", "Hiasan rumah & pengantin", "Tahan & lasak", "Susah mereput"])
