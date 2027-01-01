# Sarung telefon kalis air (Drive 1nZVH8krlxYhX29I_d8ttIvIgvsDcKSFl) — produk sama pernah (video lain): style-2 beg_telefon.py, style-3 beg_telefon.py, style-4 beg_telefon.py / sarung_waterproof.py / sarung_telefon_hujan.py
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>
# Cover: python3 -I tools/cover/make_cover.py <raw> 29.4 cover.png --style 2 --kicker "hujan ribut · tak basah" --title "Sarung *telefon*" --pills "Kalis air,Lutsinar,Touchscreen" --y 1380 --bright 0.14

# --- potongan, masa ikut video ASAL
REMOVE = [
    (0.0, 0.14),      # senyap sebelum "Sarung"
    (3.40, 4.56),     # "untuk nak, aa" (ayat tak jadi)
    (6.20, 6.55),     # "okey"
    (7.08, 7.28),     # jeda dalam "but-ton"
    (15.32, 15.71),   # "nak" sebelum "kita butangkan"
    (16.88, 17.83),   # "okey, aa"
    (21.05, 21.95),   # "okey, aa"
    (26.26, 27.02),   # "aa" sebelum "touchscreen"
]
SRC_END = 30.32
TAIL = 1.2
BRIGHTEN = {"exposure": 0.35, "shadows": 0.45, "blacks": 0.1}

# --- overlay, masa ikut video SELEPAS dipotong
END = 24.90
CAPTION_Y = 655
CAPTION_YS = [(0, 700), (2.04, 1325), (14.27, 655), (14.75, 635), (16.15, 655), (17.48, 635), (19.00, 655)]  # dada -> bawah produk (tangan sahaja) -> dada; 635 masa gambar

CAPTIONS = [
    (1.27, [("Sarung", 0.06, ""), ("telefon", 0.50, "box")]),
    (2.02, [("kalis", 1.29, ""), ("air.", 1.70, "serif")]),
    (3.14, [("Tengok", 2.04, ""), ("kat", 2.52, ""), ("atas", 2.71, "box"), ("ni,", 2.95, "")]),
    (4.82, [("bahagian", 3.22, ""), ("nak letak", 3.74, ""), ("telefon", 4.20, "box"), ("ni.", 4.60, "")]),
    (5.76, [("Dia", 4.84, ""), ("ada", 5.02, ""), ("button,", 5.18, "box")]),
    (7.05, [("ada", 5.79, ""), ("dua", 6.20, "serif"), ("macam", 6.50, ""), ("ni.", 6.74, "")]),
    (7.92, [("Cara", 7.08, "box"), ("dia,", 7.38, "")]),
    (8.72, [("kita", 7.94, ""), ("buka,", 8.20, "serif")]),
    (10.32, [("kita", 8.74, ""), ("masukkan", 8.90, ""), ("telefon", 9.34, "box"), ("dalam ni.", 9.84, "")]),
    (12.18, [("Kemudian, ni", 10.34, ""), ("dia ada", 11.16, ""), ("seal", 11.58, "box"), ("dia.", 11.84, "")]),
    (13.10, [("Kita", 12.24, ""), ("tutup", 12.44, ""), ("seal,", 12.78, "box")]),
    (14.24, [("kita", 13.12, ""), ("butangkan", 13.34, "serif"), ("sahaja.", 13.90, "")]),
    (15.16, [("Kalau", 14.28, ""), ("nak", 14.57, ""), ("charge,", 14.79, "box")]),
    (16.18, [("tak payah", 15.20, ""), ("nak", 15.66, ""), ("buka.", 15.84, "serif")]),
    (17.46, [("Ni", 16.22, ""), ("boleh", 16.40, ""), ("belah bawah", 16.66, "box"), ("ni.", 17.24, "")]),
    (18.98, [("Hujan ribut", 17.50, "box"), ("ke", 18.10, ""), ("apa", 18.36, ""), ("semua,", 18.62, "")]),
    (20.06, [("telefon", 19.02, ""), ("selamat.", 19.46, "serif")]),
    (20.90, [("Dia", 20.08, ""), ("tak", 20.26, ""), ("basah.", 20.44, "box")]),
    (21.70, [("Dia", 20.94, ""), ("lutsinar,", 21.14, "serif")]),
    (23.20, [("touchscreen", 21.72, "box"), ("tak ada", 22.30, ""), ("masalah.", 22.56, "")]),
    (24.90, [("Berminat,", 23.30, ""), ("dapatkan", 23.72, ""), ("di", 24.08, ""), ("beg kuning.", 24.16, "serif")]),
]

HOOK = dict(start=0.15, end=3.05, text="review **sarung telefon**", x=44, y=330)  # dinding/rak kosong kiri kepala

CARDS = [
    dict(kind="check", start=3.15, end=7.05, kicker="01 · BUTTON", title="Letak *telefon*",
         items=[("Bahagian letak telefon", 3.50), ("Ada button", 5.18), ("Ada dua button", 6.20)]),
    dict(kind="check", start=7.05, end=10.33, kicker="02 · CARA DIA", title="Buka & *masukkan*",
         items=[("Buka", 8.20), ("Masukkan telefon", 8.90)]),
    dict(kind="check", start=10.33, end=14.26, kicker="03 · SEAL", title="Tutup *seal*",
         items=[("Ada seal", 11.58), ("Tutup seal", 12.44), ("Butangkan sahaja", 13.34)]),
    dict(kind="check", start=14.26, end=17.48, kicker="04 · CHARGE", title="Tak payah *buka*",
         items=[("Nak charge, tak payah buka", 15.20), ("Boleh belah bawah", 16.66)]),
    dict(kind="check", start=17.48, end=20.90, kicker="05 · HUJAN", title="Dia *tak basah*",
         items=[("Hujan ribut", 17.60), ("Telefon selamat", 19.02), ("Tak basah", 20.26)]),
]
IMAGES = [  # gambar listing produk sama (owner)
    dict(src="assets/products/beg_telefon_waterproof/crop/p8_cas_crop.jpg", start=14.75, end=16.15),
    dict(src="assets/products/beg_telefon_waterproof/crop/p4_hujan_motor_crop.jpg", start=17.50, end=18.98),
]
RAIL = dict(start=3.15, end=20.90, side="right",
            steps=[(3.15, "Button"), (7.05, "Cara dia"), (10.33, "Seal"), (14.26, "Charge"), (17.48, "Tak basah")])
CTA = dict(start=20.90, button_at=22.6, button="Tekan *beg kuning*",
           items=["Kalis air", "Lutsinar", "Touchscreen tak ada masalah"])
