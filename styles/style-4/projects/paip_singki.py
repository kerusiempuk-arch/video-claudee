# Paip Singki stainless steel (Drive 16sbTHi8cANzueqZJHhP9UvXm1Dm9dmVr)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.56, 2.08),    # "haa"
    (6.30, 7.34),    # "haa, yang" + "aku" (owner: buang "aku" sebelum "yang lama")
    (9.20, 9.82),    # "buat" (diulang: "buat dengan")
    (21.40, 22.30),  # "okey"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 24.56
HEAD_Y = 800          # kepala di bucu atas frame (shot lebar + punch-in) → tajuk di dada
LABEL_Y = 46
PHOTO = dict(at=17.0, crop=(140, 900, 940, 710))   # mangkuk penapis + hos penuh (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (2.26, [("Mana", 1.80, False), ("yang", 1.94, False)]),
    (3.02, [("rumah", 2.26, False), ("ada", 2.66, False)]),
    (3.76, [("singki-singki", 3.02, True)]),
    (4.34, [("macam", 3.76, False), ("ni,", 4.02, False)]),
    (5.12, [("sangat", 4.34, False), ("sesuai.", 4.54, True)]),
    (5.74, [("Yang", 5.06, False), ("lama,", 5.28, True)]),
    (6.74, [("aku", 5.82, False), ("custom", 6.02, False), ("sendiri,", 6.28, True)]),
    (7.76, [("buat", 6.82, False), ("dengan", 6.92, False), ("batang", 7.22, False), ("paip,", 7.52, True)]),
    (8.72, [("aku", 7.84, False), ("gam", 8.00, True), ("saja.", 8.26, False)]),
    (9.44, [("Nah,", 9.00, False), ("ni,", 9.12, False)]),
    (10.12, [("aku", 9.48, False), ("nak", 9.60, False), ("tukar", 9.72, True)]),
    (10.70, [("pakai", 10.12, False), ("ni.", 10.42, False)]),
    (11.86, [("Ini,", 10.74, False), ("stainless", 11.24, True), ("steel,", 11.50, True)]),
    (12.70, [("tak", 11.90, False), ("berkarat.", 12.02, True)]),
    (13.34, [("Ni,", 12.86, False), ("kita", 13.00, False), ("boleh", 13.18, False)]),
    (13.82, [("nak", 13.36, False), ("adjust,", 13.56, True)]),
    (14.70, [("nak", 13.84, False), ("bengkok", 14.10, True), ("ke", 14.52, False)]),
    (15.22, [("nak", 14.70, False), ("apa.", 14.88, False)]),
    (16.12, [("Ikut", 15.28, False), ("kesesuaian", 15.48, True)]),
    (16.68, [("yang", 16.12, False), ("kita", 16.46, False)]),
    (17.18, [("nak", 16.70, False), ("buat.", 16.86, False)]),
    (18.42, [("Siap", 17.24, False), ("ada", 17.32, False), ("filter,", 17.56, True)]),
    (20.46, [("harga,", 19.84, False), ("memang", 20.28, False)]),
    (21.14, [("sangat", 20.46, False), ("murah.", 20.72, True)]),
    (21.64, [("Nak", 21.16, False), ("pasang", 21.26, True)]),
    (22.34, [("pun", 21.64, False), ("senang.", 21.78, True)]),
]
HOOK = dict(end=5.10, x=330, y=110, kicker="Untuk rumah ada singki", title="Paip singki.", title_at=0.30,
            sub=[(G(("Ganti paip ", False), ("lama", True), (",", False)), 1.80),
                 (G(("sangat ", False), ("sesuai", True), (".", False)), 4.34)])
LABELS = [  # (mula, tamat, teks)
    (5.06, 8.92, "paip lama"),
    (9.00, 10.70, "tukar baru"),
    (17.24, 22.34, "kelebihan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.06, 6.80, G(("Paip ", False), ("lama", True))),
    (6.82, 7.82, G(("Batang ", False), ("paip", True), (" ✗", False))),
    (7.84, 8.96, G(("Gam ", False), ("saja", True), (" ✗", False))),
    (9.00, 10.70, G(("Tukar ", False), ("baru.", True))),
    (17.24, 19.82, G(("Ada ", False), ("filter", True), (" ✓", False))),
    (19.84, 21.14, G(("Harga ", False), ("murah", True), (" ✓", False))),
    (21.16, 22.34, G(("Senang ", False), ("pasang", True), (" ✓", False))),
]
PANELS = [
    dict(start=10.74, end=17.20, label="paip baru", title=("Stainless", "steel."),
         items=[(11.90, "01", G(("Tak ", False), ("berkarat", True))),
                (13.56, "02", G(("Boleh ", False), ("adjust", True), (" · bengkok", False))),
                (15.28, "03", G(("Ikut ", False), ("kesesuaian", True)))]),
]
CTA = dict(at=22.44, y=1150, kicker="STAINLESS STEEL", name=[G(("Paip", False)), G(("Singki", True))],
           desc=G(("Tak berkarat. ", False), ("Siap filter", True), (" · senang pasang.", False)),
           button="Tekan beg kuning", button_at=22.54)
COVERS = [  # at = masa ASAL
    dict(at=12.5, label="stainless steel", kicker="Tak berkarat", name=[G(("Paip", False)), G(("Singki", True))],
         points=[G(("Siap ada ", False), ("filter", True))]),
    dict(at=17.0, label="boleh adjust", kicker="Senang pasang", name=[G(("Paip", False)), G(("Singki", True))],
         points=[G(("Boleh ", False), ("bengkok", True), (" ikut kesesuaian", False)), G(("Harga ", False), ("murah", True))]),
]
