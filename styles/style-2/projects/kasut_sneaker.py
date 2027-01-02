# Kasut sneaker (Drive 15_YWyQPiULAwjCm2xWeOdveGgfSeVA0i)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.0, 0.72),      # "okey, aa"
    (1.69, 3.36),     # "okey, kasut ni sap…" (ayat tak habis – owner minta buang)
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
END = 25.67
CAPTION_YS = [(0, 885), (1.00, 760), (2.38, 680), (4.09, 610), (4.68, 540), (7.85, 480), (10.60, 540), (11.60, 740), (14.80, 740), (16.72, 620), (18.15, 650), (19.74, 770), (22.58, 740)]
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.00, [("Kasut", 0.03, ""), ("sneaker,", 0.41, "box")]),
    (2.38, [("untuk", 1.05, ""), ("santai-santai,", 1.30, "serif")]),
    (3.32, [("untuk", 2.41, ""), ("jalan-jalan,", 2.65, "box")]),
    (4.09, [("lepak", 3.34, ""), ("bersama", 3.63, "")]),
    (4.68, [("kawan-kawan,", 4.10, "")]),
    (5.47, [("sangat", 4.71, ""), ("sesuai.", 5.10, "serif")]),
    (6.48, [("Dia", 5.49, ""), ("lembut", 5.65, "box"), ("sahaja,", 6.00, "")]),
    (7.85, [("pakai", 6.50, ""), ("je,", 6.70, ""), ("sarung", 6.94, "box"), ("sahaja.", 7.32, "")]),
    (8.60, [("Ni", 7.87, ""), ("dia", 8.02, ""), ("bergetah", 8.20, "box")]),
    (9.52, [("kat", 8.61, ""), ("tepi", 8.86, ""), ("ni,", 9.15, "")]),
    (10.60, [("dia", 9.54, ""), ("tak", 9.70, ""), ("ketat", 9.91, "box"), ("sangat.", 10.20, "")]),
    (11.60, [("Dia", 10.61, ""), ("fleksibel.", 10.79, "serif")]),
    (13.55, [("Pakai,", 11.61, ""), ("kaki", 12.07, ""), ("lebih", 12.35, ""), ("selesa,", 12.79, "serif")]),
    (14.80, [("lebih", 13.60, ""), ("meyakinkan.", 13.90, "")]),
    (15.90, [("Span", 14.82, "box"), ("kat", 15.09, ""), ("dalam", 15.31, ""), ("ni,", 15.60, "")]),
    (16.72, [("kita", 15.93, ""), ("boleh", 16.10, ""), ("buka,", 16.44, "box")]),
    (18.15, [("sekiranya", 16.74, ""), ("kita", 17.33, ""), ("nak", 17.56, ""), ("cuci.", 17.79, "serif")]),
    (19.74, [("Tapak", 18.20, ""), ("dia", 18.55, ""), ("anti-grip.", 18.99, "box")]),   # SAHKAN sebutan
    (21.20, [("Jalan", 19.76, ""), ("permukaan", 20.07, ""), ("basah,", 20.82, "box")]),
    (22.58, [("permukaan", 21.23, ""), ("licin,", 21.90, "box")]),
    (23.77, [("kita", 22.60, ""), ("lebih", 22.80, ""), ("yakin.", 23.20, "serif")]),
    (24.23, [("Berminat,", 23.79, "")]),
    (25.67, [("dapatkan", 24.25, ""), ("di", 24.62, ""), ("beg kuning", 24.74, "serif")]),
]

HOOK = dict(start=0.15, end=1.90, text="review **kasut sneaker**", x=350, y=1310)

CARDS = [
    dict(kind="check", start=1.92, end=5.47, kicker="01 · SESUAI", title="Sangat *sesuai*",
         items=[("Santai-santai", 2.05), ("Jalan-jalan", 2.65), ("Lepak bersama kawan", 3.34)]),
    dict(kind="check", start=5.47, end=7.85, kicker="02 · PAKAI", title="Sarung *sahaja*",
         items=[("Lembut sahaja", 5.65), ("Pakai, sarung sahaja", 6.70)]),
    dict(kind="check", start=7.85, end=11.60, kicker="03 · GETAH", title="Bergetah *kat tepi*",
         items=[("Getah kat tepi", 8.20), ("Tak ketat sangat", 9.70), ("Fleksibel", 10.79)]),
    dict(kind="icon", start=11.60, end=14.80, kicker="04 · SELESA", title="Lebih *selesa*", icon="heart"),
    dict(kind="check", start=14.80, end=18.18, kicker="05 · SPAN", title="Boleh *buka*",
         items=[("Span kat dalam", 15.09), ("Boleh buka & cuci", 16.44)]),
    dict(kind="check", start=18.18, end=22.58, kicker="06 · TAPAK", title="Lebih *yakin*",
         items=[("Permukaan basah", 20.07), ("Permukaan licin", 21.23)]),
]
RAIL = dict(start=1.92, end=22.58, steps=[(1.92, "Sesuai"), (5.47, "Sarung"), (7.85, "Getah"), (11.60, "Selesa"), (14.80, "Span"), (18.18, "Tapak")])
CTA = dict(start=22.58, button_at=23.45, button="Tekan *beg kuning*",
           items=["Lembut & fleksibel", "Span boleh buka & cuci", "Lebih selesa, lebih yakin"])
