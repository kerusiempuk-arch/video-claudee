# Plastik restorer "Back to Black" (Drive 1VuHQEOLXws_vn4JLyH14Xl16KFI2duVi)
REMOVE = [
    (0.00, 0.60),   # "okay"
    (2.06, 2.62),   # "aa"
    (4.30, 6.69),   # "okay, aa" + jeda
    (8.96, 9.69),   # "okay, aa"
    (12.40, 12.68), # "nah"
    (15.71, 16.14), # "okay"
    (18.52, 18.97), # "aa"
    (20.48, 21.22), # "okey, aa"
    (28.20, 28.72), # "loh"
    (31.09, 34.14), # "aa, la boss, seh weh"
]
SRC_END = 38.1
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 27.93
CAPTION_Y = 655

CAPTIONS = [
    (2.00, [("Tengok", 0.54, ""), ("aku", 1.08, ""), ("buat.", 1.35, "serif")]),
    (3.22, [("Bahagian", 2.00, "box"), ("sini", 2.45, ""), ("aku", 2.68, ""), ("buat,", 2.85, "")]),
    (4.34, [("bahagian", 3.22, ""), ("sini", 3.81, ""), ("aku", 4.12, "")]),
    (5.50, [("belum", 4.34, "box"), ("buat", 4.72, ""), ("lagi.", 5.01, "")]),
    (6.94, [("Nampak", 5.50, ""), ("perbezaan", 5.98, "box"), ("dia", 6.86, "")]),
    (7.82, [("seperti", 6.94, ""), ("baru.", 7.50, "serif")]),
    (9.40, [("Ini", 7.82, ""), ("aku", 8.10, ""), ("menggunakan", 8.38, "")]),
    (11.12, [("plastik", 9.40, "box"), ("restorer.", 10.08, "serif")]),
    (12.25, [("Sekarang", 11.12, ""), ("aku", 11.63, ""), ("buatkan", 11.81, "")]),
    (13.52, [("semua", 12.25, ""), ("bahagian", 12.57, "box"), ("ini.", 13.07, "")]),
    (15.12, [("Nampak", 13.52, ""), ("berkilat", 13.92, "box"), ("balik", 14.41, ""), ("dah.", 14.88, "")]),
    (16.62, [("Sangat", 15.12, ""), ("senang", 15.52, "serif"), ("nak", 15.92, ""), ("buat.", 16.11, "")]),
    (17.98, [("Dashboard", 16.62, "box"), ("kereta,", 17.34, "")]),
    (19.12, [("bahagian", 17.98, ""), ("pintu", 18.55, "box"), ("kereta,", 18.78, "")]),
    (20.64, [("ataupun", 19.12, ""), ("bahagian", 19.69, ""), ("motor", 20.25, "box")]),
    (21.52, [("yang", 20.64, ""), ("plastik", 21.05, "serif"), ("itu.", 21.34, "")]),
    (22.87, [("Yang", 21.52, ""), ("dah", 21.80, ""), ("nampak", 22.01, ""), ("pudar,", 22.44, "box")]),
    (23.92, [("pakai", 22.87, ""), ("ini", 23.22, ""), ("saja.", 23.45, "serif")]),
    (24.84, [("Berminat", 23.92, ""), ("dengan", 24.41, "")]),
    (26.06, [("plastik", 24.84, "box"), ("restorer", 25.34, ""), ("ni,", 25.92, "")]),
    (26.77, [("dapatkan", 26.06, ""), ("di", 26.63, "")]),
    (27.93, [("beg kuning.", 26.77, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **plastik restorer**", x=350, y=860)

CARDS = [
    dict(kind="vs", start=3.0, end=11.12, kicker="SEBELUM · SELEPAS", old="Pudar", new="Baru", new_at=7.50),
    dict(kind="icon", start=11.12, end=15.12, kicker="01 · BERKILAT", title="Berkilat *balik*", icon="star"),
    dict(kind="icon", start=15.12, end=16.62, kicker="02 · SENANG", title="Senang *buat*", icon="bolt"),
    dict(kind="check", start=16.62, end=21.52, kicker="03 · SESUAI", title="Semua *plastik*",
         items=[("Dashboard kereta", 16.62), ("Pintu kereta", 17.98), ("Plastik motor", 19.69)]),
    dict(kind="icon", start=21.52, end=23.92, kicker="PUDAR", title="Pakai *ni saja*", icon="shield"),
]
RAIL = dict(start=11.12, end=21.52, steps=[(11.12, "Berkilat"), (15.12, "Senang"), (16.62, "Sesuai")])
CTA = dict(start=23.92, button_at=25.73, button="Tekan *beg kuning*",
           items=["Plastik pudar nampak baru", "Berkilat balik", "Senang nak buat", "Dashboard, pintu & motor"])
