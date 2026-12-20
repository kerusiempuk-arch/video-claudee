# Filter / penapis lubang air bilik mandi (Drive 1n4m2F0V3MeMRw4KlmhtaDzAoGviy5-1b)
# Bina: python3 -I styles/style-2/build.py work/v1/raw.mp4 styles/style-2/projects/filter_lubang_air.py work/v1/hf
# Cover: python3 -I tools/cover/make_cover.py <raw> 28.6 cover.png --style 2 --y 640 --kicker "tampal saja · tapis rambut" --title "Filter *lubang air*" --pills "Rambut tak masuk,Banyak pieces"

REMOVE = [
    (4.33, 5.10),    # "ini si…" (tak jelas / mula semula) -> "bilik mandi, kita buka"
    (8.10, 8.49),    # "okay"
    (16.05, 16.54),  # "aa"
    (18.12, 19.15),  # "aa, ia" (19.15 = mula "rambut", semak sambungan)
]
SRC_END = 31.25
TAIL = 1.2

END = 27.79
CAPTION_Y = 655       # dagu ~y 540, produk paras pinggang (~1200–1500)

CAPTIONS = [
    (1.50, [("Penapis", 0.03, ""), ("ataupun", 0.68, "")]),
    (2.74, [("filter", 1.50, "box"), ("lubang", 1.82, ""), ("air", 2.40, "")]),
    (3.38, [("di", 2.74, ""), ("rumah,", 2.88, "")]),
    (4.22, [("bilik", 3.38, ""), ("mandi.", 3.71, "serif")]),
    (5.08, [("Kita", 4.22, ""), ("buka", 4.45, ""), ("dan", 4.69, ""), ("kita", 4.85, "")]),
    (5.60, [("tampal", 5.08, "box"), ("saja", 5.40, "")]),
    (6.52, [("di", 5.60, ""), ("bilik", 5.85, ""), ("mandi", 6.20, "")]),
    (7.14, [("rumah", 6.52, ""), ("kita.", 6.74, "")]),
    (8.30, [("Rambut", 7.14, "box"), ("ke,", 7.72, "")]),
    (9.54, [("benang", 8.30, "box"), ("ke", 8.80, ""), ("apa-apa", 9.06, "")]),
    (10.30, [("benda,", 9.54, "")]),
    (11.12, [("dia", 10.30, ""), ("takkan", 10.50, ""), ("masuk", 10.70, "serif")]),
    (11.95, [("ke", 11.00, ""), ("dalam", 11.12, ""), ("saluran", 11.45, "")]),
    (12.96, [("air", 11.95, ""), ("rumah", 12.30, ""), ("kita.", 12.55, "")]),
    (13.42, [("Jadinya", 12.96, "")]),
    (14.47, [("rambut", 13.42, "box"), ("ke", 13.80, ""), ("apa semua,", 14.00, "")]),
    (15.62, [("orang", 14.55, ""), ("perempuan", 14.90, "serif"), ("tu", 15.45, "")]),
    (16.05, [("selalu", 15.62, "")]),
    (17.00, [("rambut", 16.05, "box"), ("panjang,", 16.40, "")]),
    (17.78, [("dia", 17.00, ""), ("takkan", 17.15, ""), ("masuk", 17.55, "")]),
    (18.90, [("ke", 17.78, ""), ("dalam", 17.90, ""), ("saluran", 18.15, ""), ("air.", 18.42, "serif")]),
    (19.40, [("Tengok,", 18.90, "")]),
    (20.15, [("banyak", 19.40, ""), ("pieces", 19.70, "box")]),
    (20.90, [("aku", 20.15, ""), ("sekali", 20.33, ""), ("aku", 20.54, ""), ("dapatkan,", 20.69, "")]),
    (21.84, [("aku", 20.90, ""), ("nak", 21.18, ""), ("tampal", 21.38, "box")]),
    (22.80, [("kat", 21.84, ""), ("lubang", 22.08, ""), ("air", 22.50, "")]),
    (24.00, [("rumah", 22.80, ""), ("aku.", 23.30, "")]),
    (24.80, [("Berminat", 24.00, ""), ("dengan", 24.41, "")]),
    (25.90, [("filter", 24.80, "box"), ("lubang", 25.15, ""), ("air ni,", 25.55, "")]),
    (26.40, [("dapatkan", 25.90, ""), ("di", 26.30, "")]),
    (27.79, [("beg kuning", 26.40, "serif")]),
]

HOOK = dict(start=0.15, end=3.38, text="review **filter lubang air**", x=350, y=860)

CARDS = [
    dict(kind="check", start=4.22, end=7.14, kicker="01 · CARA GUNA", title="Buka & *tampal*",
         items=[("Buka", 4.45), ("Tampal saja", 5.08), ("Di bilik mandi", 6.20)]),
    dict(kind="check", start=7.14, end=12.96, kicker="02 · TAPIS", title="Tak masuk *saluran*",
         items=[("Rambut", 7.14), ("Benang", 8.30), ("Apa-apa benda", 9.54)]),
    dict(kind="check", start=12.96, end=18.90, kicker="03 · RAMBUT PANJANG", title="Pun *tak masuk*",
         items=[("Orang perempuan", 14.90), ("Rambut panjang", 16.40), ("Tak masuk saluran", 18.15)]),
    dict(kind="check", start=18.90, end=24.00, kicker="04 · BANYAK PIECES", title="Sekali *dapat banyak*",
         items=[("Banyak pieces", 19.70), ("Sekali dapat", 20.69), ("Tampal di lubang air", 22.08)]),
]
RAIL = dict(start=4.22, end=24.00, steps=[(4.22, "Cara guna"), (7.14, "Tapis"), (12.96, "Rambut panjang"), (18.90, "Banyak pieces")])
CTA = dict(start=24.00, button_at=25.59, button="Tekan *beg kuning*",
           items=["Buka & tampal saja", "Rambut & benang tak masuk", "Banyak pieces sekali dapat"])
