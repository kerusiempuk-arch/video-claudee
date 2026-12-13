# Lampu UFO kristal LED (Drive 10AZpUmuzbbz_YHU3UwFa0G39F7fyjOCC)
REMOVE = [
    (18.30, 18.95),  # "okey" (18.48–18.62)
    (22.20, 23.08),  # "cepat-cepat" pertama (ulangan) – kekal yang kedua
]
SRC_END = 25.85
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 22.62
CAPTION_Y = 545   # produk dipegang paras dada/pinggang (720–1200 px) → kapsyen terus bawah dagu

CAPTIONS = [
    (1.12, [("Lampu", 0.01, ""), ("UFO", 0.70, "box")]),
    (2.55, [("kristal,", 1.12, "serif")]),
    (4.24, [("bentuk", 2.55, ""), ("leper", 3.29, "box"), ("pula.", 3.74, "")]),
    (6.26, [("Cahaya", 4.24, ""), ("sangat", 5.14, ""), ("terang.", 5.46, "serif")]),
    (7.44, [("Dia", 6.26, ""), ("LED,", 6.60, "box")]),
    (9.05, [("sangat", 7.44, ""), ("menjimatkan", 7.75, ""), ("tenaga.", 8.49, "serif")]),
    (9.83, [("Nak", 9.05, ""), ("pasang,", 9.25, "box")]),
    (10.71, [("senang", 9.83, ""), ("saja,", 10.00, "serif")]),
    (11.52, [("sama", 10.71, ""), ("juga", 10.94, ""), ("dengan", 11.17, "")]),
    (12.80, [("lampu-lampu", 11.52, ""), ("lain.", 12.12, "serif")]),
    (13.76, [("Kita", 12.80, ""), ("pusing,", 13.17, "box")]),
    (14.91, [("kita", 13.76, ""), ("pulas", 14.00, ""), ("sahaja", 14.45, "")]),
    (16.15, [("pada", 14.91, ""), ("bahagian", 15.14, ""), ("soket", 15.47, "box"), ("lampu,", 15.76, "")]),
    (17.61, [("dah", 16.15, ""), ("terus", 16.32, ""), ("melekat.", 16.61, "serif")]),
    (18.17, [("Dengan", 17.61, ""), ("harga,", 17.78, "box")]),
    (18.91, [("ia", 18.17, ""), ("sangat", 18.45, ""), ("murah", 18.67, "serif")]),
    (19.60, [("sekarang", 18.91, ""), ("ni.", 19.38, "")]),
    (20.25, [("Cepat-cepat,", 19.60, "box")]),
    (20.94, [("kalau", 20.25, ""), ("berminat", 20.54, "")]),
    (22.62, [("klik", 20.94, ""), ("beg kuning.", 21.16, "serif")]),
]

HOOK = dict(start=0.15, end=3.6, text="review **lampu UFO**", x=350, y=1250)

CARDS = [
    dict(kind="icon", start=4.24, end=6.26, kicker="01 · CAHAYA", title="Sangat *terang*", icon="star"),
    dict(kind="icon", start=6.26, end=9.05, kicker="02 · LED", title="Jimat *tenaga*", icon="bolt"),
    dict(kind="check", start=9.05, end=17.61, kicker="03 · PASANG", title="Senang *pasang*",
         items=[("Sama macam lampu lain", 10.71), ("Pusing & pulas", 13.17), ("Pada soket lampu", 15.14), ("Terus melekat", 16.32)]),
    dict(kind="icon", start=17.61, end=18.91, kicker="04 · HARGA", title="Sangat *murah*", icon="tag"),
]
RAIL = dict(start=4.24, end=18.91, steps=[(4.24, "Terang"), (6.26, "LED"), (9.05, "Pasang"), (17.61, "Murah")])
CTA = dict(start=18.91, button_at=20.42, button="Tekan *beg kuning*",
           items=["Cahaya sangat terang", "LED, jimat tenaga", "Senang pasang", "Harga murah"])
