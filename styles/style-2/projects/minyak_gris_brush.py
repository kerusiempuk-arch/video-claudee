# Minyak gris sintetik 50 gram + berus (but kereta) (Drive 1RvAMntgd4VJUPGticZO4ngueRTl0w781)
REMOVE = [
    (0.00, 0.98),   # "ni, aa" pembuka
    (3.40, 4.20),   # "aa"
    (12.76, 13.03), # "aa"
    (14.15, 15.22), # "aa / ni" selepas "saja"
    (17.05, 18.98), # "aa"
    (24.45, 27.62), # "okey, aa, …" (tak jelas)
    (30.05, 30.62), # "okey"
    (32.29, 32.74), # "nah"
]
SRC_END = 39.0
TAIL = 1.2
AUDIO_END = 38.62   # selepas "kuning" (ada bunyi lain di 39.05)

# --- overlay, masa ikut video SELEPAS dipotong
END = 28.58
CAPTION_Y = 1325          # demo sapu di separuh atas skrin -> caption di bawah, atas kad
CAPTION_Y_CTA = "below"
CAPTION_YS = [(0, 1325), (6.99, 655), (9.44, 1325)]   # naik ke atas masa gambar produk

CAPTIONS = [
    (0.98, [("Minyak", 0.13, ""), ("gris", 0.45, "box")]),
    (2.48, [("sintetik,", 0.98, ""), ("warna", 1.46, ""), ("jernih.", 1.74, "serif")]),
    (3.76, [("Cara", 2.50, ""), ("nak", 2.80, ""), ("hilangkan", 3.02, "box")]),
    (5.55, [("bunyi", 3.96, ""), ("kruk krek,", 4.33, "serif"), ("kruk krek", 4.84, "serif")]),
    (6.34, [("pada", 5.55, ""), ("pintu,", 5.86, "box")]),
    (6.97, [("pada", 6.36, ""), ("bonet,", 6.62, "box")]),
    (8.32, [("ataupun", 6.99, ""), ("mana-mana", 7.43, ""), ("tempat", 7.96, "box")]),
    (9.44, [("yang", 8.32, ""), ("ada", 8.52, ""), ("pergerakan,", 8.66, "")]),
    (10.94, [("ada", 9.74, ""), ("engsel", 10.05, "box"), ("tu.", 10.60, "")]),
    (12.02, [("Sapu", 10.98, ""), ("benda ni", 11.22, ""), ("saja.", 11.56, "serif")]),
    (13.70, [("Aku", 12.04, ""), ("sapu", 12.21, ""), ("kat", 12.50, ""), ("celah-celah ni.", 12.86, "box")]),
    (15.14, [("Senang,", 13.73, "serif"), ("ada", 14.42, ""), ("pergerakan,", 14.62, "")]),
    (16.60, [("ada", 15.66, ""), ("bunyi,", 15.98, "box")]),
    (17.76, [("penyelesaian", 16.65, ""), ("dia,", 17.28, "")]),
    (18.50, [("minyak", 17.78, ""), ("gris.", 18.14, "box")]),
    (19.38, [("Sangat", 18.52, ""), ("senang,", 18.92, "serif")]),
    (20.88, [("dia", 19.42, ""), ("sangat", 19.78, ""), ("tahan lama.", 20.10, "serif")]),
    (22.55, [("Banyak", 20.94, ""), ("ni,", 21.32, ""), ("50 gram.", 21.68, "box")]),
    (24.16, [("Sekali", 22.59, ""), ("guna", 22.94, ""), ("sikit", 23.20, "box"), ("saja.", 23.69, "")]),
    (24.92, [("Beli", 24.43, ""), ("ni,", 24.64, "")]),
    (25.94, [("ni", 24.95, ""), ("sekali", 25.15, ""), ("dengan", 25.38, ""), ("berus", 25.62, "box")]),
    (26.55, [("dia", 25.95, ""), ("bagi.", 26.14, "")]),
    (27.17, [("Berminat,", 26.60, "")]),
    (28.58, [("dapatkan", 27.18, ""), ("di", 27.52, ""), ("beg kuning.", 27.60, "serif")]),
]

HOOK = dict(start=0.15, end=2.95, text="review **Elephant Head grease**", x=350, y=1225)

CARDS = [
    dict(kind="check", start=3.0, end=9.46, kicker="01 · BUNYI", title="Hilangkan *bunyi*",
         items=[("Pada pintu", 5.86), ("Pada bonet", 6.62), ("Mana-mana tempat", 7.43)]),
    dict(kind="check", start=9.46, end=13.68, kicker="02 · CARA GUNA", title="Sapu *saja*",
         items=[("Kat engsel", 10.05), ("Sapu saja", 11.56), ("Celah-celah", 12.86)]),
    dict(kind="vs", start=13.68, end=18.48, kicker="03 · PENYELESAIAN", old="Ada bunyi", new="Minyak gris", new_at=17.78),
    dict(kind="icon", start=18.48, end=20.88, kicker="04 · TAHAN", title="Sangat *tahan lama*", icon="shield"),
    dict(kind="check", start=20.88, end=24.20, kicker="05 · JIMAT", title="Guna *sikit saja*",
         items=[("50 gram", 21.68), ("Sekali guna sikit", 23.20)]),
]
RAIL = dict(start=3.0, end=24.20, steps=[(3.0, "Bunyi"), (9.46, "Cara guna"), (13.68, "Gris"), (18.48, "Tahan lama"), (20.88, "Jimat")])
CTA = dict(start=24.20, button_at=26.38, button="Tekan *beg kuning*",
           items=["Hilangkan bunyi", "Sapu saja, sangat senang", "Tahan lama, 50 gram", "Sekali dengan berus"])
IMAGES = [
    dict(src="assets/products/minyak_gris_elephant_head/p9_tempat.jpg", start=7.43, end=8.95),   # "mana-mana tempat yang ada pergerakan"
]
# Cover: make_cover.py t=36.9 --style 2 --kicker "pintu berbunyi · sapu saja" --title "Minyak *gris*" --pills "50 gram,Sekali dengan berus" --y 720
