# Mop Baldi Berputar (Drive 1BfaeWxuRQswEMyqPm6Q31XxE4EK8EFt5)
# Bina: python3 -I styles/style-2/build.py work/v1/raw.mp4 styles/style-2/projects/mop_baldi.py work/v1/hf
# Cover: python3 -I tools/cover/make_cover.py <raw> 47.0 cover.png --style 2 --kicker "tekan · berpusing sendiri" --title "Mop baldi *berputar*" --pills "Boleh rendah & tegak,Harga berpatutan" --y 1400  (kad di kaki, muka + kepala mop nampak)

REMOVE = [
    (0.00, 0.42),    # senyap pembuka
    (2.04, 2.30),    # "Haa," sebelum "tengok"
    (6.10, 9.82),    # "okey tekan saja" pertama (ulang) + "okey, haa, dekatlah biar nampak" (arahan kamera)
    (12.80, 13.58),  # "Haa,"
    (17.25, 17.76),  # "Haa,"
    (19.80, 20.48),  # "Haa,"
    (21.45, 22.30),  # "okey / haa"
    (26.38, 28.88),  # "okey" + "boleh nak" pertama (ulang)
    (31.62, 32.98),  # "okey, haa,"
    (37.27, 38.33),  # "okey"
    (41.00, 42.92),  # "okey, harga" pertama (ulang) – simpan "harga sangat berpatutan"
]
SRC_END = 49.50
TAIL = 1.2
AUDIO_END = 48.95    # bunyi selepas "kuning"

VOICE_BOOST = [(34.80, 35.03, 8)]  # "ma-" dalam "masuk" perlahan

END = 32.96
CAPTION_Y = 655

CAPTIONS = [
    (1.64, [("Mop", 0.10, "box"), ("baldi", 0.33, ""), ("berputar.", 0.95, "serif")]),
    (3.10, [("Tengok", 1.66, ""), ("kalau", 2.09, ""), ("nak", 2.46, ""), ("cuci,", 2.72, "box")]),
    (4.42, [("aku", 3.19, ""), ("letak", 3.45, ""), ("dalam", 3.80, ""), ("ni,", 4.13, "")]),
    (5.50, [("tekan", 4.47, "box"), ("saja,", 4.92, "")]),
    (6.66, [("dia", 5.52, ""), ("berpusing", 5.80, "serif")]),
    (7.38, [("dengan", 6.69, ""), ("sendiri.", 7.00, "")]),
    (8.80, [("Bila", 7.42, ""), ("dah", 8.05, ""), ("cuci,", 8.22, "box")]),
    (10.85, [("kita", 9.22, ""), ("keluarkan", 9.45, ""), ("balik.", 10.29, "")]),
    (12.00, [("Kita", 10.87, ""), ("mop", 11.45, "box"), ("saja", 11.68, "")]),
    (12.74, [("kat", 12.00, ""), ("lantai,", 12.13, "serif")]),
    (13.70, [("macam", 12.78, ""), ("tu", 13.16, ""), ("saja.", 13.33, "")]),
    (14.78, [("Habuk", 13.81, "box"), ("ke", 14.20, ""), ("apa-apa", 14.32, "")]),
    (16.42, [("yang", 14.80, ""), ("melekat", 15.08, ""), ("kat", 15.70, ""), ("lantai,", 15.92, "")]),
    (17.80, [("lagi", 16.48, ""), ("senang", 16.85, ""), ("dicuci.", 17.27, "serif")]),
    (19.40, [("Boleh", 17.96, ""), ("nak", 18.30, ""), ("rendahkan,", 18.50, "box")]),
    (20.48, [("boleh", 19.47, ""), ("nak", 19.75, ""), ("tegak.", 19.95, "box")]),
    (21.70, [("Bila", 20.53, ""), ("dah", 20.85, ""), ("kotor", 21.00, "serif"), ("tu,", 21.40, "")]),
    (22.84, [("masuk", 21.75, ""), ("dalam", 22.03, ""), ("baldi,", 22.32, "box")]),
    (24.05, [("tekan", 22.89, ""), ("saja.", 23.35, "")]),
    (25.10, [("Sangat", 24.10, ""), ("senang.", 24.50, "serif")]),
    (26.64, [("Baldi", 25.20, ""), ("pun", 25.60, ""), ("ada", 25.89, ""), ("tangkai.", 26.10, "box")]),
    (28.40, [("Harga", 26.70, ""), ("sangat", 27.20, ""), ("berpatutan.", 27.62, "serif")]),
    (29.62, [("Berminat", 28.70, ""), ("dengan", 29.15, "")]),
    (31.05, [("mop", 29.73, ""), ("baldi", 29.95, ""), ("berputar", 30.25, "box"), ("ni,", 30.80, "")]),
    (32.96, [("dapatkan", 31.08, ""), ("di", 31.45, ""), ("beg kuning.", 31.60, "serif")]),
]

HOOK = dict(start=0.15, end=1.90, text="review **mop baldi berputar**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.90, end=9.10, kicker="01 · CARA CUCI", title="Berpusing *sendiri*",
         items=[("Letak dalam baldi", 3.45), ("Tekan saja", 4.47), ("Berpusing sendiri", 5.80)]),
    dict(kind="check", start=9.10, end=13.72, kicker="02 · MOP LANTAI", title="Mop *saja*",
         items=[("Keluarkan balik", 9.45), ("Mop kat lantai", 11.45)]),
    dict(kind="check", start=13.72, end=17.80, kicker="03 · HABUK", title="Senang *dicuci*",
         items=[("Habuk kat lantai", 13.95), ("Lagi senang dicuci", 16.85)]),
    dict(kind="check", start=17.80, end=20.48, kicker="04 · BOLEH LARAS", title="Rendah & *tegak*",
         items=[("Boleh rendahkan", 18.50), ("Boleh tegak", 19.95)]),
    dict(kind="check", start=20.48, end=25.10, kicker="05 · DAH KOTOR", title="Sangat *senang*",
         items=[("Masuk dalam baldi", 21.75), ("Tekan saja", 22.89), ("Sangat senang", 24.50)]),
    dict(kind="check", start=25.10, end=28.60, kicker="LAGI", title="Harga *berpatutan*",
         items=[("Baldi ada tangkai", 26.10), ("Harga sangat berpatutan", 27.62)]),
]
RAIL = dict(start=1.90, end=25.10, steps=[(1.90, "Cara cuci"), (9.10, "Mop lantai"), (13.72, "Habuk"),
                                          (17.80, "Boleh laras"), (20.48, "Dah kotor")])
CTA = dict(start=28.60, button_at=30.70, button="Tekan *beg kuning*",
           items=["Berpusing sendiri", "Boleh rendah & tegak", "Baldi ada tangkai", "Harga sangat berpatutan"])
