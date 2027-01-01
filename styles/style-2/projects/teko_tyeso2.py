# Teko Tyeso putih, banding teko lama (Drive 1OS8eFwtzi0tI60YwFg6N8NH2zjSJBvi9) – video lain utk produk sama: teko_tyeso.py
# Bina: python3 -I styles/style-2/build.py <raw.mp4> styles/style-2/projects/teko_tyeso2.py <work_dir>
REMOVE = [
    (0.0, 0.35),      # senyap sebelum "Dua-dua"
    (1.90, 2.075),    # "aa" melekat depan "ni yang lama"
    (9.28, 12.67),    # "aa nak tuang air" cubaan pertama + senyap (diulang penuh)
    (15.74, 15.97),   # "aa" melekat depan "ini tak ada picu"
    (20.85, 21.33),   # "aa" depan "design"
    (26.72, 27.25),   # "okey" depan "berminat"
]
SRC_END = 31.25
TAIL = 1.2
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}   # teko putih: nilai sama dengan teko_tyeso.py
# --- overlay, masa ikut video SELEPAS dipotong
END = 24.36
CAPTION_Y = 655
# kamera bergerak antara teko lama / baru: caption ikut dagu, atau bawah teko bila close-up
CAPTION_YS = [(0, 800), (1.5, 640), (2.80, 1325), (4.75, 800), (8.55, 1325), (17.25, 740)]
CAPTION_Y_CTA = "below"

CAPTIONS = [  # (tamat_kumpulan, [(perkataan, mula, gaya)])
    (1.50, [("Dua-dua", 0.13, "box"), ("ni", 0.62, ""), ("teko.", 0.86, "")]),
    (2.80, [("Ni", 1.56, ""), ("yang", 1.83, ""), ("lama,", 2.12, "serif")]),
    (4.12, [("ini", 2.88, ""), ("yang", 3.19, ""), ("baru.", 3.50, "box")]),
    (5.90, [("Ini", 4.20, ""), ("daripada", 4.80, ""), ("Tyeso.", 5.26, "serif")]),
    (7.42, [("Ini", 5.96, ""), ("terbalik,", 6.16, ""), ("tumpah.", 6.78, "serif")]),
    (8.52, [("Ini", 7.48, ""), ("tak", 7.77, "box"), ("tumpah.", 7.92, "box")]),
    (9.34, [("Nak", 8.61, ""), ("tuang", 8.80, ""), ("air,", 9.05, "")]),
    (10.36, [("tekan", 9.39, ""), ("picu", 9.69, "box"), ("ni,", 9.98, "")]),
    (11.36, [("baru", 10.43, ""), ("air", 10.65, ""), ("keluar.", 10.88, "serif")]),
    (12.70, [("Ini", 11.43, ""), ("tak ada", 12.19, ""), ("picu,", 12.37, "box")]),
    (13.58, [("tak", 12.75, ""), ("ada", 12.90, ""), ("apa.", 13.20, "")]),
    (15.12, [("Terbalik", 13.67, "box"), ("ke", 14.20, ""), ("apa", 14.42, ""), ("semua,", 14.62, "")]),
    (15.74, [("habis.", 15.21, "serif")]),
    (17.24, [("Design", 15.84, "box"), ("sangat", 16.49, ""), ("menarik.", 16.75, "serif")]),
    (18.58, [("Ada", 17.33, ""), ("pelbagai", 17.58, ""), ("warna.", 18.02, "box")]),
    (19.62, [("Pemegang", 18.69, "box"), ("pun", 19.12, "")]),
    (20.48, [("sangat", 19.69, ""), ("menarik.", 19.95, "serif")]),
    (21.55, [("Berminat", 20.58, ""), ("dengan", 21.05, "")]),
    (23.38, [("teko", 21.62, ""), ("daripada", 22.34, ""), ("Tyeso ni,", 22.72, "")]),
    (24.36, [("klik", 23.46, ""), ("beg kuning.", 23.60, "box")]),
]
HOOK = dict(start=0.15, end=1.80, text="review **teko Tyeso**", x=350, y=1310)
CARDS = [
    dict(kind="vs", start=0.15, end=4.12, kicker="TUKAR TEKO", old="Yang lama", new="Yang baru", new_at=3.40),
    dict(kind="icon", start=4.14, end=5.88, kicker="01 · JENAMA", title="Teko *Tyeso*", icon="star"),
    dict(kind="vs", start=5.90, end=9.25, kicker="02 · BILA TERBALIK", old="Tumpah", new="Tak tumpah", new_at=7.77),
    dict(kind="check", start=9.27, end=11.36, kicker="03 · PICU", title="Tekan, *baru keluar*",
         items=[("Tekan picu", 9.77), ("Air keluar", 10.88)]),
    dict(kind="vs", start=11.38, end=15.66, kicker="04 · TEKO LAMA · TYESO", old="Tiada picu", new="Ada picu", new_at=13.67),
    dict(kind="check", start=15.68, end=18.56, kicker="05 · DESIGN", title="Design & *warna*",
         items=[("Design menarik", 16.75), ("Pelbagai warna", 18.02)]),
    dict(kind="icon", start=18.58, end=20.46, kicker="06 · PEMEGANG", title="Sangat *menarik*", icon="heart"),
]
RAIL = dict(start=4.14, end=20.46, steps=[
    (4.14, "Tyeso"), (5.90, "Tak tumpah"), (9.27, "Tekan picu"), (11.38, "Teko lama"), (15.68, "Design"), (18.58, "Pemegang")],
    hide=[(5.90, 7.50)])   # muka lalu di kiri masa tunjuk teko lama
CTA = dict(start=20.48, button_at=21.62, button="Tekan *beg kuning*",
           items=["Terbalik, tak tumpah", "Tekan picu, baru air keluar", "Ada pelbagai warna"])
# Cover: python3 -I tools/cover/make_cover.py <raw.mp4> 24.4 <cover.png> --style 2 --kicker "Terbalik · tak tumpah" --title "Teko *Tyeso*" --pills "Tekan picu,Pelbagai warna" --y 1480 --bright 0.06
