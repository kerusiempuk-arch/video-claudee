# FGDAS Laundry Detergent 4-in-1 (Drive 1Hz0enGc2pfYefeSDEtctF6w09tAJYBvv)
# Cover: make_cover.py raw.mp4 3.5 --style 2 --kicker "4 DALAM 1 · 3.2 KG" --title "Detergent *FGDAS*" --pills "Pelembut,Pewangi,Antibakteria" --y 560
# Bina: python3 -I styles/style-2/build.py work/v1/raw.mp4 styles/style-2/projects/fgdas.py work/v1/hf
REMOVE = [
    (0.00, 1.22),   # "baiklah/okay" pembuka
    (10.03, 10.78), # "okay, aa"
    (11.27, 12.14), # "aa" sebelum "penutup"
    (17.93, 18.80), # "okay, aa"
    (19.36, 20.74), # "saiz…" tak habis (sambung "kapasiti")
    (24.05, 24.78), # "okay"
]
SRC_END = 28.50
TAIL = 1.2
AUDIO_END = 27.42
END = 22.24
CAPTION_Y = 655

CAPTIONS = [
    (1.45, [("Laundry", 0.08, ""), ("detergent.", 0.54, "box")]),
    (2.70, [("Pelembut", 1.50, "serif"), ("pun", 2.09, ""), ("ada,", 2.31, "")]),
    (4.25, [("pewangi", 2.76, "serif"), ("pun", 3.37, ""), ("ada,", 3.67, "")]),
    (5.95, [("antibakteria", 4.31, "box"), ("pun", 5.23, ""), ("ada,", 5.52, "")]),
    (7.30, [("pembersih", 6.03, "serif"), ("pun", 6.68, ""), ("ada.", 6.92, "")]),
    (8.38, [("Semua", 7.34, ""), ("ada", 7.71, ""), ("dalam", 7.93, ""), ("ni.", 8.32, "box")]),
    (9.82, [("Dengan", 8.40, ""), ("penutup", 8.94, "box"), ("dia", 9.67, "")]),
    (10.60, [("macam", 9.84, ""), ("ni,", 10.35, "")]),
    (12.38, [("kita", 10.65, ""), ("nak", 11.11, ""), ("tuang", 11.28, ""), ("senang.", 11.73, "serif")]),
    (13.48, [("Dia", 12.40, ""), ("tak", 12.71, ""), ("tumpah.", 12.86, "serif")]),
    (14.62, [("Ini", 13.51, ""), ("pemegang", 13.69, "box"), ("dia.", 14.32, "")]),
    (16.36, [("Sabun", 14.64, ""), ("ni,", 15.01, ""), ("kapasiti", 15.37, "box"), ("dia", 16.10, "")]),
    (17.70, [("3.2", 16.38, ""), ("kilogram.", 16.80, "serif")]),
    (18.50, [("Sangat", 17.72, ""), ("banyak.", 18.08, "box")]),
    (19.82, [("Tak", 18.53, ""), ("padan", 18.63, ""), ("dengan", 18.96, ""), ("harga.", 19.30, "serif")]),
    (20.37, [("Berminat,", 19.84, "")]),
    (22.24, [("klik", 20.39, ""), ("beg kuning", 20.67, "serif")]),
]

HOOK = dict(start=0.15, end=2.6, text="review **FGDAS**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.50, end=8.38, kicker="01 · SEMUA DALAM SATU", title="Semua *ada*",
         items=[("Pelembut", 1.50), ("Pewangi", 2.76), ("Antibakteria", 4.31), ("Pembersih", 6.03)]),
    dict(kind="check", start=8.40, end=14.62, kicker="02 · PENUTUP", title="Senang *tuang*",
         items=[("Senang tuang", 11.73), ("Tak tumpah", 12.86), ("Ada pemegang", 13.69)]),
    dict(kind="icon", start=14.64, end=18.50, kicker="03 · KAPASITI", title="3.2 *kilogram*", icon="star"),
]
RAIL = dict(start=1.50, end=18.50, steps=[(1.50, "Semua ada"), (8.40, "Penutup"), (14.64, "Kapasiti")])
CTA = dict(start=18.50, button_at=20.04,  # video asal habis ~1.1 s selepas "kuning" – CTA mula pada "tak padan dengan harga"
           button="Tekan *beg kuning*",
           items=["Pelembut & pewangi", "Antibakteria & pembersih", "Senang tuang, tak tumpah", "3.2 kg, berbaloi"])
