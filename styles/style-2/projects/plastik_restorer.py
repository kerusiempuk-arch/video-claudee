# Plastik restorer (Drive 10eYmUzCMDOWlSVOYTZv7x674lKMsCiKC)
REMOVE = [
    (0.0, 0.60),     # "Aa,"
    (1.55, 2.10),    # "aa,"
    (8.88, 9.46),    # "Aa,"
    (11.78, 12.55),  # "Ah,"
    (19.31, 20.28),  # "okay. Aa,"
    (25.36, 27.93),  # "selalu nampak aa, nampak lagi," (ulangan)
    (33.12, 34.33),  # "okay. Aa,"
]
SRC_END = 43.4
TAIL = 1.0
# --- overlay, masa ikut video SELEPAS dipotong
END = 32.06
CAPTION_Y = 655

CAPTIONS = [
    (1.24, [("Gosok", 0.00, ""), ("sahaja,", 0.48, "serif")]),
    (3.32, [("bahagian", 1.24, ""), ("dashboard", 2.09, "box"), ("kereta", 2.60, "")]),
    (4.52, [("yang", 3.32, ""), ("nampak", 3.50, ""), ("dah", 3.78, ""), ("pudar", 4.02, "serif")]),
    (5.46, [("tu,", 4.40, ""), ("menggunakan", 4.52, "")]),
    (6.70, [("plastik", 5.46, ""), ("restorer", 5.97, "box"), ("ni.", 6.58, "")]),
    (7.72, [("Beli", 6.70, ""), ("ni,", 6.93, ""), ("span pun", 7.18, "box")]),
    (8.70, [("siap", 7.48, ""), ("dia", 7.72, ""), ("bagi", 7.90, ""), ("sekali.", 8.14, "serif")]),
    (10.08, [("Sangat", 8.70, ""), ("senang", 9.13, "serif"), ("nak", 9.57, ""), ("buat,", 9.78, "")]),
    (11.78, [("lelaki", 10.08, "box"), ("ke,", 10.51, ""), ("perempuan", 10.79, "box"), ("ke,", 11.44, "")]),
    (13.06, [("semua", 11.78, ""), ("boleh.", 12.13, "serif"), ("Tak", 12.50, ""), ("payah,", 12.67, "")]),
    (14.70, [("tak", 13.06, ""), ("perlu", 13.23, ""), ("berkemahiran", 13.51, "box"), ("tinggi.", 14.28, "")]),
    (16.19, [("Bila", 14.70, ""), ("kita", 14.96, ""), ("buat", 15.25, ""), ("macam ni,", 15.50, "")]),
    (17.78, [("dashboard", 16.19, "box"), ("kereta", 16.79, ""), ("yang", 17.13, "")]),
    (19.22, [("selalu", 17.78, ""), ("dipandang,", 18.13, "serif")]),
    (20.92, [("nampak", 19.22, ""), ("lagi", 19.73, ""), ("bersinar,", 20.16, "box")]),
    (21.70, [("lagi", 20.92, ""), ("berkilat.", 21.17, "serif")]),
    (23.79, [("Sedap", 21.70, ""), ("mata", 22.19, ""), ("memandang.", 22.59, "serif")]),
    (24.93, [("Yang", 23.79, ""), ("mana", 23.96, ""), ("kereta", 24.28, ""), ("yang", 24.78, "")]),
    (25.77, [("dah", 24.93, ""), ("lusuh,", 25.03, "box"), ("dah", 25.25, ""), ("pudar", 25.46, "")]),
    (26.90, [("bahagian", 25.77, ""), ("plastik", 26.23, "box"), ("tu,", 26.73, "")]),
    (28.79, [("sangat", 26.90, ""), ("sesuai", 27.45, "serif"), ("pakai", 27.94, ""), ("ni.", 28.42, "")]),
    (29.56, [("Berminat", 28.79, ""), ("dengan", 29.26, "")]),
    (30.48, [("plastik", 29.56, ""), ("restorer", 29.99, "box"), ("ni,", 30.42, "")]),
    (32.06, [("klik", 30.48, ""), ("beg kuning", 30.66, "serif"), ("ni.", 31.10, "")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **plastik restorer**", x=350, y=860)

CARDS = [
    dict(kind="vs", start=3.0, end=6.70, kicker="DASHBOARD PUDAR", old="Pudar", new="Restorer", new_at=5.97),
    dict(kind="check", start=6.70, end=8.70, kicker="01 · DAPAT SEKALI", title="Bonus *span*",
         items=[("Plastik restorer", 6.70), ("Span", 7.18)]),
    dict(kind="check", start=8.70, end=14.70, kicker="02 · MUDAH", title="Senang *guna*",
         items=[("Lelaki & perempuan", 10.08), ("Semua boleh", 12.13), ("Tak perlu kemahiran", 13.51)]),
    dict(kind="check", start=14.70, end=23.79, kicker="03 · HASIL", title="Lebih *berkilat*",
         items=[("Lagi bersinar", 20.16), ("Lagi berkilat", 21.17), ("Sedap mata memandang", 22.59)]),
    dict(kind="icon", start=23.79, end=28.79, kicker="04 · SESUAI", title="Plastik *lusuh*", icon="shield"),
]
RAIL = dict(start=6.70, end=28.79, steps=[(6.70, "Span"), (8.70, "Mudah"), (14.70, "Hasil"), (23.79, "Sesuai")])
CTA = dict(start=28.79, button_at=30.48, button="Tekan *beg kuning*",
           items=["Pulihkan plastik pudar", "Span siap dibagi", "Senang, semua boleh buat", "Lagi bersinar & berkilat"])
