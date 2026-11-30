# Plastik restorer "Back to Black" (Drive 1VuHQEOLXws_vn4JLyH14Xl16KFI2duVi)
REMOVE = [
    (0.00, 0.60),   # "okay"
    (2.06, 2.62),   # "aa"
    (4.30, 6.69),   # "okay, aa" + jeda
    (8.96, 9.69),   # "okay, aa"
    (15.71, 16.14), # "okay"
    (18.52, 18.97), # "aa"
    (20.48, 21.22), # "okey, aa"
    (28.20, 28.72), # "loh"
    (31.09, 34.14), # "aa, la boss, seh weh"
]
SRC_END = 38.1
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 28.21
CAPTION_Y = 655

CAPTIONS = [
    (2.00, [("Tengok", 0.54, ""), ("aku", 1.08, ""), ("buat.", 1.35, "serif")]),
    (3.22, [("Bahagian", 2.00, "box"), ("sini", 2.45, ""), ("aku", 2.68, ""), ("buat,", 2.85, "")]),
    (4.34, [("bahagian", 3.22, ""), ("sini", 3.81, ""), ("aku", 4.12, "")]),
    (5.50, [("belum", 4.34, "box"), ("buat", 4.72, ""), ("lagi.", 5.01, "")]),
    (6.94, [("Nampak", 5.50, ""), ("perbezaan", 5.98, "box"), ("dia", 6.86, "")]),
    (8.10, [("seperti", 6.94, ""), ("baru.", 7.50, "serif")]),
    (9.68, [("Ini", 8.10, ""), ("aku", 8.38, ""), ("menggunakan", 8.66, "")]),
    (11.40, [("plastik", 9.68, "box"), ("restorer.", 10.36, "serif")]),
    (12.53, [("Sekarang", 11.40, ""), ("aku", 11.91, ""), ("buatkan", 12.09, "")]),
    (13.80, [("semua", 12.53, ""), ("bahagian", 12.85, "box"), ("ini.", 13.35, "")]),
    (15.40, [("Nampak", 13.80, ""), ("berkilat", 14.20, "box"), ("balik", 14.69, ""), ("dah.", 15.16, "")]),
    (16.90, [("Sangat", 15.40, ""), ("senang", 15.80, "serif"), ("nak", 16.20, ""), ("buat.", 16.39, "")]),
    (18.26, [("Dashboard", 16.90, "box"), ("kereta,", 17.62, "")]),
    (19.40, [("bahagian", 18.26, ""), ("pintu", 18.83, "box"), ("kereta,", 19.06, "")]),
    (20.92, [("ataupun", 19.40, ""), ("bahagian", 19.97, ""), ("motor", 20.53, "box")]),
    (21.80, [("yang", 20.92, ""), ("plastik", 21.33, "serif"), ("itu.", 21.62, "")]),
    (23.15, [("Yang", 21.80, ""), ("dah", 22.08, ""), ("nampak", 22.29, ""), ("pudar,", 22.72, "box")]),
    (24.20, [("pakai", 23.15, ""), ("ini", 23.50, ""), ("saja.", 23.73, "serif")]),
    (25.12, [("Berminat", 24.20, ""), ("dengan", 24.69, "")]),
    (26.34, [("plastik", 25.12, "box"), ("restorer", 25.62, ""), ("ni,", 26.20, "")]),
    (27.05, [("dapatkan", 26.34, ""), ("di", 26.91, "")]),
    (28.21, [("beg kuning.", 27.05, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **plastik restorer**", x=350, y=860)

CARDS = [
    dict(kind="vs", start=3.0, end=11.40, kicker="SEBELUM · SELEPAS", old="Pudar", new="Baru", new_at=7.50),
    dict(kind="icon", start=11.40, end=15.40, kicker="01 · BERKILAT", title="Berkilat *balik*", icon="star"),
    dict(kind="icon", start=15.40, end=16.90, kicker="02 · SENANG", title="Senang *buat*", icon="bolt"),
    dict(kind="check", start=16.90, end=21.80, kicker="03 · SESUAI", title="Semua *plastik*",
         items=[("Dashboard kereta", 16.90), ("Pintu kereta", 18.26), ("Plastik motor", 19.97)]),
    dict(kind="icon", start=21.80, end=24.20, kicker="PUDAR", title="Pakai *ni saja*", icon="shield"),
]
RAIL = dict(start=11.40, end=21.80, steps=[(11.40, "Berkilat"), (15.40, "Senang"), (16.90, "Sesuai")])
CTA = dict(start=24.20, button_at=26.01, button="Tekan *beg kuning*",
           items=["Plastik pudar nampak baru", "Berkilat balik", "Senang nak buat", "Dashboard, pintu & motor"])
