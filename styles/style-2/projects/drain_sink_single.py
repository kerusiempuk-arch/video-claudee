# Drain sink stainless steel, satu bowl (Drive 1hSUr0O8vVZMq8CvSmcb7bZUQEMJ4Om5X)
# Bina: python3 -I styles/style-2/build.py <raw> <fail ini> <hf>
# Cover: python3 -I tools/cover/make_cover.py <raw> 12.9 cover.png --style 2 --kicker "stainless steel · boleh laras" --title "Drain *sink*" --pills "Anti-odour,Anti-serangga" --y 1470
REMOVE = [
    (5.50, 5.72),    # "aa" melekat depan "dia boleh laras"
    (6.85, 7.72),    # "aa" sebelum "ada penutup"
    (16.68, 17.66),  # "okey, aa" sebelum "nak pasang"
]
SRC_END = 22.78      # klip habis terus selepas "beg kuning" -> CTA mula awal, pada "nak pasang pun senang"
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 20.52
CAPTION_Y = 655
CAPTION_YS = [(0, 780), (1.12, 655), (12.75, 870), (13.49, 655)]   # muka rendah masa mula & masa kamera mendongak
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.12, [("Drain", 0.24, ""), ("sink", 0.54, "box"), ("ini,", 0.74, "")]),
    (1.90, [("dia", 0.90, ""), ("stainless", 1.14, "serif"), ("steel,", 1.42, "serif")]),
    (3.32, [("dia", 1.90, ""), ("tak", 2.22, ""), ("berkarat,", 2.42, "box")]),
    (4.30, [("tak", 3.34, ""), ("terbakar,", 3.52, "box")]),
    (5.48, [("susah", 4.32, ""), ("nak", 4.64, ""), ("bocor,", 4.80, "serif")]),
    (6.71, [("dia", 5.50, ""), ("boleh", 5.66, ""), ("laras,", 5.82, "serif")]),
    (7.94, [("ada", 6.73, ""), ("penutup", 6.93, "box"), ("dia,", 7.49, "")]),
    (9.33, [("untuk", 7.96, ""), ("anti", 8.45, ""), ("odour,", 8.75, "serif")]),
    (10.47, [("anti", 9.35, ""), ("serangga.", 9.61, "serif")]),
    (11.39, [("Bau", 10.49, "box"), ("daripada", 10.67, ""), ("luar,", 11.01, "")]),
    (12.73, [("serangga", 11.41, "box"), ("daripada", 11.88, ""), ("luar,", 12.23, "")]),
    (13.49, [("dia", 12.75, ""), ("tak akan", 12.89, ""), ("masuk", 13.31, "serif")]),
    (14.48, [("ke dalam", 13.49, ""), ("ruangan", 14.05, "")]),
    (15.44, [("dapur", 14.48, "box"), ("rumah", 14.65, ""), ("kita.", 14.98, "")]),
    (16.84, [("Nak", 15.46, ""), ("pasang", 15.64, ""), ("pun", 16.06, ""), ("senang.", 16.14, "serif")]),
    (17.90, [("Bahagian", 16.86, ""), ("harga,", 17.40, "")]),
    (18.76, [("sangat", 17.92, ""), ("murah.", 18.26, "box")]),
    (19.36, [("Nak tahu", 18.78, ""), ("berapa,", 19.14, "")]),
    (20.52, [("klik", 19.38, ""), ("beg kuning.", 19.68, "serif")]),
]

HOOK = dict(start=0.15, end=2.9, text="review **drain sink**", x=350, y=930)

CARDS = [
    dict(kind="check", start=1.14, end=5.40, kicker="01 · MATERIAL", title="Stainless *steel*",
         items=[("Tak berkarat", 2.42), ("Tak terbakar", 3.52), ("Susah nak bocor", 4.80)]),
    dict(kind="icon", start=5.40, end=6.95, kicker="02 · LARAS", title="Boleh *laras*", icon="star"),
    dict(kind="check", start=6.95, end=10.45, kicker="03 · PENUTUP", title="Ada *penutup*",
         items=[("Anti-odour", 8.75), ("Anti-serangga", 9.61)]),
    dict(kind="check", start=10.45, end=15.42, kicker="04 · DARI LUAR", title="Tak akan *masuk*",
         items=[("Bau daripada luar", 10.55), ("Serangga daripada luar", 11.41), ("Dapur rumah kita", 14.48)]),
]
RAIL = dict(start=1.14, end=15.42, steps=[(1.14, "Stainless"), (5.40, "Laras"), (6.95, "Penutup"), (10.45, "Tak masuk")],
            label_x=[124, 96, 124, 124])   # langkah 2: kepala dekat label
CTA = dict(start=15.42, button_at=18.3, button="Tekan *beg kuning*",
           items=["Stainless steel, tak berkarat", "Anti-odour, anti-serangga", "Senang pasang, harga murah"])
