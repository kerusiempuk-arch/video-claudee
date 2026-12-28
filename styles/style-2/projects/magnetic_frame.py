# Frame magnetik A3 (Drive 1OwlLo0eqtqJe-wrEisGZjZpm2WDtlSt4)
# Produk sama, saiz A4: styles/style-1/projects/magnetic_frame.py + _v2.py, styles/style-4/projects/magnetic_frame.py
REMOVE = [
    (14.52, 18.52),  # "yang aku ni bingkai dia…" kali pertama (diulang) + panggil orang + senyap
    (26.12, 30.58),  # "okey, nak tutup" + tunduk ambil barang (tiada suara)
]
SRC_END = 42.65
TAIL = 1.0

# --- overlay, masa ikut video SELEPAS dipotong
END = 33.37
CAPTION_Y = 1325      # frame dipegang y 425-1225 sepanjang video -> caption di bawah produk, atas kad

CAPTIONS = [
    (1.98, [("Frame", 0.22, ""), ("magnetic", 0.60, "box"), ("A3.", 1.52, "serif")]),
    (2.76, [("Macam-macam", 2.08, "box"), ("boleh", 2.50, "")]),
    (3.28, [("letak", 2.78, ""), ("dalam", 2.94, ""), ("ni.", 3.10, "")]),
    (4.62, [("Nak", 3.32, ""), ("letak", 3.55, ""), ("gambar", 3.78, "box"), ("boleh,", 4.22, "")]),
    (6.02, [("nak", 4.67, ""), ("letak", 4.85, ""), ("lukisan", 5.20, "box"), ("boleh.", 5.70, "")]),
    (6.95, [("Ataupun", 6.12, ""), ("nak", 6.68, "")]),
    (7.95, [("letak", 7.00, ""), ("poster", 7.34, "box"), ("ke,", 7.76, "")]),
    (9.05, [("apa-apa", 8.02, "serif")]),
    (10.86, [("untuk", 9.12, ""), ("senang", 9.94, ""), ("dilihat.", 10.32, "box")]),
    (11.95, [("Sangat", 10.94, ""), ("senang.", 11.42, "serif")]),
    (12.96, [("Dia", 12.02, ""), ("bermagnet", 12.26, "box"), ("ni,", 12.68, "")]),
    (13.94, [("ada", 13.02, ""), ("pelbagai", 13.25, ""), ("warna.", 13.66, "serif")]),
    (14.92, [("Yang", 13.98, ""), ("aku", 14.12, ""), ("ni", 14.28, ""), ("bingkai", 14.50, "")]),
    (15.94, [("dia", 14.96, ""), ("warna", 15.18, ""), ("gold.", 15.52, "box")]),
    (17.18, [("Buka", 15.98, "box"), ("macam", 16.52, ""), ("ni.", 16.92, "")]),
    (18.42, [("Kita", 17.24, ""), ("masukkan", 17.50, "box"), ("contoh", 18.10, "")]),
    (19.40, [("gambar", 18.47, "box"), ("dalam", 18.83, ""), ("ni.", 19.17, "")]),
    (20.18, [("Lepas", 19.48, ""), ("tu", 20.02, "")]),
    (21.36, [("kita", 20.22, ""), ("tutup", 20.58, "box"), ("sahaja.", 20.90, "")]),
    (22.56, [("Nak", 21.42, ""), ("tukar", 21.65, "box"), ("isi", 21.98, ""), ("dalam,", 22.28, "")]),
    (24.36, [("bila-bila", 22.62, "serif"), ("masa", 23.26, ""), ("pun", 23.68, ""), ("boleh.", 23.86, "")]),
    (25.42, [("Senang.", 24.42, "box")]),
    (26.80, [("Harga", 25.46, ""), ("memang", 25.78, ""), ("sangat", 26.38, "")]),
    (27.82, [("berbaloi.", 26.85, "serif")]),
    (28.90, [("Berminat", 27.88, ""), ("dengan", 28.40, "")]),
    (29.95, [("frame", 28.94, "box")]),
    (31.00, [("magnetic", 30.26, "box"), ("ni,", 30.86, "")]),
    (33.37, [("dapatkan", 31.05, ""), ("di", 31.60, ""), ("beg kuning.", 31.74, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **frame magnetic A3**", x=290, y=1225)

CARDS = [
    dict(kind="check", start=0.2, end=9.05, kicker="01 · LETAK", title="Macam-macam *boleh*",
         items=[("Gambar", 3.78), ("Lukisan", 5.20), ("Poster", 7.34)]),
    dict(kind="icon", start=9.05, end=11.98, kicker="02 · SENANG", title="Senang *dilihat*", icon="star"),
    dict(kind="check", start=11.98, end=15.94, kicker="03 · MAGNET", title="Pelbagai *warna*",
         items=[("Bermagnet", 12.26), ("Pelbagai warna", 13.25), ("Yang ni warna gold", 15.18)]),
    dict(kind="check", start=15.94, end=21.38, kicker="04 · CARA GUNA", title="Buka & *tutup*",
         items=[("Buka", 15.98), ("Masukkan gambar", 17.50), ("Tutup sahaja", 20.58)]),
    dict(kind="check", start=21.38, end=25.42, kicker="05 · TUKAR ISI", title="Bila-bila *masa*",
         items=[("Tukar isi dalam", 21.65), ("Bila-bila masa", 22.62), ("Senang", 24.42)]),
    dict(kind="icon", start=25.42, end=27.84, kicker="06 · HARGA", title="Sangat *berbaloi*", icon="tag"),
]
RAIL = dict(side="right", start=0.2, end=27.84,   # muka di kiri frame
            steps=[(0.2, "Letak"), (9.05, "Senang"), (11.98, "Bermagnet"), (15.94, "Buka tutup"), (21.38, "Tukar isi"), (25.42, "Harga")])
CTA = dict(start=27.84, button_at=31.05, button="Tekan *beg kuning*",
           items=["Saiz A3", "Bermagnet", "Pelbagai warna", "Senang tukar isi"])
