# Drain sink double bowl (Drive 1Tzb9FtvBsFjW5tGY_YqWDJytTKj8QEcI)
# Bina: build.py <raw> <fail ini> <hf>
# Cover: python3 -I tools/cover/make_cover.py <raw> 2.4 cover.png --style 2 --kicker "double bowl · boleh laras" --title "Drain *sink*" --pills "Anti-odour,Anti-serangga" --y 632
REMOVE = [
    (15.60, 16.15),  # "aa" melekat depan "ini bowl dia"
    (31.12, 31.605), # "aa" sebelum "tengok"
]
SRC_END = 41.45
AUDIO_END = 40.69    # bunyi kecil selepas "beg kuning"
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 37.26
CAPTION_Y = 655

# Kamera naik turun (dagu 560-1060 px) -> paras kapsyen ikut kepala, supaya tak tutup muka: [(mula, y), ...]
CAPTION_YS = [(0, 655), (2.92, 930), (4.06, 1180), (5.36, 655), (8.64, 1200), (10.14, 900),
              (11.93, 780), (12.98, 655), (17.15, 830), (21.32, 655), (27.79, 830)]
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.91, [("Aku", 0.34, ""), ("baru", 0.55, ""), ("dapatkan", 0.95, "")]),
    (2.92, [("drain", 1.91, ""), ("sink", 2.30, "box")]),
    (4.06, [("double", 2.92, "serif"), ("bowl", 3.28, "serif"), ("ni.", 3.58, "")]),
    (5.36, [("Ini", 4.06, ""), ("yang", 4.32, ""), ("lama,", 4.70, "box")]),
    (6.50, [("aku", 5.36, ""), ("custom", 5.60, ""), ("sendiri", 5.96, "serif")]),
    (7.27, [("pakai", 6.50, ""), ("paip,", 6.70, "box")]),
    (8.64, [("dan", 7.27, ""), ("aku", 7.45, ""), ("gam", 7.69, "box"), ("sahaja.", 8.01, "")]),
    (10.14, [("Ini", 8.64, ""), ("special.", 9.27, "serif")]),
    (11.93, [("Jarak", 10.14, ""), ("antara", 10.67, ""), ("sinki", 11.02, "box"), ("ni,", 11.55, "")]),
    (12.70, [("kita", 11.93, ""), ("boleh", 12.12, ""), ("laras,", 12.36, "serif")]),
    (13.73, [("nak", 12.70, ""), ("panjang,", 12.98, "box")]),
    (14.40, [("nak", 13.73, ""), ("pendek.", 13.89, "box")]),
    (16.16, [("Ini", 14.40, ""), ("bowl", 15.27, "box"), ("dia,", 15.58, "")]),
    (17.15, [("anti", 16.16, ""), ("odour,", 16.50, "serif")]),
    (18.11, [("anti", 17.15, ""), ("serangga.", 17.45, "serif")]),
    (19.15, [("Bau", 18.11, "box"), ("daripada", 18.32, ""), ("luar,", 18.70, "")]),
    (20.30, [("serangga", 19.15, "box"), ("daripada", 19.62, ""), ("luar,", 19.95, "")]),
    (21.32, [("tak", 20.30, ""), ("dapat", 20.40, ""), ("masuk.", 20.62, "serif")]),
    (22.87, [("Filter", 21.32, ""), ("dia", 21.55, ""), ("warna", 21.70, ""), ("jernih,", 22.15, "serif")]),
    (24.51, [("kelodak", 22.87, "box"), ("ke,", 23.24, ""), ("tersumbat", 23.41, "box"), ("ke,", 24.08, "")]),
    (25.01, [("kita", 24.51, ""), ("boleh", 24.64, ""), ("nampak,", 24.80, "serif")]),
    (26.53, [("dah", 25.01, ""), ("senang", 25.15, ""), ("kita nak", 25.45, ""), ("cuci.", 25.90, "serif")]),
    (27.79, [("Saluran", 26.53, ""), ("air", 27.08, ""), ("buang,", 27.30, "")]),
    (29.31, [("tengok,", 27.79, ""), ("fleksibel.", 28.23, "serif")]),
    (31.05, [("Jadinya", 29.31, ""), ("senang", 29.94, "box"), ("nak", 30.30, ""), ("pasang.", 30.44, "")]),
    (32.84, [("Ini", 31.05, ""), ("pun", 31.22, ""), ("sama,", 31.42, ""), ("fleksibel.", 31.90, "serif")]),
    (33.99, [("Berminat", 32.84, ""), ("dengan", 33.35, "")]),
    (35.79, [("drain", 33.99, ""), ("sink", 34.33, ""), ("double bowl", 34.81, "box"), ("ni,", 35.35, "")]),
    (37.26, [("klik", 35.79, ""), ("beg kuning.", 35.96, "serif")]),
]

HOOK = dict(start=0.15, end=2.85, text="review **drain sink**", x=350, y=860)

CARDS = [
    dict(kind="vs", start=4.06, end=10.14, kicker="SEBELUM NI", old="Paip gam", new="Drain sink", new_at=8.64),
    dict(kind="check", start=10.14, end=14.40, kicker="01 · JARAK SINKI", title="Boleh *laras*",
         items=[("Nak panjang", 12.98), ("Nak pendek", 13.89)]),
    dict(kind="check", start=14.40, end=21.32, kicker="02 · BOWL", title="Tak dapat *masuk*",
         items=[("Anti-odour", 16.50), ("Anti-serangga", 17.45)]),
    dict(kind="check", start=21.32, end=26.53, kicker="03 · FILTER", title="Warna *jernih*",
         items=[("Nampak kelodak", 22.87), ("Nampak tersumbat", 23.41), ("Senang nak cuci", 25.90)]),
    dict(kind="check", start=26.53, end=32.84, kicker="04 · SALURAN AIR", title="Paip *fleksibel*",
         items=[("Saluran air buang", 27.30), ("Senang nak pasang", 30.44)]),
]
RAIL = dict(start=10.14, end=32.84, steps=[(10.14, "Boleh laras"), (14.40, "Anti-odour"), (21.32, "Filter jernih"), (26.53, "Fleksibel")],
            label_x=[600, 600, 600, 124])   # kepala di kiri frame semasa langkah 1-3, di kanan langkah 4
CTA = dict(start=32.84, button_at=35.06, button="Tekan *beg kuning*",
           items=["Boleh laras panjang, pendek", "Anti-odour, anti-serangga", "Filter jernih, senang cuci"])
