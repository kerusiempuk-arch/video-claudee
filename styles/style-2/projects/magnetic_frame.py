# Magnetic Frame A4 (Drive 114YiUsrkVFBnYQpps2JGcmSOp0tGM4Zp)
# Tiada filler jelas ("Nah," dan "Dah ada" dikekalkan – sebahagian ayat). Klip habis 32.71, "kuning" tamat ~31.86
# → CTA mula pada "Berminat" (macam detergent_diy.py).
# Cover: make_cover.py raw.mp4 27.5 --style 2 --kicker "A4 · BERMAGNET" --title "Magnetic *frame*" --pills "Tepi bermagnet,Melekat sendiri" --y 1400 (produk penuh di dada→pinggang, kad di kaki)
REMOVE = []
SRC_END = 32.45
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 30.65
CAPTION_Y = 655

CAPTIONS = [
    (2.00, [("Magnetic", 0.23, "box"), ("frame.", 1.21, "serif")]),
    (3.13, [("Nak", 2.00, ""), ("letak", 2.18, ""), ("gambar", 2.48, "box"), ("ke?", 2.85, "")]),
    (4.28, [("Ataupun", 3.13, ""), ("kita", 3.44, ""), ("nak", 3.74, ""), ("letak", 4.12, "")]),
    (5.95, [("barang-barang", 4.28, "box"), ("lain-lain", 5.01, "")]),
    (7.02, [("yang", 5.95, ""), ("penting,", 6.02, "serif")]),
    (8.53, [("seperti", 7.02, ""), ("nota", 7.85, "box"), ("ke", 8.41, "")]),
    (9.76, [("apa", 8.53, ""), ("semua.", 8.98, "")]),
    (11.32, [("Tanda", 9.76, ""), ("amaran.", 10.25, "serif")]),
    (12.20, [("Papan", 11.32, ""), ("tanda", 11.49, "box"), ("ke?", 11.88, "")]),
    (13.40, [("Sangat", 12.20, ""), ("sesuai.", 12.69, "serif")]),
    (14.80, [("Nah,", 13.40, ""), ("dia", 13.60, ""), ("bermagnet", 13.90, "box"), ("ni.", 14.42, "")]),
    (16.06, [("Ni", 14.80, ""), ("bahagian", 14.92, ""), ("tepi", 15.28, "box"), ("ni,", 15.56, "")]),
    (17.40, [("keliling", 16.06, ""), ("ni,", 16.33, ""), ("dia", 16.79, ""), ("magnetic.", 16.87, "serif")]),
    (18.30, [("Nah,", 17.40, ""), ("tutup", 17.60, ""), ("dia", 17.86, ""), ("akan", 18.05, "")]),
    (19.77, [("melekat", 18.30, "box"), ("dengan", 18.74, ""), ("sendiri.", 19.11, "serif")]),
    (20.83, [("Bahagian", 19.77, ""), ("tepi", 20.21, ""), ("ni", 20.54, "")]),
    (21.64, [("warna", 20.83, ""), ("gold.", 21.13, "serif")]),
    (22.27, [("Dah", 21.64, ""), ("ada", 21.83, ""), ("lagi", 22.02, "")]),
    (23.15, [("warna", 22.27, ""), ("lain.", 22.58, "box")]),
    (24.04, [("Lagi", 23.15, ""), ("satu", 23.30, ""), ("dia", 23.67, ""), ("ada", 23.82, "")]),
    (25.08, [("pelbagai", 24.04, "box"), ("size.", 24.63, "serif")]),
    (26.44, [("Yang", 25.08, ""), ("ni,", 25.23, ""), ("size", 25.67, ""), ("A4.", 26.04, "box")]),
    (27.38, [("Berminat", 26.44, ""), ("dengan", 26.93, "")]),
    (28.64, [("magnetic", 27.38, ""), ("frame", 28.01, "box"), ("ni,", 28.35, "")]),
    (29.44, [("dapatkan", 28.64, ""), ("di", 29.24, "")]),
    (30.65, [("beg kuning", 29.44, "serif")]),
]

HOOK = dict(start=0.15, end=2.0, text="review **magnetic frame**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.00, end=13.40, kicker="01 · SESUAI", title="Sangat *sesuai*",
         items=[("Letak gambar", 2.48), ("Nota penting", 7.85), ("Tanda amaran", 10.25), ("Papan tanda", 11.49)]),
    dict(kind="icon", start=13.40, end=17.40, kicker="02 · MAGNET", title="Tepi *bermagnet*", icon="bolt"),
    dict(kind="icon", start=17.40, end=19.77, kicker="03 · TUTUP", title="Melekat *sendiri*", icon="shield"),
    dict(kind="check", start=19.77, end=26.44, kicker="04 · PILIHAN", title="Warna & *saiz*",
         items=[("Warna gold", 21.13), ("Ada warna lain", 22.58), ("Pelbagai saiz", 24.04), ("Saiz A4", 26.04)]),
]
RAIL = dict(start=2.00, end=26.44, steps=[(2.00, "Sesuai"), (13.40, "Magnet"), (17.40, "Melekat"), (19.77, "Pilihan")])
CTA = dict(start=26.44, button_at=28.45,  # klip habis terus selepas "beg kuning" → CTA mula pada "Berminat"
           button="Tekan *beg kuning*",
           items=["Gambar, nota & papan tanda", "Tepi bermagnet", "Tutup melekat sendiri", "Warna gold · saiz A4"])
