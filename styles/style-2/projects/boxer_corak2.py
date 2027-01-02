# Boxer lelaki bercorak, kain lembut & pengaliran udara (Drive 1Ta879fPZwt8mV4QmB8UK7sdzIYlVBTtB)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (5.26, 7.22),    # "terutama sekali kaum laki" pertama – diulang lepas tu
    (9.12, 10.28),   # "okey" + "haa" sebelum "kain" (8.96-9.12 = "-ki" dari "lelaki", kekal)
    (11.84, 15.30),  # "okey" + "pakaian ni pengaliran udara" pertama – diulang lepas tu
    (21.28, 22.16),  # "okey" selepas "tak ketat sangat"
]
SRC_END = 26.2
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 18.50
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
    (7.30, [("kaum", 6.36, ""), ("lelaki.", 6.60, "serif")]),
    (8.74, [("Kain", 7.32, ""), ("dia", 7.66, ""), ("sangat", 7.94, ""), ("lembut.", 8.24, "box")]),
    (10.39, [("Bahagian", 8.78, ""), ("untuk", 9.34, ""), ("pakaian", 9.72, ""), ("ni,", 10.21, "")]),
    (11.83, [("pengaliran", 10.41, "serif"), ("udara", 11.14, "")]),
    (12.44, [("lebih", 11.85, ""), ("lancar,", 12.08, "box")]),
    (13.33, [("lebih", 12.46, ""), ("sihat.", 12.76, "box")]),
    (14.48, [("Dia", 13.36, ""), ("tak", 13.61, ""), ("ketat", 13.76, "serif"), ("sangat.", 14.08, "")]),
    (15.73, [("Getah", 14.50, ""), ("dia", 14.86, ""), ("pun", 15.10, ""), ("selesa,", 15.29, "box")]),
    (16.69, [("elastik.", 15.76, "serif")]),
    (17.56, [("Berminat?", 16.71, ""), ("Dapatkan", 17.08, "")]),
    (18.50, [("di", 17.58, ""), ("beg kuning.", 17.71, "serif")]),
]

HOOK = dict(start=0.15, end=2.95, text="review **boxer lelaki**", x=350, y=1500)   # bawah boxer

CARDS = [
    dict(kind="vs", start=3.0, end=7.24, kicker="ZAMAN SEKARANG", old="Spender", new="Boxer", new_at=4.68),
    dict(kind="icon", start=7.24, end=8.72, kicker="01 · KAIN", title="Sangat *lembut*", icon="heart"),
    dict(kind="check", start=8.72, end=13.31, kicker="02 · UDARA", title="Pengaliran *udara*",
         items=[("Lebih lancar", 12.08), ("Lebih sihat", 12.76)]),
    dict(kind="check", start=13.31, end=15.71, kicker="03 · SELESA", title="Tak *ketat*",
         items=[("Tak ketat sangat", 13.76), ("Getah pun selesa", 15.29)]),
]
RAIL = dict(start=7.24, end=15.71, label_x=[124, 690, 96], steps=[(7.24, "Kain"), (8.72, "Udara"), (13.31, "Selesa")])
CTA = dict(start=15.71, button_at=16.11, button="Tekan *beg kuning*",
           items=["Kain sangat lembut", "Pengaliran udara lancar", "Tak ketat sangat", "Getah selesa, elastik"])
# Cover: make_cover.py <raw> 1.1 --style 2 --kicker "kain lembut · selesa" --title "Boxer *lelaki*" --pills "Kain lembut,Pengaliran udara,Tak ketat" --y 1480
