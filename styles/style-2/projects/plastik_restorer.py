# Plastik restorer "Back to Black" (Drive 1VuHQEOLXws_vn4JLyH14Xl16KFI2duVi)
REMOVE = [
    (0.00, 0.97),   # "okay" (penuh)
    (2.06, 2.62),   # "aa"
    (4.15, 6.69),   # "okay, aa" + jeda
    (8.86, 9.69),   # "okay, aa"
    (12.40, 12.68), # "nah"
    (15.71, 16.14), # "okay"
    (18.52, 18.98), # "aa"
    (20.48, 21.24), # "okey, aa"
    (28.20, 28.72), # "loh"
    (31.09, 34.14), # "aa, la boss, seh weh"
]
SRC_END = 38.1
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 27.28
CAPTION_Y = 655

CAPTIONS = [
    (1.63, [("Tengok", 0.02, ""), ("aku", 0.71, ""), ("buat.", 0.98, "serif")]),
    (2.70, [("Bahagian", 1.63, "box"), ("sini", 2.08, ""), ("aku", 2.31, ""), ("buat,", 2.48, "")]),
    (3.82, [("bahagian", 2.70, ""), ("sini", 3.29, ""), ("aku", 3.60, "")]),
    (4.88, [("belum", 3.82, "box"), ("buat", 4.20, ""), ("lagi.", 4.49, "")]),
    (6.32, [("Nampak", 4.88, ""), ("perbezaan", 5.36, "box"), ("dia", 6.24, "")]),
    (7.20, [("seperti", 6.32, ""), ("baru.", 6.88, "serif")]),
    (8.78, [("Ini", 7.20, ""), ("aku", 7.48, ""), ("menggunakan", 7.76, "")]),
    (10.50, [("plastik", 8.78, "box"), ("restorer.", 9.46, "serif")]),
    (11.63, [("Sekarang", 10.50, ""), ("aku", 11.01, ""), ("buatkan", 11.19, "")]),
    (12.90, [("semua", 11.63, ""), ("bahagian", 11.95, "box"), ("ini.", 12.45, "")]),
    (14.47, [("Nampak", 12.90, ""), ("berkilat", 13.29, "box"), ("balik", 13.78, ""), ("dah.", 14.25, "")]),
    (15.97, [("Sangat", 14.47, ""), ("senang", 14.87, "serif"), ("nak", 15.27, ""), ("buat.", 15.46, "")]),
    (17.33, [("Dashboard", 15.97, "box"), ("kereta,", 16.69, "")]),
    (18.47, [("bahagian", 17.33, ""), ("pintu", 17.90, "box"), ("kereta,", 18.13, "")]),
    (19.99, [("ataupun", 18.47, ""), ("bahagian", 19.04, ""), ("motor", 19.60, "box")]),
    (20.87, [("yang", 19.99, ""), ("plastik", 20.40, "serif"), ("itu.", 20.69, "")]),
    (22.22, [("Yang", 20.87, ""), ("dah", 21.15, ""), ("nampak", 21.36, ""), ("pudar,", 21.79, "box")]),
    (23.27, [("pakai", 22.22, ""), ("ini", 22.57, ""), ("saja.", 22.80, "serif")]),
    (24.19, [("Berminat", 23.27, ""), ("dengan", 23.76, "")]),
    (25.41, [("plastik", 24.19, "box"), ("restorer", 24.69, ""), ("ni,", 25.27, "")]),
    (26.12, [("dapatkan", 25.41, ""), ("di", 25.98, "")]),
    (27.28, [("beg kuning.", 26.12, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **plastic restorer**", x=350, y=860)

CARDS = [
    dict(kind="vs", start=3.0, end=10.50, kicker="SEBELUM · SELEPAS", old="Pudar", new="Baru", new_at=6.88),
    dict(kind="icon", start=10.50, end=14.47, kicker="01 · BERKILAT", title="Berkilat *balik*", icon="star"),
    dict(kind="icon", start=14.47, end=15.97, kicker="02 · SENANG", title="Senang *buat*", icon="bolt"),
    dict(kind="check", start=15.97, end=20.87, kicker="03 · SESUAI", title="Semua *plastik*",
         items=[("Dashboard kereta", 15.97), ("Pintu kereta", 17.33), ("Plastik motor", 19.04)]),
    dict(kind="icon", start=20.87, end=23.27, kicker="PUDAR", title="Pakai *ini saja*", icon="shield"),
]
RAIL = dict(start=10.50, end=20.87, steps=[(10.50, "Berkilat"), (14.47, "Senang"), (15.97, "Sesuai")])
CTA = dict(start=23.27, button_at=25.08, button="Tekan *beg kuning*",
           items=["Plastik pudar nampak baru", "Berkilat balik", "Senang nak buat", "Dashboard, pintu & motor"])
