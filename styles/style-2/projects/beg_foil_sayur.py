# Beg aluminium foil simpan sayur (Drive 1jKPa0HqSAyiurAW9qKXEhx7EQxjqT5Vt) — Style 2 (produk sama: style-1 beg_foil.py / beg_foil_v2.py, style-3 beg_foil.py)
# Bina: python3 -I styles/style-2/build.py work/v1/raw.mp4 styles/style-2/projects/beg_foil_sayur.py work/v1/hf
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 26.0 work/v1/cover.png --style 2 --kicker "simpan sayur · peti sejuk" --title "Beg aluminium *foil*" --pills "Tahan lebih lama,Ada zip,Susah bocor" --y 1450
REMOVE = [
    (0.00, 0.80),    # "Aa,"
    (4.33, 5.20),    # "okay"
    (7.24, 8.65),    # "aa"
    (13.64, 15.90),  # "okay. Aa," + gumam
    (16.42, 16.96),  # "aa"
    (17.62, 18.01),  # "aa"
    (24.72, 25.38),  # "okay"
]
SRC_END = 34.71
TAIL = 1.2
END = 27.22
CAPTION_Y = 655

CAPTIONS = [
    (0.95, [("Beg", 0.05, "box"), ("untuk", 0.38, "")]),
    (2.15, [("simpan", 0.95, ""), ("sayur,", 1.50, "serif")]),
    (2.85, [("letak", 2.15, ""), ("dalam", 2.55, "")]),
    (3.43, [("peti sejuk.", 2.85, "box")]),
    (4.75, [("Barang", 3.50, ""), ("sayur,", 4.15, "")]),
    (5.50, [("cili", 4.75, "box"), ("ke,", 5.30, "")]),
    (6.95, [("lobak", 5.55, "box"), ("ke,", 6.60, "")]),
    (9.00, [("apa-apa", 6.95, ""), ("sayur,", 8.30, "")]),
    (9.60, [("dia", 9.00, ""), ("tahan", 9.20, "box")]),
    (10.32, [("lebih", 9.60, ""), ("lama.", 9.90, "serif")]),
    (10.84, [("Nak", 10.36, ""), ("buka", 10.52, "box")]),
    (11.50, [("macam tu", 10.86, ""), ("saja.", 11.25, "")]),
    (12.15, [("Dia", 11.54, ""), ("zip", 11.80, "box")]),
    (12.60, [("macam tu.", 12.15, "")]),
    (13.60, [("Lebih", 12.62, ""), ("selamat,", 12.95, "serif")]),
    (14.45, [("dia", 13.60, ""), ("susah", 13.80, "")]),
    (15.00, [("nak", 14.40, ""), ("bocor.", 14.58, "box")]),
    (15.65, [("Selain", 15.02, ""), ("daripada", 15.30, "")]),
    (16.50, [("nak", 15.60, ""), ("simpan", 15.75, ""), ("sayur,", 16.10, "")]),
    (17.10, [("nak", 16.55, ""), ("simpan", 16.70, "")]),
    (17.65, [("lauk-pauk", 17.10, "box")]),
    (18.21, [("pun", 17.65, ""), ("boleh.", 17.85, "serif")]),
    (18.90, [("Dengan", 18.25, ""), ("kita", 18.62, "")]),
    (19.50, [("asingkan", 18.90, "serif")]),
    (20.35, [("setiap", 19.50, ""), ("jenis", 19.92, "box")]),
    (21.65, [("dalam", 20.35, ""), ("satu", 20.75, ""), ("beg ni,", 21.05, "")]),
    (22.50, [("lebih", 21.70, ""), ("selamat,", 21.95, "")]),
    (23.30, [("lebih", 22.55, ""), ("bersih.", 22.85, "serif")]),
    (24.20, [("Berminat", 23.35, ""), ("dengan", 23.80, "")]),
    (25.80, [("beg", 24.25, ""), ("aluminium foil", 24.45, "box"), ("ni,", 25.55, "")]),
    (26.30, [("dapatkan", 25.85, ""), ("di", 26.15, "")]),
    (27.22, [("beg kuning.", 26.35, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **beg aluminium foil**", x=350, y=860)

CARDS = [
    dict(kind="check", start=3.43, end=10.32, kicker="01 · SIMPAN SAYUR", title="Tahan *lebih lama*",
         items=[("Cili", 4.75), ("Lobak", 5.55), ("Apa-apa sayur", 6.95)]),
    dict(kind="check", start=10.32, end=12.60, kicker="02 · ZIP", title="Mudah *buka*",
         items=[("Senang buka", 10.52), ("Ada zip", 11.80)]),
    dict(kind="icon", start=12.60, end=15.00, kicker="03 · SELAMAT", title="Susah *bocor*", icon="shield"),
    dict(kind="check", start=15.00, end=18.21, kicker="04 · SIMPAN", title="Lauk-pauk *pun boleh*",
         items=[("Sayur", 16.10), ("Lauk-pauk", 17.10)]),
    dict(kind="check", start=18.21, end=23.30, kicker="05 · ASINGKAN", title="Asing *ikut jenis*",
         items=[("Satu jenis satu beg", 21.05), ("Lebih selamat", 21.95), ("Lebih bersih", 22.85)]),
]
RAIL = dict(start=3.43, end=23.30, steps=[(3.43, "Tahan lama"), (10.32, "Zip"), (12.60, "Selamat"),
                                          (15.00, "Lauk-pauk"), (18.21, "Asing")])
CTA = dict(start=23.30, button_at=25.00, button="Tekan *beg kuning*",
           items=["Sayur tahan lebih lama", "Ada zip, susah bocor", "Simpan lauk-pauk pun boleh"])
