# Test Pen (dua batang, kesan voltage tanpa sentuh dawai) (Drive 1m0blQu0L1-hkIuqnE8ULQS_A2usyGZW2) — produk sama dgn styles/style-1/projects/testpen.py & testpen_v2.py, video lain
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)

# --- potongan (build.py), masa ikut video ASAL
REMOVE = [
    (0.00, 0.28),    # senyap di awal
    (1.02, 1.50),    # "aa" sebelum "tengok"
    (12.20, 12.62),  # "okey" sebelum "dah menyala"
    (13.48, 14.16),  # "okey" sebelum "kalau"
    (18.16, 18.45),  # "aa" sebelum "ni dia"
    (20.10, 20.71),  # "aa" sebelum "walaupun"
    (23.08, 23.94),  # "okey" + "aa" sebelum "lebih"
    (24.82, 26.52),  # ulangan pertama "berminat dapa-"
]
SRC_END = 28.55
TAIL = 1.2

# --- overlay (build.py), masa ikut video SELEPAS dipotong
END = 21.45
CAPTION_Y = 1325           # test pen + soket di tengah skrin → caption bawah produk, atas kad
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (0.78, [("Test pen.", 0.08, "box")]),
    (2.24, [("Tengok", 0.80, ""), ("cara", 1.26, ""), ("aku guna.", 1.62, "serif")]),
    (2.78, [("Ni,", 2.26, "")]),
    (4.55, [("letak", 2.82, ""), ("kat luar", 3.48, "box"), ("sahaja", 4.00, "")]),
    (5.48, [("dah", 4.59, ""), ("menyala.", 4.72, "serif")]),
    (6.48, [("Ni", 5.52, ""), ("pun", 5.78, ""), ("sama.", 5.90, "box")]),
    (7.46, [("Letak", 6.52, ""), ("kat luar", 6.88, "box"), ("sahaja", 7.16, "")]),
    (8.34, [("dah", 7.48, ""), ("menyala.", 7.60, "serif")]),
    (9.18, [("Sekarang", 8.38, ""), ("aku", 8.84, "")]),
    (10.48, [("letak", 9.20, ""), ("kat", 9.38, ""), ("dawai", 9.50, "box"), ("belakang.", 10.00, "")]),
    (11.34, [("Dah", 10.54, ""), ("menyala.", 10.67, "serif")]),
    (12.54, [("Kalau", 11.38, ""), ("test pen", 11.72, ""), ("biasa,", 12.14, "box")]),
    (13.95, [("kita", 12.56, ""), ("kena", 12.80, ""), ("sentuh", 12.98, "box"), ("dawai,", 13.34, "box")]),
    (14.95, [("baru", 14.00, ""), ("dia", 14.24, ""), ("menyala.", 14.43, "")]),
    (16.30, [("Ni", 14.98, ""), ("dia dapat", 15.20, ""), ("kesan", 15.84, "")]),
    (16.62, [("voltage", 16.33, "box")]),
    (17.50, [("walaupun", 16.66, "")]),
    (18.53, [("tak sentuh", 17.54, "box"), ("dawai.", 18.06, "box")]),
    (19.50, [("Lebih", 18.57, ""), ("selamat.", 18.93, "serif")]),
    (20.04, [("Berminat?", 19.54, "")]),
    (21.45, [("Dapatkan", 20.07, ""), ("di", 20.50, ""), ("beg kuning.", 20.68, "box")]),
]
HOOK = dict(start=0.15, end=2.65, text="review **test pen**", x=350, y=1225)
CARDS = [
    dict(kind="check", start=2.82, end=8.28, kicker="01 · LETAK DI LUAR", title="Dah *menyala*",
         items=[("Letak kat luar sahaja", 3.48), ("Dah menyala", 4.72), ("Yang ni pun sama", 5.78)]),
    dict(kind="check", start=8.38, end=11.30, kicker="02 · DAWAI", title="Letak kat *dawai*",
         items=[("Dawai belakang", 9.50), ("Dah menyala", 10.67)]),
    dict(kind="vs", start=11.38, end=16.27, kicker="TEST PEN BIASA · YANG INI", old="Kena sentuh", new="Tak sentuh", new_at=14.98),
    dict(kind="check", start=16.33, end=18.50, kicker="03 · VOLTAGE", title="Dapat *kesan*",
         items=[("Kesan voltage", 16.45), ("Tak sentuh dawai", 17.54)]),
]
RAIL = dict(start=2.82, end=18.50, steps=[(2.82, "Letak di luar"), (8.38, "Dawai"), (11.38, "Banding"), (16.33, "Voltage")])
CTA = dict(start=18.55, button_at=19.25, button="Tekan *beg kuning*",
           items=["Tak sentuh dawai", "Dapat kesan voltage", "Lebih selamat"])
# Cover: python3 -I tools/cover/make_cover.py $W/raw.mp4 26.8 $W/cover.png --style 2 --kicker "tak sentuh dawai · dah menyala" \
#   --title "Test *pen*" --pills "Kesan voltage,Lebih selamat" --y 1200
