# Frame magnetik A3 (Drive 1OwlLo0eqtqJe-wrEisGZjZpm2WDtlSt4)
# Produk sama, saiz A4: styles/style-1/projects/magnetic_frame.py + _v2.py, styles/style-4/projects/magnetic_frame.py
# Cover: make_cover.py raw.mp4 40.3 --style 2 --kicker "gambar · lukisan · poster" --title "Frame *magnetic*" --pills "Saiz A3,Bermagnet,Warna gold" --y 1350
REMOVE = [
    (13.50, 18.42),  # "ada pelbagai warna" (owner: buang) + "yang aku ni bingkai dia…" kali pertama (diulang) + panggil orang + senyap
    (26.12, 30.58),  # "okey, nak tutup" + tunduk ambil barang (tiada suara)
]
SRC_END = 42.65
TAIL = 1.0

# --- overlay, masa ikut video SELEPAS dipotong
END = 32.42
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
    (14.00, [("Yang", 13.06, ""), ("aku", 13.20, ""), ("ni", 13.36, ""), ("bingkai", 13.58, "")]),
    (15.02, [("dia", 14.04, ""), ("warna", 14.26, ""), ("gold.", 14.60, "box")]),
    (16.26, [("Buka", 15.06, "box"), ("macam", 15.60, ""), ("ni.", 16.00, "")]),
    (17.50, [("Kita", 16.32, ""), ("masukkan", 16.58, "box"), ("contoh", 17.18, "")]),
    (18.48, [("gambar", 17.55, "box"), ("dalam", 17.91, ""), ("ni.", 18.25, "")]),
    (19.26, [("Lepas", 18.56, ""), ("tu", 19.10, "")]),
    (20.44, [("kita", 19.30, ""), ("tutup", 19.66, "box"), ("sahaja.", 19.98, "")]),
    (21.64, [("Nak", 20.50, ""), ("tukar", 20.73, "box"), ("isi", 21.06, ""), ("dalam,", 21.36, "")]),
    (23.44, [("bila-bila", 21.70, "serif"), ("masa", 22.34, ""), ("pun", 22.76, ""), ("boleh.", 22.94, "")]),
    (24.50, [("Senang.", 23.50, "box")]),
    (25.88, [("Harga", 24.54, ""), ("memang", 24.86, ""), ("sangat", 25.46, "")]),
    (26.90, [("berbaloi.", 25.93, "serif")]),
    (27.98, [("Berminat", 26.96, ""), ("dengan", 27.48, "")]),
    (29.03, [("frame", 28.02, "box")]),
    (30.08, [("magnetic", 29.34, "box"), ("ni,", 29.94, "")]),
    (32.42, [("dapatkan", 30.13, ""), ("di", 30.68, ""), ("beg kuning.", 30.82, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **frame magnetic A3**", x=290, y=1225)

CARDS = [
    dict(kind="check", start=0.2, end=9.05, kicker="01 · LETAK", title="Macam-macam *boleh*",
         items=[("Gambar", 3.78), ("Lukisan", 5.20), ("Poster", 7.34)]),
    dict(kind="icon", start=9.05, end=11.98, kicker="02 · SENANG", title="Senang *dilihat*", icon="star"),
    dict(kind="check", start=11.98, end=15.02, kicker="03 · MAGNET", title="Warna *gold*",
         items=[("Bermagnet", 12.26), ("Warna gold", 14.26)]),
    dict(kind="check", start=15.02, end=20.46, kicker="04 · CARA GUNA", title="Buka & *tutup*",
         items=[("Buka", 15.06), ("Masukkan gambar", 16.58), ("Tutup sahaja", 19.66)]),
    dict(kind="check", start=20.46, end=24.50, kicker="05 · TUKAR ISI", title="Bila-bila *masa*",
         items=[("Tukar isi dalam", 20.73), ("Bila-bila masa", 21.70), ("Senang", 23.50)]),
    dict(kind="icon", start=24.50, end=26.92, kicker="06 · HARGA", title="Sangat *berbaloi*", icon="tag"),
]
RAIL = dict(side="right", start=0.2, end=26.92,   # muka di kiri frame
            steps=[(0.2, "Letak"), (9.05, "Senang"), (11.98, "Bermagnet"), (15.02, "Buka tutup"), (20.46, "Tukar isi"), (24.50, "Harga")])
CTA = dict(start=26.92, button_at=30.13, button="Tekan *beg kuning*",
           items=["Saiz A3", "Bermagnet", "Warna gold", "Senang tukar isi"])
