# Lampu UFO kristal (Drive 18MwmSLrVczGFGyojpxuzheBZSKsY5xjw)
REMOVE = [
    (2.32, 3.22),   # "okay"
    (4.62, 5.40),   # "okay"
    (8.95, 9.53),   # "okay"
    (12.72, 13.13), # "okay"
]
SRC_END = 19.6
TAIL = 1.2
AUDIO_END = 19.05
# --- overlay, masa ikut video SELEPAS dipotong
END = 15.95
CAPTION_Y = 655

CAPTIONS = [
    (1.06, [("Lampu", 0.01, ""), ("UFO", 0.65, "box")]),
    (2.37, [("kristal.", 1.06, "serif")]),
    (3.20, [("Cahaya", 2.37, ""), ("lagi", 3.05, "")]),
    (3.95, [("terang.", 3.20, "serif")]),
    (5.00, [("Ni", 3.95, ""), ("penyambung", 4.31, "box")]),
    (6.07, [("dia,", 5.00, ""), ("nak", 5.24, ""), ("pasang,", 5.46, "box")]),
    (7.04, [("kita", 6.07, ""), ("pulas", 6.32, "serif"), ("saja.", 6.58, "")]),
    (7.78, [("Penutup", 7.04, "box"), ("dia.", 7.60, "")]),
    (8.50, [("Lampu", 7.78, ""), ("ni", 8.39, "")]),
    (10.16, [("menjimatkan", 8.50, ""), ("tenaga,", 9.49, "serif")]),
    (11.47, [("menggunakan", 10.16, ""), ("LED.", 11.02, "box")]),
    (12.74, [("Berminat", 11.47, ""), ("dengan", 11.92, ""), ("lampu", 12.28, "")]),
    (13.98, [("UFO", 12.74, "box"), ("kristal", 13.02, ""), ("ni,", 13.74, "")]),
    (14.90, [("dapatkan", 13.98, ""), ("di", 14.82, "")]),
    (15.95, [("beg kuning", 14.90, "serif"), ("ni.", 15.35, "")]),
]

HOOK = dict(start=0.15, end=2.3, text="review **lampu UFO**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=2.37, end=3.95, kicker="01 · CAHAYA", title="Lebih *terang*", icon="star"),
    dict(kind="check", start=3.95, end=7.04, kicker="02 · PASANG", title="Senang *pasang*",
         items=[("Ada penyambung", 4.31), ("Pulas saja", 6.32)]),
    dict(kind="icon", start=7.04, end=7.78, kicker="03 · PENUTUP", title="Penutup *kristal*", icon="shield"),
    dict(kind="check", start=7.78, end=11.47, kicker="04 · JIMAT", title="Jimat *tenaga*",
         items=[("Jimat tenaga", 9.49), ("Guna LED", 11.02)]),
]
RAIL = dict(start=2.37, end=11.47, steps=[(2.37, "Terang"), (3.95, "Pasang"), (7.04, "Penutup"), (7.78, "Jimat")])
CTA = dict(start=11.47, button_at=13.98, button="Tekan *beg kuning*",
           items=["Cahaya lagi terang", "Senang pasang", "Jimat tenaga – LED"])
