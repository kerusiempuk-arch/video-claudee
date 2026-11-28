# Gergaji Damaskus tidak berkarat (Drive 1QklUmpFJktAgAHqv4d-EdvWuA98ZJI25)
REMOVE = [
    (3.78, 6.60),   # "aa, tengok mata dia. Lain…" (ayat tak habis) + suara lain "assalamualaikum"
    (13.86, 14.25), # "aa"
    (16.03, 16.70), # "aa"
    (21.56, 23.72), # "okey, aa, okey"
    (24.42, 29.84), # "mata dia lain pada lain, okay" (ulangan) + "emm, bermina" (ulangan)
]
SRC_END = 33.3
# Bunyi "aduh/ni" selepas "beg kuning" (sumber 32.65–32.8) dibisukan: selepas build, dalam hf/index.html
# audio vo7 data-duration 2.42 -> 1.75, data-fade-out 0.06 (video & CTA kekal hingga 19.0 s)
TAIL = 0.7
# --- overlay, masa ikut video SELEPAS dipotong
END = 19.00
CAPTION_Y = 655

CAPTIONS = [
    (1.30, [("Gergaji", 0.10, ""), ("Damaskus,", 0.58, "box")]),
    (2.04, [("stainless,", 1.30, "")]),
    (3.04, [("tak", 2.04, ""), ("berkarat.", 2.14, "serif")]),
    (4.00, [("Tengok", 3.04, ""), ("mata", 3.41, "box"), ("dia,", 3.66, "")]),
    (5.00, [("lain pada lain.", 4.00, "serif")]),
    (5.89, [("Siap", 5.00, ""), ("beli", 5.30, ""), ("ni,", 5.60, "")]),
    (7.32, [("siap", 5.89, ""), ("bagi", 6.20, ""), ("sarung", 6.55, "box"), ("lagi.", 7.04, "")]),
    (8.21, [("Pemegang", 7.32, "box"), ("dia,", 7.83, "")]),
    (9.04, [("sangat", 8.21, ""), ("selesa.", 8.61, "serif")]),
    (10.59, [("Nak", 9.04, ""), ("gotong-royong", 9.38, "box")]),
    (11.14, [("taman", 10.20, ""), ("ataupun", 10.59, "")]),
    (12.60, [("nak", 10.85, ""), ("potong", 11.14, ""), ("dahan-dahan", 11.56, "box"), ("pokok.", 12.17, "")]),
    (13.44, [("Kat", 12.60, ""), ("kebun,", 12.78, "serif")]),
    (14.31, [("kat", 13.27, ""), ("sekitar", 13.44, ""), ("rumah,", 13.90, "box")]),
    (14.98, [("sangat", 14.31, ""), ("sesuai.", 14.65, "serif")]),
    (15.76, [("Tak", 14.98, ""), ("berkarat.", 15.15, "box")]),
    (16.63, [("Berminat", 15.76, ""), ("dengan", 16.27, "")]),
    (17.36, [("gergaji", 16.63, "box"), ("ni,", 17.07, "")]),
    (18.10, [("dapatkan", 17.36, ""), ("di", 17.91, "")]),
    (19.00, [("beg kuning.", 18.10, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **gergaji damaskus**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=3.04, end=5.00, kicker="01 · MATA", title="Mata *Damaskus*", icon="star"),
    dict(kind="icon", start=5.00, end=7.32, kicker="02 · SARUNG", title="Siap *sarung*", icon="shield"),
    dict(kind="icon", start=7.32, end=9.04, kicker="03 · PEMEGANG", title="Pegang *selesa*", icon="heart"),
    dict(kind="check", start=9.04, end=14.98, kicker="04 · SESUAI", title="Untuk *kebun*",
         items=[("Gotong-royong taman", 9.38), ("Potong dahan pokok", 11.14), ("Kebun", 12.78), ("Sekitar rumah", 13.44)]),
    dict(kind="icon", start=14.98, end=15.76, kicker="TAHAN", title="Tak *berkarat*", icon="bolt"),
]
RAIL = dict(start=3.04, end=14.98, steps=[(3.04, "Mata"), (5.00, "Sarung"), (7.32, "Pemegang"), (9.04, "Sesuai")])
CTA = dict(start=15.76, button_at=17.36, button="Tekan *beg kuning*",
           items=["Mata Damaskus, lain pada lain", "Siap dengan sarung", "Pemegang selesa", "Tak berkarat"])
