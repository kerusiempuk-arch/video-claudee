# Puzzle matematik (Drive 1u2ljrPjK_nf9YeSb0jcPmSKwP-aZiO_j). Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>

# --- potongan, masa ikut video ASAL
REMOVE = [
    (0.00, 0.20),    # jeda sebelum perkataan pertama
    (15.50, 15.94),  # "aa" sebelum "sangat menarik"
]
SRC_END = 23.08
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 21.32
CAPTION_Y = 655      # dada, bawah dagu (dagu ~400-600); produk di pinggang

CAPTIONS = [
    (1.48, [("Puzzle", 0.09, "box"), ("matematik", 0.48, "box")]),
    (2.47, [("ada", 1.52, ""), ("nombor", 1.68, "box"), ("asas", 2.09, "box")]),
    (3.72, [("daripada", 2.49, ""), ("kosong", 3.12, "box")]),
    (4.72, [("sampai", 3.75, ""), ("sembilan", 4.12, "box")]),
    (6.40, [("Dan", 4.78, ""), ("juga", 4.95, ""), ("operasi", 5.37, "box"), ("asas", 5.90, "box")]),
    (8.12, [("tambah", 6.44, "box"), ("tolak", 6.77, "box"), ("darab", 7.13, "box"), ("bahagi", 7.56, "box")]),
    (9.16, [("dan", 8.16, ""), ("juga", 8.25, ""), ("sama", 8.51, "box"), ("dengan", 8.77, "box")]),
    (10.66, [("Berwarna-warni", 9.18, "serif")]),
    (11.84, [("bagi", 10.70, ""), ("kepada", 10.86, ""), ("anak-anak", 11.22, "box")]),
    (13.11, [("yang", 11.86, ""), ("baru", 12.07, ""), ("nak", 12.34, ""), ("belajar", 12.54, "box")]),
    (14.90, [("baru nak", 13.15, ""), ("mengenal", 13.60, ""), ("nombor", 14.13, "box"), ("tu", 14.69, "")]),
    (15.92, [("Sangat", 14.97, ""), ("menarik", 15.33, "serif")]),
    (17.17, [("belajar", 15.97, "box"), ("sambil", 16.35, ""), ("bermain", 16.72, "box")]),
    (18.28, [("Berwarna-warni", 17.22, "serif")]),
    (19.24, [("sangat", 18.32, ""), ("cantik", 18.72, "serif")]),
    (20.32, [("Berminat,", 19.30, ""), ("dapatkan", 19.85, "")]),
    (21.10, [("di", 20.35, ""), ("beg", 20.50, "box"), ("kuning", 20.72, "box")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **puzzle matematik**", x=180, y=1400)  # bawah produk; dada untuk kad 01/02
# Kad 01 & 02 dinaikkan ke dada (top 790) sebab puzzle dipegang rendah (y ~1100-1640) pada 1.5-9.2 s. Lepas build.py jalankan:
#   sed -i -E 's/(class="clip cw"[^>]*style="top:)[0-9]+px/\1790px/' <work_dir>/compositions/card1.html <work_dir>/compositions/card2.html
CARDS = [
    dict(kind="check", start=1.50, end=4.80, kicker="01 · NOMBOR", title="Nombor *asas*",
         items=[("Nombor asas", 2.09), ("0 sampai 9", 3.12)]),
    dict(kind="check", start=4.80, end=9.18, kicker="02 · OPERASI", title="Operasi *asas*",
         items=[("Tambah & tolak", 6.44), ("Darab & bahagi", 7.13), ("Sama dengan", 8.51)]),
    dict(kind="icon", start=9.18, end=10.72, kicker="03 · WARNA", title="Berwarna-*warni*", icon="star"),
    dict(kind="check", start=10.72, end=14.95, kicker="04 · SESUAI", title="Untuk *anak-anak*",
         items=[("Baru nak belajar", 12.07), ("Baru nak mengenal nombor", 13.15)]),
    dict(kind="icon", start=14.95, end=17.20, kicker="05 · MENARIK", title="Belajar sambil *bermain*", icon="heart"),
]
RAIL = dict(start=1.50, end=17.20, side="right",
            steps=[(1.50, "Nombor"), (4.80, "Operasi"), (9.18, "Warna"), (10.72, "Anak-anak"), (14.95, "Menarik")])
CTA = dict(start=17.20, button_at=19.10, button="Tekan *beg kuning*",
           items=["Nombor 0 sampai 9", "Tambah, tolak, darab, bahagi", "Berwarna-warni & cantik"])
# Cover: t=22.2, --y 700, 2 pil (kad di dada, muka + 3 puzzle nampak): make_cover.py --style 2 --kicker "nombor 0–9 · operasi asas" --title "Puzzle *matematik*" --pills "Belajar sambil bermain,Berwarna-warni"
