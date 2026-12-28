# Set mata gerudi / drill bit set magnet (Drive 1H70X-pDpNLbQ80MkWj8y9bj-DDTgfkVY) — demo tangan, muka hanya di hujung
# Cover: make_cover.py t=39.30 --y 1450, pil "Ada magnet,Heavy duty,Jimat ruang"
REMOVE = [
    (8.64, 10.14),   # "aa, nak" – gagap, diulang
    (16.83, 17.58),  # "aa, ni"
    (20.44, 24.80),  # "yang penting, bekas dia kes dia" pertama + diam – diulang
]
SRC_END = 40.50
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 32.59
CAPTION_Y = 1325          # tiada muka sehingga hujung; bawah mata gerudi, atas kad – bawah butang CTA juga

CAPTIONS = [
    (1.30, [("Satu", 0.13, ""), ("set", 0.49, "box"), ("ni", 0.68, ""), ("memang", 0.86, "")]),
    (2.69, [("patut", 1.30, ""), ("ada", 1.66, ""), ("kat", 1.90, ""), ("rumah,", 2.06, "box")]),
    (4.39, [("untuk", 2.69, ""), ("nak", 3.05, ""), ("drill,", 3.28, "serif"), ("boleh.", 3.72, "")]),
    (5.35, [("Untuk", 4.39, ""), ("screwdriver", 4.74, "serif")]),
    (6.06, [("pun", 5.35, ""), ("boleh.", 5.50, "")]),
    (7.68, [("Yang", 6.06, ""), ("spesial", 6.28, "box"), ("lagi,", 7.05, "")]),
    (8.56, [("dia", 7.68, ""), ("ada", 7.88, ""), ("magnet.", 8.06, "serif")]),
    (10.97, [("Nak", 8.56, ""), ("tebuk", 8.92, ""), ("zink", 9.47, "box"), ("ke,", 10.03, "")]),
    (12.64, [("nak", 10.97, ""), ("pasang", 11.09, ""), ("skru", 11.72, "box"), ("ke.", 12.18, "")]),
    (13.60, [("Terutama", 12.64, ""), ("sekali", 13.12, "")]),
    (15.00, [("tempat-tempat", 13.63, ""), ("yang", 14.10, ""), ("sempit,", 14.30, "box")]),
    (16.99, [("gunanya", 15.00, ""), ("magnet", 15.42, "serif"), ("lagi", 15.90, ""), ("sesuai,", 16.18, "")]),
    (17.78, [("heavy duty.", 16.99, "serif")]),
    (18.69, [("Yang", 17.80, ""), ("penting,", 18.03, "")]),
    (19.84, [("bekas", 18.69, ""), ("dia,", 19.10, ""), ("kes", 19.32, "box"), ("dia", 19.60, "")]),
    (20.75, [("macam", 19.84, ""), ("ni.", 20.22, "")]),
    (22.53, [("Nak", 20.75, ""), ("simpan,", 20.95, "box"), ("senang.", 21.82, "serif")]),
    (23.73, [("Menjimatkan", 22.53, ""), ("ruang,", 23.13, "box")]),
    (24.58, [("tak", 23.73, ""), ("berserabut,", 23.90, "box")]),
    (25.52, [("lebih", 24.58, ""), ("kemas.", 24.83, "serif")]),
    (26.96, [("Nak", 25.52, ""), ("tutup,", 25.75, ""), ("macam", 26.11, ""), ("tu.", 26.58, "")]),
    (28.71, [("Nampak", 26.96, ""), ("lebih", 27.48, ""), ("eksklusif.", 27.80, "serif")]),
    (29.67, [("Berminat", 28.71, ""), ("dengan", 29.15, "")]),
    (31.23, [("set", 29.67, ""), ("mata", 29.90, ""), ("gerudi", 30.22, "box"), ("ni,", 30.75, "")]),
    (32.59, [("klik", 31.23, ""), ("beg kuning", 31.39, "serif")]),
]

HOOK = dict(start=0.15, end=2.69, text="review **set mata gerudi**", x=350, y=1225)

CARDS = [
    dict(kind="check", start=2.69, end=6.06, kicker="01 · SESUAI", title="Dua *kegunaan*",
         items=[("Drill", 3.28), ("Screwdriver", 4.74)]),
    dict(kind="check", start=6.06, end=16.99, kicker="02 · MAGNET", title="Ada *magnet*",
         items=[("Tebuk zink", 9.47), ("Pasang skru", 11.72), ("Tempat sempit", 14.30)]),
    dict(kind="icon", start=16.99, end=18.69, kicker="03 · LASAK", title="Heavy *duty*", icon="shield"),
    dict(kind="check", start=18.69, end=26.96, kicker="04 · KES", title="Lebih *kemas*",
         items=[("Senang simpan", 21.82), ("Jimat ruang", 23.13), ("Tak berserabut", 23.90)]),
    dict(kind="icon", start=26.96, end=28.71, kicker="NAMPAK", title="Lebih *eksklusif*", icon="star"),
]
RAIL = dict(start=2.69, end=26.96, steps=[(2.69, "Dua kegunaan"), (6.06, "Magnet"), (16.99, "Heavy duty"), (18.69, "Kemas")])
CTA = dict(start=28.71, button_at=30.39, button="Tekan *beg kuning*",
           items=["Drill & screwdriver", "Ada magnet", "Heavy duty", "Kes kemas, jimat ruang"])
