# Drain Sink Double Bowl (Drive 1qu27Yg3TGZ-eAlUb_XgW5-ewcFo6zo_l)
# Bina: python3 -I styles/style-2/build.py work/new/raw.mp4 styles/style-2/projects/drain_double_bowl.py work/new/hf && python3 -I styles/style-2/projects/drain_double_bowl_post.py work/new/hf
# Cover: python3 -I tools/cover/make_cover.py work/new/raw.mp4 36.4 work/new/cover.png --style 2 --kicker "anti bau · anti serangga" --title "Drain sink *double bowl*" --pills "Flexible,Warna jernih,Senang ubah" --y 1430

REMOVE = [
    (0.00, 0.47),    # "aa" sebelum "ini drain sink"
    (18.10, 18.90),  # "okay" sebelum "drain utama dia"
    (23.05, 24.40),  # "okay" + bunyi pendek sebelum "ini lagi"
]
SRC_END = 38.60
TAIL = 1.2
AUDIO_END = 37.82    # selepas "kuning" penuh

END = 33.84
CAPTION_Y = 760      # muka rendah di kiri frame, 655 kena mulut; semasa CTA naik ke 655 (lihat _post.py)

CAPTIONS = [
    (1.18, [("Ini", 0.03, ""), ("drain sink", 0.40, "box")]),
    (2.47, [("yang", 1.18, ""), ("lama", 1.36, ""), ("rumah", 1.63, ""), ("aku.", 2.17, "")]),
    (3.48, [("Aku", 2.47, ""), ("nak", 2.65, ""), ("tukar", 2.89, "")]),
    (5.23, [("kepada", 3.48, ""), ("yang ini.", 3.88, "serif")]),
    (6.70, [("Lebih", 5.23, ""), ("berkualiti,", 5.77, "box")]),
    (8.71, [("lebih", 6.70, ""), ("flexible.", 7.42, "serif")]),
    (9.97, [("Yang", 8.71, ""), ("spesialnya", 8.98, ""), ("ni,", 9.48, "")]),
    (10.89, [("anti", 9.97, ""), ("odour,", 10.27, "box")]),
    (11.92, [("anti", 10.89, ""), ("serangga.", 11.19, "box")]),
    (13.06, [("Bau", 11.92, "box"), ("daripada", 12.15, ""), ("luar,", 12.50, "")]),
    (14.14, [("serangga", 13.06, "box"), ("daripada", 13.43, ""), ("luar,", 13.79, "")]),
    (14.98, [("tak dapat", 14.14, "serif"), ("masuk", 14.68, "")]),
    (15.58, [("ke", 14.98, ""), ("ruangan", 15.13, "")]),
    (16.42, [("dapur", 15.58, ""), ("rumah", 15.78, ""), ("kita.", 16.15, "")]),
    (17.89, [("Drain", 16.42, ""), ("utama", 16.78, ""), ("dia", 17.13, "")]),
    (18.82, [("flexible.", 17.89, "box")]),
    (19.87, [("Senang", 18.82, ""), ("nak", 19.13, ""), ("ubah", 19.33, "")]),
    (20.50, [("mana-mana.", 19.87, "serif")]),
    (21.16, [("Ini", 20.50, ""), ("lagi,", 20.73, "")]),
    (22.33, [("yang", 21.16, ""), ("spesialnya,", 21.43, "serif")]),
    (23.23, [("warna", 22.33, ""), ("jernih.", 22.63, "box")]),
    (24.51, [("Ada", 23.23, ""), ("kelodak,", 23.41, ""), ("tersumbat,", 23.98, "box")]),
    (25.84, [("senang", 24.51, ""), ("kita", 24.88, ""), ("nak", 25.13, ""), ("nampak.", 25.39, "serif")]),
    (27.19, [("Sini pun", 25.84, ""), ("dia", 26.13, ""), ("ada", 26.38, ""), ("valve,", 26.63, "box")]),
    (28.57, [("sini pun", 27.19, ""), ("dia", 27.58, ""), ("ada", 27.78, ""), ("valve.", 27.98, "box")]),
    (29.89, [("Orang yang", 28.57, ""), ("berminat", 29.41, "serif")]),
    (31.33, [("dengan", 29.89, ""), ("drain sink", 30.49, "")]),
    (32.34, [("double bowl", 31.33, "box"), ("ni,", 31.95, "")]),
    (33.84, [("klik", 32.34, ""), ("beg kuning", 32.48, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **drain sink double bowl**", x=350, y=930)

CARDS = [
    dict(kind="vs", start=1.18, end=5.23, kicker="TUKAR DRAIN SINK", old="Yang lama", new="Yang ini", new_at=3.88),
    dict(kind="check", start=5.23, end=8.71, kicker="01 · KUALITI", title="Lebih *berkualiti*",
         items=[("Lebih berkualiti", 5.77), ("Lebih flexible", 7.42)]),
    dict(kind="check", start=8.71, end=16.42, kicker="02 · ANTI BAU", title="Tak dapat *masuk*",
         items=[("Anti odour", 10.27), ("Anti serangga", 11.19), ("Tak masuk ke dapur", 14.68)]),
    dict(kind="check", start=16.42, end=20.50, kicker="03 · FLEXIBLE", title="Senang *ubah*",
         items=[("Drain utama flexible", 17.89), ("Ubah mana-mana", 19.87)]),
    dict(kind="check", start=20.50, end=25.84, kicker="04 · JERNIH", title="Senang *nampak*",
         items=[("Warna jernih", 22.63), ("Nampak kelodak", 23.41), ("Nampak tersumbat", 23.98)]),
    dict(kind="check", start=25.84, end=28.57, kicker="05 · VALVE", title="Dua-dua *ada*",
         items=[("Sini ada valve", 26.63), ("Sini pun ada valve", 27.98)]),
]
RAIL = dict(start=5.23, end=28.57, steps=[(5.23, "Kualiti"), (8.71, "Anti bau"), (16.42, "Flexible"),
                                          (20.50, "Jernih"), (25.84, "Valve")])
CTA = dict(start=28.57, button_at=31.33, button="Tekan *beg kuning*",
           items=["Anti odour, anti serangga", "Flexible, senang ubah", "Warna jernih", "Double bowl"])
