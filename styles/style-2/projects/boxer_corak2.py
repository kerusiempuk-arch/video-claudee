# Boxer lelaki bercorak, kain lembut & pengaliran udara (Drive 1Ta879fPZwt8mV4QmB8UK7sdzIYlVBTtB)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (5.26, 7.22),    # "terutama sekali kaum laki" pertama – diulang lepas tu
    (8.88, 10.40),   # "okey" + "haa" sebelum "kain"
    (11.84, 15.30),  # "okey" + "pakaian ni pengaliran udara" pertama – diulang lepas tu
    (21.28, 22.16),  # "okey" selepas "tak ketat sangat"
]
SRC_END = 26.2
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 18.14
CAPTION_Y = 655
CAPTION_YS = [(0, 745), (5.28, 655)]   # dagu rendah masa mula
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.30, [("Zaman", 0.24, ""), ("sekarang", 0.50, ""), ("ni,", 1.03, "")]),
    (2.12, [("jarang", 1.33, "serif"), ("orang", 1.84, "")]),
    (3.10, [("pakai", 2.13, ""), ("spender.", 2.50, "box")]),
    (4.28, [("Kebanyakan", 3.12, ""), ("orang", 3.86, "")]),
    (5.28, [("pakai", 4.30, ""), ("boxer.", 4.68, "box")]),
    (6.34, [("Terutama", 5.31, ""), ("sekali", 5.82, "")]),
    (6.94, [("kaum", 6.36, ""), ("lelaki.", 6.60, "serif")]),
    (8.38, [("Kain", 6.96, ""), ("dia", 7.30, ""), ("sangat", 7.58, ""), ("lembut.", 7.88, "box")]),
    (10.03, [("Bahagian", 8.42, ""), ("untuk", 8.98, ""), ("pakaian", 9.36, ""), ("ni,", 9.85, "")]),
    (11.47, [("pengaliran", 10.05, "serif"), ("udara", 10.78, "")]),
    (12.08, [("lebih", 11.49, ""), ("lancar,", 11.72, "box")]),
    (12.97, [("lebih", 12.10, ""), ("sihat.", 12.40, "box")]),
    (14.12, [("Dia", 13.00, ""), ("tak", 13.25, ""), ("ketat", 13.40, "serif"), ("sangat.", 13.72, "")]),
    (15.37, [("Getah", 14.14, ""), ("dia", 14.50, ""), ("pun", 14.74, ""), ("selesa,", 14.93, "box")]),
    (16.33, [("elastik.", 15.40, "serif")]),
    (17.20, [("Berminat?", 16.35, ""), ("Dapatkan", 16.72, "")]),
    (18.14, [("di", 17.22, ""), ("beg kuning.", 17.35, "serif")]),
]

HOOK = dict(start=0.15, end=2.95, text="review **boxer lelaki**", x=350, y=1500)   # bawah boxer

CARDS = [
    dict(kind="vs", start=3.0, end=6.88, kicker="ZAMAN SEKARANG", old="Spender", new="Boxer", new_at=4.68),
    dict(kind="icon", start=6.88, end=8.36, kicker="01 · KAIN", title="Sangat *lembut*", icon="heart"),
    dict(kind="check", start=8.36, end=12.95, kicker="02 · UDARA", title="Pengaliran *udara*",
         items=[("Lebih lancar", 11.72), ("Lebih sihat", 12.40)]),
    dict(kind="check", start=12.95, end=15.35, kicker="03 · SELESA", title="Tak *ketat*",
         items=[("Tak ketat sangat", 13.40), ("Getah pun selesa", 14.93)]),
]
RAIL = dict(start=6.88, end=15.35, label_x=[124, 690, 96], steps=[(6.88, "Kain"), (8.36, "Udara"), (12.95, "Selesa")])
CTA = dict(start=15.35, button_at=15.75, button="Tekan *beg kuning*",
           items=["Kain sangat lembut", "Pengaliran udara lancar", "Tak ketat sangat", "Getah selesa, elastik"])
