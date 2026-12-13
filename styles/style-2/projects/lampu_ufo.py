# Lampu UFO kristal LED (Drive 10AZpUmuzbbz_YHU3UwFa0G39F7fyjOCC)
# Cover: tools/cover/make_cover.py raw.mp4 24.6 cover.png --style 2 --kicker "LAMPU LED · JIMAT TENAGA" --title "Lampu *UFO*" --pills "Sangat terang,Senang pasang,Murah" --y 1300
REMOVE = [
    (13.20, 14.10),  # "kita pusing" (owner: buang) – "kita pulas" mula 14.17
    (18.30, 18.95),  # "okey" (18.48–18.62)
    (22.20, 23.08),  # "cepat-cepat" pertama (ulangan) – kekal yang kedua
]
SRC_END = 25.85
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 21.79
CAPTION_Y = 545   # produk dipegang paras dada/pinggang (720–1200 px) → kapsyen terus bawah dagu

CAPTIONS = [
    (1.12, [("Lampu", 0.01, ""), ("UFO", 0.70, "box")]),
    (2.55, [("kristal,", 1.12, "serif")]),
    (4.24, [("bentuk", 2.55, ""), ("bulat", 3.29, "box"), ("pula.", 3.74, "")]),
    (6.26, [("Cahaya", 4.24, ""), ("sangat", 5.14, ""), ("terang.", 5.46, "serif")]),
    (7.44, [("Dia", 6.26, ""), ("LED,", 6.60, "box")]),
    (9.05, [("sangat", 7.44, ""), ("menjimatkan", 7.75, ""), ("tenaga.", 8.49, "serif")]),
    (9.83, [("Nak", 9.05, ""), ("pasang,", 9.25, "box")]),
    (10.71, [("senang", 9.83, ""), ("saja,", 10.00, "serif")]),
    (11.52, [("sama", 10.71, ""), ("juga", 10.94, ""), ("dengan", 11.17, "")]),
    (12.56, [("lampu-lampu", 11.52, ""), ("lain.", 12.12, "serif")]),
    (14.08, [("Kita", 12.56, ""), ("pulas", 12.89, "box"), ("sahaja", 13.16, "")]),
    (15.32, [("pada", 14.08, ""), ("bahagian", 14.31, ""), ("soket", 14.64, "box"), ("lampu,", 14.93, "")]),
    (16.78, [("dah", 15.32, ""), ("terus", 15.49, ""), ("melekat.", 15.78, "serif")]),
    (17.34, [("Dengan", 16.78, ""), ("harga,", 16.95, "box")]),
    (18.08, [("ia", 17.34, ""), ("sangat", 17.62, ""), ("murah", 17.84, "serif")]),
    (18.77, [("sekarang", 18.08, ""), ("ni.", 18.55, "")]),
    (19.42, [("Cepat-cepat,", 18.77, "box")]),
    (20.11, [("kalau", 19.42, ""), ("berminat", 19.71, "")]),
    (21.79, [("klik", 20.11, ""), ("beg kuning.", 20.33, "serif")]),
]

HOOK = dict(start=0.15, end=3.6, text="review **lampu UFO**", x=350, y=1250)

CARDS = [
    dict(kind="icon", start=4.24, end=6.26, kicker="01 · CAHAYA", title="Sangat *terang*", icon="star"),
    dict(kind="icon", start=6.26, end=9.05, kicker="02 · LED", title="Jimat *tenaga*", icon="bolt"),
    dict(kind="check", start=9.05, end=16.78, kicker="03 · PASANG", title="Senang *pasang*",
         items=[("Sama macam lampu lain", 10.71), ("Pulas sahaja", 12.89), ("Pada soket lampu", 14.31), ("Terus melekat", 15.49)]),
    dict(kind="icon", start=16.78, end=18.08, kicker="04 · HARGA", title="Sangat *murah*", icon="tag"),
]
RAIL = dict(start=4.24, end=18.08, steps=[(4.24, "Terang"), (6.26, "LED"), (9.05, "Pasang"), (16.78, "Murah")])
CTA = dict(start=18.08, button_at=19.59, button="Tekan *beg kuning*",
           items=["Cahaya sangat terang", "LED, jimat tenaga", "Senang pasang", "Harga murah"])
