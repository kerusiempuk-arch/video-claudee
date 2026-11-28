# Tong minyak + corong (Drive 1eo7aKT664pedCJ3Zj8-2pQn0KADxkFE2) — dipindah dari style 1
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (7.15, 7.59),   # "okay"
    (8.92, 12.00),  # "dia siap ada" (tak habis, ulang)
    (16.15, 23.08), # okay + "dia ada lubang untuk udara" + okay + "yang spesial corong ni dekat tu" + okay (ulangan; simpan ayat lengkap 23.2)
    (14.20, 14.44), # "okay"
    (27.02, 27.28), # bunyi pendek selepas "keluar"
    (31.15, 31.39), # "okay"
    (35.30, 36.30), # jeda (bunyi pasang corong) selepas "corong ini"
    (40.08, 41.10), # "kita ha.." (mula tak jadi) – simpan "kita masukkan"
]
SRC_END = 52.4
TAIL = 0.7

# --- overlay, masa ikut video SELEPAS dipotong
END = 36.96
CAPTION_Y = 655

CAPTIONS = [
    (1.68, [("Tong", 0.00, ""), ("minyak", 0.30, "box"), ("ni", 1.34, "")]),      # audio "untuk minyak dia aku ni" – SAHKAN
    (3.10, [("saiz", 1.68, ""), ("5 liter.", 1.96, "box")]),
    (4.70, [("Ada", 3.22, ""), ("yang", 3.32, ""), ("10 liter,", 3.72, "box")]),
    (6.55, [("ada", 4.84, ""), ("yang", 5.04, ""), ("20 liter.", 5.52, "box")]),
    (7.90, [("Tengok,", 6.60, ""), ("kita", 6.86, ""), ("buka", 7.10, ""), ("dalam,", 7.42, "")]),
    (10.05, [("dia", 8.46, ""), ("ada", 8.62, ""), ("corong", 8.88, "box"), ("lagi.", 9.62, "")]),
    (11.60, [("Spesial", 10.56, "serif"), ("corong", 10.82, ""), ("dia", 11.22, ""), ("ni.", 11.46, "")]),
    (13.40, [("Ada", 11.76, ""), ("lubang", 12.00, ""), ("minyak", 12.68, "box"), ("masuk,", 13.00, "")]),
    (15.25, [("ada", 13.48, ""), ("lubang", 13.76, ""), ("udara", 14.46, "box"), ("keluar.", 14.80, "")]),
    (16.36, [("Jadinya,", 15.64, "")]),
    (17.20, [("kita", 16.38, ""), ("tuang", 16.50, ""), ("minyak", 16.72, "")]),
    (18.45, [("lebih", 17.22, ""), ("lancar.", 17.74, "serif")]),
    (19.42, [("Contoh,", 18.54, "")]),
    (20.12, [("nak", 19.44, ""), ("tuang", 19.52, ""), ("minyak", 19.76, "")]),
    (21.72, [("daripada", 20.14, ""), ("dalam", 20.62, ""), ("tong", 21.00, "box")]),
    (22.86, [("ini,", 21.76, "")]),                                                  # perkataan sebelum "ini" tak jelas
    (24.66, [("kita", 22.88, ""), ("sambung", 23.12, "box"), ("ke", 23.76, ""), ("bahagian tu,", 23.94, "")]),
    (25.70, [("muncung", 24.92, "serif"), ("ni", 25.54, "")]),
    (26.80, [("kita", 25.70, ""), ("masukkan", 26.18, "")]),
    (28.00, [("ke", 26.80, ""), ("dalam", 26.90, ""), ("tangki", 27.14, ""), ("motor", 27.50, "box")]),
    (29.46, [("ataupun", 28.00, ""), ("tangki", 28.42, ""), ("kereta.", 28.82, "box")]),
    (30.94, [("Kita", 29.46, ""), ("tuang", 29.76, ""), ("saja", 29.94, ""), ("macam tu.", 30.18, "")]),
    (32.10, [("Minyak", 30.94, ""), ("tak", 31.32, ""), ("tumpah,", 31.50, "box")]),
    (32.96, [("tak", 32.14, ""), ("membazir,", 32.24, "box")]),
    (33.70, [("lebih", 32.98, ""), ("selamat.", 33.12, "serif")]),
    (35.46, [("Berminat", 33.70, ""), ("dengan", 34.22, ""), ("minyak", 34.60, ""), ("ni,", 35.44, "")]),
    (36.96, [("dapatkan", 35.46, ""), ("di", 35.92, ""), ("beg kuning", 36.00, "serif")]),
]

HOOK = dict(start=0.15, end=1.68, text="review **tong minyak**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.68, end=6.55, kicker="PILIHAN", title="Pelbagai *saiz*",
         items=[("5 liter", 1.96), ("10 liter", 3.72), ("20 liter", 5.52)]),
    dict(kind="icon", start=6.60, end=11.70, kicker="01 · CORONG", title="Siap ada *corong*", icon="star"),
    dict(kind="check", start=11.70, end=18.45, kicker="02 · LUBANG UDARA", title="Tuang *lancar*",
         items=[("Lubang minyak masuk", 12.68), ("Lubang udara keluar", 14.46), ("Tuang lebih lancar", 17.74)]),
    dict(kind="check", start=18.54, end=30.94, kicker="03 · CARA GUNA", title="Corong *panjang*",
         items=[("Sambung corong", 23.12), ("Tangki motor", 27.50), ("Tangki kereta", 28.82)]),
    dict(kind="check", start=30.94, end=33.70, kicker="04 · KELEBIHAN", title="Lebih *selamat*",
         items=[("Tak tumpah", 31.50), ("Tak membazir", 32.24), ("Lebih selamat", 33.12)]),
]
RAIL = dict(start=6.60, end=33.70, steps=[(6.60, "Corong"), (11.70, "Lancar"), (18.54, "Cara guna"), (30.94, "Selamat")])
CTA = dict(start=33.70, button_at=35.46, button="Tekan *beg kuning*",
           items=["Siap ada corong", "Tuang lebih lancar", "Tak tumpah, tak membazir", "Saiz 5, 10 & 20 liter"])
