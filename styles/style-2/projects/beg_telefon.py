# Beg telefon kalis air (Drive 1yXy8ms4rkacIzDj1QkC8RZrUcCPiOVgB) — produk sama pernah (video lain): style-3 beg_telefon.py, style-4 beg_telefon.py / sarung_waterproof.py / sarung_telefon_hujan.py
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>
# Cover: python3 -I tools/cover/make_cover.py <raw> 8.05 cover.png --style 2 --kicker "hujan · tak basah" --title "Beg *telefon*" --pills "Siap tali,Warna jernih,Touchscreen" --y 1450

# --- potongan, masa ikut video ASAL
REMOVE = [
    (0.0, 0.14),      # senyap sebelum "Beg"
    (13.98, 14.28),   # "aa" sebelum "bawa pergi kerja"
    (17.86, 19.05),   # "okey"
    (22.10, 22.39),   # "okey/jadi" sebelum "berminat"
]
SRC_END = 25.99
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 23.53
CAPTION_Y = 740       # kamera naik turun: kapsyen ~80 px bawah dagu, atas produk
CAPTION_YS = [(0, 700), (1.25, 740), (4.45, 790), (5.55, 880), (6.80, 635), (8.80, 880), (9.65, 980), (13.35, 860), (16.0, 910)]
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.25, [("Beg", 0.16, "box"), ("telefon,", 0.44, "box")]),
    (2.29, [("gantung", 1.30, ""), ("kat", 1.72, ""), ("leher", 1.84, "serif")]),
    (3.05, [("macam", 2.31, ""), ("ni,", 2.65, "")]),
    (4.45, [("siap", 3.11, ""), ("bagi", 3.34, ""), ("tali", 3.62, "box"), ("lagi,", 4.00, "")]),
    (5.55, [("warna", 4.53, ""), ("jernih.", 4.95, "serif")]),
    (6.80, [("Hujan", 5.67, "box"), ("ke,", 5.97, ""), ("basah", 6.14, ""), ("semua,", 6.42, "")]),
    (7.62, [("naik", 6.84, ""), ("motor,", 7.12, "box")]),
    (8.80, [("telefon", 7.69, ""), ("lebih", 8.06, ""), ("selamat,", 8.32, "serif")]),
    (9.65, [("tak", 8.89, ""), ("basah.", 9.04, "box")]),
    (11.38, [("Tengok", 9.74, ""), ("dia punya", 10.30, ""), ("lock", 10.76, "box"), ("dia,", 10.98, "")]),
    (12.16, [("penutup", 11.50, "box"), ("dia", 11.92, "")]),
    (13.35, [("lebih", 12.21, ""), ("meyakinkan.", 12.50, "serif")]),
    (14.34, [("Bawa", 13.39, ""), ("pergi", 13.64, ""), ("kerja", 13.90, "box"), ("ke,", 14.20, "")]),
    (15.20, [("gantung", 14.37, ""), ("kat", 14.75, ""), ("leher", 14.92, "box")]),
    (16.00, [("macam", 15.23, ""), ("ni,", 15.56, "")]),
    (17.00, [("lebih", 16.08, ""), ("selesa.", 16.36, "serif")]),
    (18.00, [("Warna", 17.09, ""), ("jernih,", 17.44, "box")]),
    (19.08, [("dia", 18.08, ""), ("touchscreen", 18.46, "serif")]),
    (19.88, [("tak ada", 19.12, ""), ("masalah.", 19.42, "")]),
    (20.90, [("Berminat", 19.96, ""), ("dengan", 20.47, "")]),
    (22.00, [("beg", 20.96, "box"), ("telefon", 21.18, "box"), ("ni,", 21.62, "")]),
    (23.53, [("dapatkan", 22.08, ""), ("di", 22.40, ""), ("beg kuning.", 22.50, "serif")]),
]

HOOK = dict(start=0.15, end=2.85, text="review **beg telefon**", x=655, y=440)  # dinding kosong kanan kepala

CARDS = [
    dict(kind="check", start=2.90, end=5.60, kicker="01 · TALI", title="Siap *bagi tali*",
         items=[("Gantung kat leher", 3.11), ("Siap bagi tali", 3.62), ("Warna jernih", 4.53)]),
    dict(kind="check", start=5.60, end=9.68, kicker="02 · HUJAN", title="Tak *basah*",
         items=[("Hujan", 5.67), ("Naik motor", 6.84), ("Telefon lebih selamat", 7.69)]),
    dict(kind="check", start=9.68, end=13.33, kicker="03 · LOCK", title="Lebih *meyakinkan*",
         items=[("Ada lock", 10.76), ("Ada penutup", 11.50)]),
    dict(kind="check", start=13.33, end=17.02, kicker="04 · KERJA", title="Lebih *selesa*",
         items=[("Bawa pergi kerja", 13.64), ("Gantung kat leher", 14.37)]),
    dict(kind="check", start=17.02, end=19.12, kicker="05 · JERNIH", title="Boleh *touchscreen*",
         items=[("Warna jernih", 17.09), ("Touchscreen tak ada masalah", 18.46)]),
]
IMAGES = [
    dict(src="assets/products/beg_telefon_waterproof/crop/p4_hujan_motor_crop.jpg", start=6.84, end=8.75),
]
RAIL = dict(start=2.90, end=19.12, side="right",
            steps=[(2.90, "Siap tali"), (5.60, "Tak basah"), (9.68, "Lock"), (13.33, "Selesa"), (17.02, "Jernih")])
CTA = dict(start=19.12, button_at=21.2, button="Tekan *beg kuning*",
           items=["Siap bagi tali", "Telefon tak basah", "Touchscreen tak ada masalah"])
