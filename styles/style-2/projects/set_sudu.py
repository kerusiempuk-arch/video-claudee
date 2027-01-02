# Set sudu garpu chopstick + bekas (Drive 1cPWZ-hLEMatd2kSXbHDbDbeh4gZ_KPKp). Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>

# --- potongan, masa ikut video ASAL
REMOVE = [
    (0.00, 0.14),    # jeda sebelum perkataan pertama
    (0.94, 1.57),    # "aa, bagi" (ulangan "bagi")
    (3.42, 4.17),    # "sangat" pertama + bunyi letak barang
    (5.18, 6.18),    # "okey, aa"
    (6.80, 7.15),    # "tengok" pertama ("sudu ni tengok, kita tengok…")
    (8.46, 8.88),    # "okey"
    (12.58, 14.24),  # "okey, aa"
    (17.62, 18.66),  # "okey, aa"
    (24.95, 25.38),  # jeda ambil bekas putih
    (26.14, 26.50),  # jeda ambil bekas pink
    (27.50, 28.06),  # jeda ambil bekas biru
    (28.84, 29.96),  # "okey"
]
SRC_END = 32.29
TAIL = 1.2
AUDIO_END = 32.10

# --- overlay, masa ikut video SELEPAS dipotong
END = 23.59
CAPTION_Y = 655
# kamera naik turun: caption ikut dagu; masa buka bekas (close-up) caption atas produk
CAPTION_YS = [(0, 655), (0.80, 850), (2.65, 740), (3.66, 690), (5.59, 460), (9.07, 900), (10.38, 920), (11.33, 960), (12.45, 920), (13.34, 560), (14.99, 540), (16.67, 880), (17.87, 900), (18.74, 800)]
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (0.80, [("Set", 0.10, ""), ("sudu", 0.28, "box")]),
    (1.81, [("bagi", 0.87, ""), ("untuk", 1.39, ""), ("anak", 1.61, "box")]),
    (2.65, [("buat", 1.85, ""), ("bekal", 2.03, "box"), ("pun", 2.51, "")]),
    (3.66, [("sangat", 2.68, ""), ("sesuai", 3.10, "serif")]),
    (4.28, [("Sudu", 3.70, "box"), ("ni", 3.90, "")]),
    (5.59, [("kita", 4.31, ""), ("tengok", 4.53, ""), ("kat", 4.81, ""), ("dalam dia", 4.97, "box")]),
    (6.44, [("bagi", 5.61, ""), ("garfu", 5.89, "box")]),
    (7.44, [("bagi", 6.59, ""), ("sudu", 6.91, "box")]),
    (9.07, [("dah", 7.51, ""), ("bagi", 7.67, ""), ("sepasang", 8.01, ""), ("chopstick", 8.59, "box")]),
    (10.38, [("Kita", 9.13, ""), ("tutup", 9.33, "box"), ("macam", 9.77, ""), ("ni", 10.11, "")]),
    (11.33, [("lagi", 10.43, ""), ("kemas", 10.71, "serif")]),
    (12.45, [("letak", 11.47, ""), ("dalam", 11.63, ""), ("beg", 12.01, "box"), ("ke", 12.27, "")]),
    (13.34, [("Kalau", 12.53, ""), ("hilang", 12.85, "box")]),
    (14.41, [("pun", 13.39, ""), ("tak", 13.51, ""), ("terasa", 13.69, "box"), ("sangat", 14.09, "")]),
    (14.99, [("sebabnya", 14.49, "")]),
    (16.61, [("harga", 15.03, "box"), ("memang", 15.65, ""), ("sangat", 15.95, ""), ("murah", 16.21, "serif")]),
    (17.87, [("Ada", 16.77, ""), ("pelbagai", 16.93, ""), ("warna", 17.37, "serif")]),
    (18.72, [("warna", 17.95, ""), ("hijau", 18.29, "box")]),
    (19.48, [("warna", 18.84, ""), ("putih", 19.08, "box")]),
    (20.48, [("warna", 19.62, ""), ("pink", 19.98, "box")]),
    (21.26, [("warna", 20.62, ""), ("biru", 20.88, "box")]),
    (21.80, [("Berminat", 21.36, "")]),
    (23.26, [("dapatkan", 21.84, ""), ("di", 22.26, ""), ("beg", 22.40, "box"), ("kuning", 22.64, "box")]),
]
HOOK = dict(start=0.15, end=2.65, text="review **set sudu**", x=350, y=1010)  # dada, antara caption dan produk
CARDS = [
    dict(kind="icon", start=2.65, end=4.28, kicker="01 · BEKAL ANAK", title="Sangat *sesuai*", icon="heart"),
    dict(kind="check", start=4.28, end=9.07, kicker="02 · DAPAT SEKALI", title="Lengkap *satu set*",
         items=[("Garfu", 5.89), ("Sudu", 6.91), ("Sepasang chopstick", 8.59)]),
    dict(kind="check", start=9.07, end=12.45, kicker="03 · SIMPAN", title="Lagi *kemas*",
         items=[("Tutup macam ni", 9.33), ("Letak dalam beg", 12.01)]),
    dict(kind="icon", start=12.45, end=16.67, kicker="04 · HARGA", title="Sangat *murah*", icon="tag"),
    dict(kind="check", start=16.67, end=21.02, kicker="05 · WARNA", title="Pelbagai *warna*",
         items=[("Hijau", 18.29), ("Putih", 19.08), ("Pink & biru", 19.98)]),
]
RAIL = dict(start=2.65, end=21.02, hide=[(9.07, 10.43)], label_x=[620, 124, 124, 124, 124],
            steps=[(2.65, "Bekal"), (4.28, "Satu set"), (9.07, "Kemas"), (12.45, "Murah"), (16.67, "Warna")])
CTA = dict(start=21.02, button_at=21.36, button="Tekan *beg kuning*",
           items=["Garfu, sudu & chopstick", "Hijau, putih, pink, biru", "Harga sangat murah"])
# Cover: t=2.6, --y 850, 2 pil (muka + semua bekas nampak): make_cover.py --style 2 --kicker "garfu · sudu · chopstick" --title "Set *sudu*" --pills "Bekal anak,Pelbagai warna"
