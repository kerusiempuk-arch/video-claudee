# Plastik restorer (Drive 10eYmUzCMDOWlSVOYTZv7x674lKMsCiKC)
REMOVE = [
    (0.0, 0.60),     # "Aa,"
    (1.55, 2.10),    # "aa,"
    (8.88, 9.46),    # "Aa,"
    (11.78, 12.55),  # "Ah,"
    (16.60, 17.30),  # "tak payah," (owner minta buang)
    (19.31, 20.28),  # "okay. Aa,"
    (25.36, 27.93),  # "selalu nampak aa, nampak lagi," (ulangan)
    (33.12, 34.33),  # "okay. Aa,"
]
SRC_END = 43.4
TAIL = 1.0
# --- overlay, masa ikut video SELEPAS dipotong
END = 31.38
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
    (12.38, [("semua", 11.78, ""), ("boleh.", 12.13, "serif")]),
    (14.02, [("tak", 12.38, ""), ("perlu", 12.55, ""), ("berkemahiran", 12.83, "box"), ("tinggi.", 13.60, "")]),
    (15.51, [("Bila", 14.02, ""), ("kita", 14.28, ""), ("buat", 14.57, ""), ("macam ni,", 14.82, "")]),
    (17.10, [("dashboard", 15.51, "box"), ("kereta", 16.11, ""), ("yang", 16.45, "")]),
    (18.54, [("selalu", 17.10, ""), ("dipandang,", 17.45, "serif")]),
    (20.24, [("nampak", 18.54, ""), ("lagi", 19.05, ""), ("bersinar,", 19.48, "box")]),
    (21.02, [("lagi", 20.24, ""), ("berkilat.", 20.49, "serif")]),
    (23.11, [("Sedap", 21.02, ""), ("mata", 21.51, ""), ("memandang.", 21.91, "serif")]),
    (24.25, [("Yang", 23.11, ""), ("mana", 23.28, ""), ("kereta", 23.60, ""), ("yang", 24.10, "")]),
    (25.09, [("dah", 24.25, ""), ("lusuh,", 24.35, "box"), ("dah", 24.57, ""), ("pudar", 24.78, "")]),
    (26.22, [("bahagian", 25.09, ""), ("plastik", 25.55, "box"), ("tu,", 26.05, "")]),
    (28.11, [("sangat", 26.22, ""), ("sesuai", 26.77, "serif"), ("pakai", 27.26, ""), ("ni.", 27.74, "")]),
    (28.88, [("Berminat", 28.11, ""), ("dengan", 28.58, "")]),
    (29.80, [("plastik", 28.88, ""), ("restorer", 29.31, "box"), ("ni,", 29.74, "")]),
    (31.38, [("klik", 29.80, ""), ("beg kuning", 29.98, "serif"), ("ni.", 30.42, "")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **plastik restorer**", x=350, y=860)

CARDS = [
    dict(kind="vs", start=3.0, end=6.70, kicker="DASHBOARD PUDAR", old="Pudar", new="Restorer", new_at=5.97),
    dict(kind="check", start=6.70, end=8.70, kicker="01 · DAPAT SEKALI", title="Bonus *span*",
         items=[("Plastik restorer", 6.70), ("Span", 7.18)]),
    dict(kind="check", start=8.70, end=14.02, kicker="02 · MUDAH", title="Senang *guna*",
         items=[("Lelaki & perempuan", 10.08), ("Semua boleh", 12.13), ("Tak perlu kemahiran", 12.83)]),
    dict(kind="check", start=14.02, end=23.11, kicker="03 · HASIL", title="Lebih *berkilat*",
         items=[("Lagi bersinar", 19.48), ("Lagi berkilat", 20.49), ("Sedap mata memandang", 21.91)]),
    dict(kind="icon", start=23.11, end=28.11, kicker="04 · SESUAI", title="Plastik *lusuh*", icon="shield"),
]
RAIL = dict(start=6.70, end=28.11, steps=[(6.70, "Span"), (8.70, "Mudah"), (14.02, "Hasil"), (23.11, "Sesuai")])
CTA = dict(start=28.11, button_at=29.80, button="Tekan *beg kuning*",
           items=["Pulihkan plastik pudar", "Span siap dibagi", "Senang, semua boleh buat", "Lagi bersinar & berkilat"])
