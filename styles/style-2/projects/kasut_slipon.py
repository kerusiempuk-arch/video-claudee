# Kasut slip-on hitam lelaki (Drive 1BLVKrv8IMu_EzPqFWBMLoo37kv0PPdVw)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.0, 0.86),      # "okey, aa"
    (2.16, 2.345),    # "aa" sebelum "special"
    (7.50, 8.41),     # "okey, aa"
    (11.87, 12.91),   # "okey, aa"
    (17.42, 17.93),   # "aa"
]
SRC_END = 24.15
TAIL = 1.2
# muka gelap bawah matahari, baju dah terang
BRIGHTEN = {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05}

# --- overlay, masa ikut video SELEPAS dipotong
END = 19.41
CAPTION_YS = [(0, 650), (1.29, 710), (2.53, 728), (3.72, 690), (6.28, 780), (6.95, 850), (8.18, 760), (8.90, 670),
              (9.72, 570), (10.50, 540), (13.55, 600)]
CAPTION_Y_CTA = "below"
CARD_TOP = 880   # kad di dada: kasut dipegang rendah (~1200-1700) tak tertutup

CAPTIONS = [
    (1.29, [("Kasut", 0.03, ""), ("untuk", 0.40, ""), ("lelaki,", 0.66, "box")]),
    (2.51, [("special", 1.31, "serif"), ("kasut", 1.79, ""), ("ni,", 2.14, "")]),
    (3.70, [("pakai", 2.53, ""), ("jalan-jalan", 2.78, "box"), ("boleh.", 3.36, "")]),
    (5.02, [("Pakai", 3.72, ""), ("untuk", 4.03, ""), ("pergi", 4.33, ""), ("kerja,", 4.68, "box")]),
    (6.26, [("pergi", 5.04, ""), ("pejabat", 5.38, "box"), ("pun", 5.77, ""), ("boleh.", 5.95, "")]),
    (6.93, [("Kalau", 6.28, ""), ("kotor,", 6.58, "")]),
    (7.58, [("berdebu,", 6.95, "")]),
    (8.16, [("kita", 7.60, ""), ("boleh", 7.85, "")]),
    (8.88, [("polish", 8.18, "box"), ("balik,", 8.50, "")]),
    (9.70, [("dia", 8.90, ""), ("akan", 9.07, ""), ("berkilat.", 9.28, "serif")]),
    (10.48, [("Tapak", 9.74, ""), ("dia,", 10.15, "")]),
    (11.46, [("anti-slip.", 10.68, "serif")]),
    (12.58, [("Permukaan", 11.56, ""), ("basah,", 12.11, "box")]),
    (13.53, [("permukaan", 12.60, ""), ("licin,", 13.23, "box")]),
    (14.95, [("pakai", 13.58, ""), ("lebih", 14.12, ""), ("selamat,", 14.42, "box")]),
    (15.64, [("lebih", 14.97, ""), ("yakin.", 15.29, "serif")]),
    (16.38, [("Harga", 15.68, ""), ("memang", 16.00, "")]),
    (17.62, [("sangat", 16.50, ""), ("berbaloi.", 16.84, "box")]),
    (18.10, [("Berminat,", 17.66, "")]),
    (19.41, [("klik", 18.12, ""), ("beg kuning", 18.40, "serif")]),
]

HOOK = dict(start=0.15, end=2.45, text="review **kasut lelaki**", x=330, y=880)

CARDS = [
    dict(kind="check", start=2.53, end=6.26, kicker="01 · SESUAI", title="Jalan & *kerja*", top=925,
         items=[("Jalan-jalan", 2.78), ("Pergi kerja", 4.33), ("Pergi pejabat", 5.04)]),
    dict(kind="check", start=6.28, end=9.70, kicker="02 · KOTOR?", title="Polish *balik*", top=1500,
         items=[("Kotor berdebu", 6.58), ("Boleh polish balik", 7.85), ("Dia akan berkilat", 8.90)]),
    dict(kind="check", start=9.74, end=13.53, kicker="03 · TAPAK", title="Tapak *anti-slip*", top=760,
         items=[("Permukaan basah", 11.56), ("Permukaan licin", 12.60)]),
    dict(kind="icon", start=13.58, end=15.64, kicker="04 · SELAMAT", title="Lebih *yakin*", icon="shield"),
]
RAIL = dict(start=2.53, end=15.64, steps=[(2.53, "Sesuai"), (6.28, "Polish"), (9.74, "Anti-slip"), (13.58, "Selamat")])
CTA = dict(start=15.68, button_at=17.2, button="Tekan *beg kuning*",
           items=["Jalan-jalan & pergi kerja", "Tapak anti-slip", "Harga sangat berbaloi"])
# Cover: make_cover.py raw.mp4 22.1 cover.png --style 2 --kicker "jalan · kerja · pejabat" --title "Kasut *lelaki*" --pills "Tapak anti-slip,Boleh polish" --y 580 --bright 0.06
