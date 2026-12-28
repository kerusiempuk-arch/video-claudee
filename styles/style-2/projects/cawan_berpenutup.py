# Cawan berpenutup CHERRY (Drive 191fq4iiX2WYA4rIA51iaJRxozuxoDvLb)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> styles/style-2/projects/cawan_berpenutup.py <work_dir>

# Cover: make_cover.py raw 40.1 --style 2 --y 1470 (2 pil) – kad atas kaki, muka + cawan + penutup nampak penuh
REMOVE = [
    (3.87, 4.05),     # "aa" melekat depan "ni"
    (4.44, 4.75),     # "aa" melekat depan "ada penutup"
    (7.40, 7.71),     # "aa" melekat depan "dalam"
    (10.08, 10.45),   # "aa" melekat depan "dia belah luar"
    (19.22, 20.08),   # "okey"
    (24.12, 25.22),   # "lebih…" (mula salah, ayat penuh selepasnya)
    (31.46, 31.84),   # "aa" melekat depan "ni tutup"
    (32.86, 37.53),   # "berminat dengan… berminat dengan aa cawan ni… daripada" (ulangan; simpan yang terakhir)
]
SRC_END = 41.43
TAIL = 0.6

# --- overlay (masa SELEPAS dipotong)
END = 32.63
# Demo tangan sahaja (cawan besar di tengah frame): caption di bawah cawan; muka hanya keluar masa CTA
CAPTION_Y = 1325
CAPTION_Y_CTA = "below"

CAPTIONS = [  # (tamat_kumpulan, [(perkataan, mula, gaya)])
    (1.62, [("Siapa", 0.15, ""), ("nak", 0.5, ""), ("cawan", 0.99, "serif"), ("yang", 1.35, "")]),
    (2.35, [("tak", 1.65, ""), ("tumpah", 1.8, "box")]),
    (3.15, [("Tahan", 2.42, ""), ("panas", 2.76, "box")]),
    (4.26, [("tahan", 3.22, ""), ("sejuk", 3.42, "box"), ("ni", 3.87, "")]),
    (5.21, [("Ada", 4.26, ""), ("penutup", 4.59, "box")]),
    (6.91, [("ada", 5.35, ""), ("pelbagai", 5.61, ""), ("warna", 6.31, "box")]),
    (8.4, [("Dalam", 6.91, ""), ("material", 7.56, ""), ("dia", 8.0, "")]),
    (9.28, [("stainless", 8.44, "serif"), ("steel", 8.93, "serif")]),
    (10.23, [("Dia", 9.28, ""), ("belah", 9.48, ""), ("luar", 9.93, "")]),
    (11.63, [("ada", 10.25, ""), ("salutan", 10.59, "box"), ("macam", 11.23, ""), ("ni", 11.43, "")]),
    (12.58, [("jadinya", 11.68, ""), ("kalau", 12.08, ""), ("kita", 12.38, "")]),
    (13.19, [("pegang", 12.62, ""), ("pun", 12.93, "")]),
    (14.52, [("tangan", 13.23, ""), ("tak", 13.65, ""), ("terasa", 13.88, ""), ("sangat", 14.13, "")]),
    (15.81, [("Pemegang", 14.68, "box"), ("dia", 15.21, ""), ("pun", 15.41, "")]),
    (17.05, [("tengok", 16.02, ""), ("sangat", 16.36, ""), ("selesa", 16.67, "serif")]),
    (17.75, [("nak", 17.07, ""), ("pegang", 17.26, "")]),
    (18.58, [("Air", 17.87, ""), ("panas", 18.11, "box")]),
    (19.34, [("air", 18.75, ""), ("sejuk", 18.97, "box")]),
    (20.09, [("semua", 19.37, ""), ("boleh", 19.64, "serif")]),
    (21.04, [("Dengan", 20.19, ""), ("penutup", 20.59, "box")]),
    (21.69, [("macam", 21.05, ""), ("ni", 21.36, "")]),
    (22.34, [("ketahanan", 21.81, "")]),
    (23.24, [("panas", 22.38, "box"), ("sejuk", 22.82, "box")]),
    (23.99, [("lebih", 23.29, ""), ("lama", 23.57, "serif")]),
    (25.14, [("Ada", 24.21, ""), ("satu", 24.53, ""), ("lagi", 24.71, "")]),
    (25.89, [("yang", 25.19, ""), ("penting", 25.39, "")]),
    (26.54, [("selamat", 26.04, "serif")]),
    (27.75, [("tumpah", 26.61, "box"), ("tak", 27.08, ""), ("terbalik", 27.24, "")]),
    (28.77, [("ni", 27.75, ""), ("tutup", 27.94, ""), ("macam", 28.27, ""), ("ni", 28.5, "")]),
    (29.74, [("Berminat", 28.87, ""), ("dengan", 29.29, "")]),
    (31.15, [("cawan", 29.92, ""), ("berpenutup", 30.2, ""), ("ni", 30.92, "")]),
    (31.7, [("dapatkan", 31.27, ""), ("di", 31.62, "")]),
    (32.63, [("beg", 31.7, "box"), ("kuning", 31.83, "box")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **cawan berpenutup**", x=300, y=1225)

CARDS = [
    dict(kind="check", start=0.3, end=4.20, kicker="01 · TAHAN", title="Panas & *sejuk*",
         items=[("Tak tumpah", 1.8), ("Tahan panas", 2.76), ("Tahan sejuk", 3.42)]),
    dict(kind="check", start=4.26, end=6.85, kicker="02 · PILIHAN", title="Pelbagai *warna*",
         items=[("Ada penutup", 4.59), ("Pelbagai warna", 5.91)]),
    dict(kind="check", start=6.91, end=14.46, kicker="03 · MATERIAL", title="Stainless *steel*",
         items=[("Dalam stainless steel", 8.44), ("Luar ada salutan", 10.59), ("Tangan tak terasa sangat", 13.65)]),
    dict(kind="icon", start=14.52, end=17.71, kicker="04 · PEMEGANG", title="Sangat *selesa*", icon="heart"),
    dict(kind="check", start=17.77, end=24.00, kicker="05 · PANAS SEJUK", title="Semua *boleh*",
         items=[("Air panas", 18.11), ("Air sejuk", 18.97), ("Ketahanan lebih lama", 23.29)]),
    dict(kind="check", start=24.06, end=28.73, kicker="06 · PENTING", title="Lagi *selamat*",
         items=[("Selamat", 26.04), ("Tutup macam ni", 27.94)]),
]
RAIL = dict(start=0.3, end=28.79, steps=[
    (0.3, "Tahan"), (4.26, "Warna"), (6.91, "Material"), (14.52, "Pemegang"), (17.77, "Panas sejuk"), (24.06, "Selamat")])
CTA = dict(start=28.79, button_at=29.69, button="Tekan *beg kuning*",
           items=["Tahan panas & sejuk", "Stainless steel", "Pemegang selesa"])
