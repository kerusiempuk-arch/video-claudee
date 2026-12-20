# Extension wire 2 pin (Drive 1mxuV9kHXYug_McfrjyNcorjzSATkLrgn)
# Bina: python3 -I styles/style-2/build.py work/v1/raw.mp4 styles/style-2/projects/extension_wire.py work/v1/hf
# Cover: python3 -I tools/cover/make_cover.py <raw> 6.5 cover.png --style 2 --kicker "2 pin · lulus SIRIM" --title "Extension *wire*" --pills "Boleh cucuk 2 pin,Kelulusan SIRIM,Lebih selamat" --y 1380
REMOVE = [
    (1.22, 1.74),    # "okay"
    (2.08, 3.62),    # "dua, empat," – kira, kekal "ada lima pin semua"
    (4.75, 5.68),    # "okay, aa" sebelum "ini yang specialnya"
    (9.52, 9.86),    # "aa"
    (11.45, 15.72),  # "aku cucuk macam ni, okay aku cucuk" pertama – diulang
    (17.98, 18.28),  # "aa" sebelum "biasa"
]
SRC_END = 36.80
TAIL = 1.2
AUDIO_END = 36.20   # "kuning" penuh, "ni" melekat

END = 26.02
CAPTION_Y = 655
CAPTIONS = [
    (1.31, [("Extension", 0.15, ""), ("wire,", 0.79, "serif")]),
    (2.81, [("ada", 1.31, ""), ("lima", 1.67, ""), ("pin", 1.90, "box"), ("semua.", 2.17, "")]),
    (4.58, [("Ini", 2.81, ""), ("yang", 3.14, ""), ("specialnya", 3.20, "serif"), ("yang ni,", 3.86, "")]),
    (6.11, [("kita", 4.58, ""), ("menggunakan", 5.13, "")]),
    (7.92, [("ini", 6.11, ""), ("contoh", 6.23, ""), ("charger", 6.56, ""), ("dua pin.", 6.87, "box")]),
    (9.10, [("Aku", 7.92, ""), ("cucuk", 8.06, ""), ("macam", 8.44, ""), ("ni,", 8.82, "")]),
    (9.96, [("dia", 9.10, ""), ("terus", 9.25, ""), ("masuk.", 9.68, "serif")]),
    (11.86, [("Biasa", 9.96, ""), ("extension", 10.41, ""), ("wire,", 11.19, "")]),
    (13.58, [("dia", 11.86, ""), ("kena", 12.05, ""), ("tiga pin,", 12.46, "box")]),
    (15.35, [("baru", 13.58, ""), ("senang", 14.04, ""), ("nak", 14.44, ""), ("cucuk.", 14.71, "")]),
    (16.87, [("Ini", 15.35, ""), ("takda", 15.59, ""), ("masalah.", 16.01, "serif")]),
    (18.01, [("Dan", 16.87, ""), ("yang", 17.03, ""), ("penting,", 17.30, "")]),
    (19.81, [("dia", 18.01, ""), ("ada", 18.40, ""), ("kelulusan", 18.47, ""), ("SIRIM,", 19.15, "box")]),
    (21.20, [("jadinya", 19.81, ""), ("lebih", 20.33, ""), ("selamat,", 20.60, "serif")]),
    (22.39, [("lebih", 21.20, ""), ("terjamin.", 21.58, "serif")]),
    (23.40, [("Berminat", 22.39, ""), ("dengan", 22.91, "")]),
    (24.58, [("extension", 23.40, ""), ("wire", 24.01, ""), ("ni,", 24.30, "")]),
    (26.02, [("klik", 24.58, ""), ("beg kuning", 24.88, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **extension wire**", x=350, y=860)
CARDS = [
    dict(kind="check", start=2.81, end=9.96, kicker="01 · SPESIAL", title="Cucuk *2 pin*",
         items=[("Charger 2 pin", 6.87), ("Terus masuk", 9.68)]),
    dict(kind="vs", start=9.96, end=16.87, kicker="02 · EXTENSION BIASA", old="Kena 3 pin", new="Tak masalah", new_at=15.59),
    dict(kind="check", start=16.87, end=22.39, kicker="03 · PENTING", title="Lulus *SIRIM*",
         items=[("Kelulusan SIRIM", 19.15), ("Selamat & terjamin", 20.60)]),
]
RAIL = dict(start=2.81, end=22.39, steps=[(2.81, "2 pin"), (9.96, "Tak masalah"), (16.87, "SIRIM")])
CTA = dict(start=22.39, button_at=23.82, button="Tekan *beg kuning*",
           items=["Boleh cucuk 2 pin", "Kelulusan SIRIM", "Lebih selamat"])
