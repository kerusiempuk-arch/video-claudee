# Paip Singki stainless steel (Drive 16sbTHi8cANzueqZJHhP9UvXm1Dm9dmVr)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.56, 2.08),    # "haa"
    (6.30, 7.06),    # "haa, yang"
    (9.20, 9.82),    # "buat" (diulang: "buat dengan")
    (21.40, 22.30),  # "okey"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 24.84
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
    (6.02, [("Aku", 5.22, False), ("yang", 5.34, False), ("lama,", 5.56, True)]),
    (7.02, [("aku", 6.10, False), ("custom", 6.30, False), ("sendiri,", 6.56, True)]),
    (8.04, [("buat", 7.10, False), ("dengan", 7.20, False), ("batang", 7.50, False), ("paip,", 7.80, True)]),
    (9.00, [("aku", 8.12, False), ("gam", 8.28, True), ("saja.", 8.54, False)]),
    (9.72, [("Nah,", 9.28, False), ("ni,", 9.40, False)]),
    (10.40, [("aku", 9.76, False), ("nak", 9.88, False), ("tukar", 10.00, True)]),
    (10.98, [("pakai", 10.40, False), ("ni.", 10.70, False)]),
    (12.14, [("Ini,", 11.02, False), ("stainless", 11.52, True), ("steel,", 11.78, True)]),
    (12.98, [("tak", 12.18, False), ("berkarat.", 12.30, True)]),
    (13.62, [("Ni,", 13.14, False), ("kita", 13.28, False), ("boleh", 13.46, False)]),
    (14.10, [("nak", 13.64, False), ("adjust,", 13.84, True)]),
    (14.98, [("nak", 14.12, False), ("bengkok", 14.38, True), ("ke", 14.80, False)]),
    (15.50, [("nak", 14.98, False), ("apa.", 15.16, False)]),
    (16.40, [("Ikut", 15.56, False), ("kesesuaian", 15.76, True)]),
    (16.96, [("yang", 16.40, False), ("kita", 16.74, False)]),
    (17.46, [("nak", 16.98, False), ("buat.", 17.14, False)]),
    (18.70, [("Siap", 17.52, False), ("ada", 17.60, False), ("filter,", 17.84, True)]),
    (20.74, [("harga,", 20.12, False), ("memang", 20.56, False)]),
    (21.42, [("sangat", 20.74, False), ("murah.", 21.00, True)]),
    (21.92, [("Nak", 21.44, False), ("pasang", 21.54, True)]),
    (22.62, [("pun", 21.92, False), ("senang.", 22.06, True)]),
]
HOOK = dict(end=5.10, x=330, y=110, kicker="Untuk rumah ada singki", title="Paip singki.", title_at=0.30,
            sub=[(G(("Ganti paip ", False), ("lama", True), (",", False)), 1.80),
                 (G(("sangat ", False), ("sesuai", True), (".", False)), 4.34)])
LABELS = [  # (mula, tamat, teks)
    (5.22, 9.20, "paip lama"),
    (9.28, 10.98, "tukar baru"),
    (17.52, 22.62, "kelebihan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.22, 7.08, G(("Paip ", False), ("lama", True))),
    (7.10, 8.10, G(("Batang ", False), ("paip", True), (" ✗", False))),
    (8.12, 9.24, G(("Gam ", False), ("saja", True), (" ✗", False))),
    (9.28, 10.98, G(("Tukar ", False), ("baru.", True))),
    (17.52, 20.10, G(("Ada ", False), ("filter", True), (" ✓", False))),
    (20.12, 21.42, G(("Harga ", False), ("murah", True), (" ✓", False))),
    (21.44, 22.62, G(("Senang ", False), ("pasang", True), (" ✓", False))),
]
PANELS = [
    dict(start=11.02, end=17.48, label="paip baru", title=("Stainless", "steel."),
         items=[(12.18, "01", G(("Tak ", False), ("berkarat", True))),
                (13.84, "02", G(("Boleh ", False), ("adjust", True), (" · bengkok", False))),
                (15.56, "03", G(("Ikut ", False), ("kesesuaian", True)))]),
]
CTA = dict(at=22.72, y=1150, kicker="STAINLESS STEEL", name=[G(("Paip", False)), G(("Singki", True))],
           desc=G(("Tak berkarat. ", False), ("Siap filter", True), (" · senang pasang.", False)),
           button="Tekan beg kuning", button_at=22.82)
COVERS = [  # at = masa ASAL
    dict(at=26.0, label="stainless steel", kicker="Tak berkarat", name=[G(("Paip", False)), G(("Singki", True))],
         points=[G(("Siap ada ", False), ("filter", True))]),
    dict(at=17.0, label="boleh adjust", kicker="Senang pasang", name=[G(("Paip", False)), G(("Singki", True))],
         points=[G(("Boleh ", False), ("bengkok", True), (" ikut kesesuaian", False)), G(("Harga ", False), ("murah", True))]),
]
