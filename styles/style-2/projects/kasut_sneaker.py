# Kasut sneaker (Drive 15_YWyQPiULAwjCm2xWeOdveGgfSeVA0i)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.0, 0.72),      # "okey, aa"
    (1.69, 1.90),     # "okey"
    (7.90, 8.105),    # "okey" melekat pada "dia"
    (9.06, 9.66),     # "aa"
    (11.08, 12.13),   # "okey, aa" melekat pada "ni"
    (13.80, 14.85),   # "okey, aa" melekat pada "dia"
    (15.92, 16.125),  # "okey" melekat pada "dia"
    (17.00, 20.30),   # "okey, pakai" (ulangan pertama) + senyap
    (26.95, 27.58),   # "okey"
]
SRC_END = 35.2
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 27.05
CAPTION_YS = [(0, 885), (2.40, 760), (3.78, 680), (5.49, 610), (6.08, 540), (9.25, 480), (12.00, 540), (13.00, 740), (16.20, 740), (18.12, 620), (19.55, 650), (21.14, 770), (23.98, 740)]
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.00, [("Kasut", 0.03, ""), ("sneaker,", 0.41, "box")]),
    (2.42, [("kasut", 1.00, ""), ("ni", 1.30, ""), ("untuk", 1.84, "")]),
    (3.78, [("santai-santai,", 2.45, "serif")]),
    (4.72, [("untuk", 3.81, ""), ("jalan-jalan,", 4.05, "box")]),
    (5.49, [("lepak", 4.74, ""), ("bersama", 5.03, "")]),
    (6.08, [("kawan-kawan,", 5.50, "")]),
    (6.87, [("sangat", 6.11, ""), ("sesuai.", 6.50, "serif")]),
    (7.88, [("Dia", 6.89, ""), ("lembut", 7.05, "box"), ("sahaja,", 7.40, "")]),
    (9.25, [("pakai", 7.90, ""), ("je,", 8.10, ""), ("sarung", 8.34, "box"), ("sahaja.", 8.72, "")]),
    (10.00, [("Ni", 9.27, ""), ("dia", 9.42, ""), ("bergetah", 9.60, "box")]),
    (10.92, [("kat", 10.01, ""), ("tepi", 10.26, ""), ("ni,", 10.55, "")]),
    (12.00, [("dia", 10.94, ""), ("tak", 11.10, ""), ("ketat", 11.31, "box"), ("sangat.", 11.60, "")]),
    (13.00, [("Dia", 12.01, ""), ("fleksibel.", 12.19, "serif")]),
    (14.95, [("Pakai,", 13.01, ""), ("kaki", 13.47, ""), ("lebih", 13.75, ""), ("selesa,", 14.19, "serif")]),
    (16.20, [("lebih", 15.00, ""), ("meyakinkan.", 15.30, "")]),
    (17.30, [("Span", 16.22, "box"), ("kat", 16.49, ""), ("dalam", 16.71, ""), ("ni,", 17.00, "")]),
    (18.12, [("kita", 17.33, ""), ("boleh", 17.50, ""), ("buka,", 17.84, "box")]),
    (19.55, [("sekiranya", 18.14, ""), ("kita", 18.73, ""), ("nak", 18.96, ""), ("cuci.", 19.19, "serif")]),
    (21.14, [("Tapak", 19.60, ""), ("dia", 19.95, ""), ("anti-grip.", 20.39, "box")]),   # SAHKAN sebutan
    (22.60, [("Jalan", 21.16, ""), ("permukaan", 21.47, ""), ("basah,", 22.22, "box")]),
    (23.98, [("permukaan", 22.63, ""), ("licin,", 23.30, "box")]),
    (25.17, [("kita", 24.00, ""), ("lebih", 24.20, ""), ("yakin.", 24.60, "serif")]),
    (25.63, [("Berminat,", 25.19, "")]),
    (27.05, [("dapatkan", 25.65, ""), ("di", 26.02, ""), ("beg kuning", 26.14, "serif")]),
]

HOOK = dict(start=0.15, end=2.38, text="review **kasut sneaker**", x=350, y=1310)

CARDS = [
    dict(kind="check", start=2.40, end=6.87, kicker="01 · SESUAI", title="Sangat *sesuai*",
         items=[("Santai-santai", 2.60), ("Jalan-jalan", 4.05), ("Lepak bersama kawan", 4.74)]),
    dict(kind="check", start=6.87, end=9.25, kicker="02 · PAKAI", title="Sarung *sahaja*",
         items=[("Lembut sahaja", 7.05), ("Pakai, sarung sahaja", 8.10)]),
    dict(kind="check", start=9.25, end=13.00, kicker="03 · GETAH", title="Bergetah *kat tepi*",
         items=[("Getah kat tepi", 9.60), ("Tak ketat sangat", 11.10), ("Fleksibel", 12.19)]),
    dict(kind="icon", start=13.00, end=16.20, kicker="04 · SELESA", title="Lebih *selesa*", icon="heart"),
    dict(kind="check", start=16.20, end=19.58, kicker="05 · SPAN", title="Boleh *buka*",
         items=[("Span kat dalam", 16.49), ("Boleh buka & cuci", 17.84)]),
    dict(kind="check", start=19.58, end=23.98, kicker="06 · TAPAK", title="Lebih *yakin*",
         items=[("Permukaan basah", 21.47), ("Permukaan licin", 22.63)]),
]
RAIL = dict(start=2.40, end=23.98, steps=[(2.40, "Sesuai"), (6.87, "Sarung"), (9.25, "Getah"), (13.00, "Selesa"), (16.20, "Span"), (19.58, "Tapak")])
CTA = dict(start=23.98, button_at=24.85, button="Tekan *beg kuning*",
           items=["Lembut & fleksibel", "Span boleh buka & cuci", "Lebih selesa, lebih yakin"])
