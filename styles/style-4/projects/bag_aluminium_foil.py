# Bag Aluminium Foil (Drive 1udz5np-k22SPHr6pGA38Dp2GoeWuIgiD)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 1.88),     # bisikan/bunyi sebelum "Nak simpan sayur"
    (11.30, 11.70),  # bunyi pendek antara "lama" … "Sayur"
    (13.45, 15.05),  # bunyi plastik antara "segar" … "lebih bersih"
]
SRC_END = 30.00
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 0.0            # auto
HEAD_Y = 800          # berdiri, kepala di atas frame → tajuk di dada
LABEL_Y = 46
PHOTO = dict(at=3.0, crop=(0, 1110, 1080, 800))   # dua beg dipegang (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [
    (1.72, [("Nak", 0.00, False), ("simpan", 0.68, False), ("sayur,", 1.04, True)]),
    (2.90, [("nak", 2.00, False), ("letak", 2.04, False), ("cili,", 2.30, True)]),
    (4.45, [("nak", 3.00, False), ("letak", 3.02, False), ("serai.", 3.50, True)]),
    (5.50, [("Nak", 4.56, False), ("letak", 4.82, False), ("apa-apa", 5.16, False)]),
    (6.60, [("sayur", 5.52, True), ("dalam", 5.92, False), ("bekas", 6.16, False)]),
    (6.96, [("ni,", 6.62, False)]),
    (8.10, [("lagi", 6.98, False), ("selamat,", 7.42, True)]),
    (9.20, [("lagi", 8.18, False), ("tahan", 8.28, True), ("lama.", 8.60, True)]),
    (10.60, [("Sayur", 9.42, False), ("lebih", 9.58, False), ("segar,", 9.80, True)]),
    (12.10, [("lebih", 10.74, False), ("bersih", 10.90, True), ("dan", 11.58, False)]),
    (13.18, [("susah", 12.24, False), ("nak", 12.62, False), ("rosak.", 12.76, True)]),
    (14.85, [("Harga", 13.20, False), ("sangat", 13.82, False), ("murah.", 14.22, True)]),
    (16.20, [("Ada", 14.92, False), ("pelbagai", 15.02, False), ("saiz.", 15.44, True)]),
    (17.90, [("Ia", 16.30, False), ("punya", 16.56, False), ("penutup", 17.14, True)]),
    (18.55, [("dia", 17.76, False), ("pun,", 17.94, False)]),
    (19.90, [("zip", 18.62, True), ("dia", 18.90, False), ("macam ni.", 19.12, False)]),
    (21.10, [("Senang", 20.26, False), ("nak", 20.32, False), ("buka,", 20.48, True)]),
    (22.65, [("senang", 21.24, False), ("nak", 21.56, False), ("tutup.", 21.76, True)]),
]
HOOK = dict(end=4.45, x=40, y=620, kicker="Bag aluminium foil", title="Sayur.", title_at=0.3,
            sub=[(G(("Cili", True), (" · ", False)), 2.30),
                 (G(("Serai", True)), 3.50)])
LABELS = [  # (mula, tamat, teks)
    (4.56, 9.20, "kelebihan"),
    (13.20, 16.20, "harga"),
    (16.30, 22.65, "penutup zip"),
]
HEADLINES = [
    (4.56, 6.96, G(("Apa-apa ", False), ("sayur", True))),
    (6.98, 8.15, G(("Lagi ", False), ("selamat", True), (" ✓", False))),
    (8.18, 9.20, G(("Tahan ", False), ("lama", True), (" ✓", False))),
    (13.20, 14.85, G(("Harga ", False), ("murah.", True))),
    (14.92, 16.20, G(("Pelbagai ", False), ("saiz", True), (" ✓", False))),
    (16.30, 20.10, G(("Ada ", False), ("zip.", True))),
    (20.26, 21.20, G(("Senang ", False), ("buka", True), (" ✓", False))),
    (21.24, 22.65, G(("Senang ", False), ("tutup", True), (" ✓", False))),
]
PANELS = [
    dict(start=9.42, end=13.15, label="kelebihan", title=("Lebih", "segar."),
         items=[(9.42, "01", G(("Lebih ", False), ("segar", True))),
                (10.74, "02", G(("Lebih ", False), ("bersih", True))),
                (12.24, "03", G(("Susah ", False), ("rosak", True)))]),
]
CTA = dict(at=22.70, y=1150, kicker="SIMPAN SAYUR", name=[G(("Bag", False)), G(("Aluminium Foil", True))],
           desc=G(("Sayur lebih segar. ", False), ("Tahan lama", True), (".", False)),
           button="Tekan beg kuning", button_at=22.85)
COVERS = [  # at = masa ASAL
    dict(at=3.0, label="simpan sayur", kicker="Lebih segar", name=[G(("Bag", False)), G(("Aluminium Foil", True))],
         points=[G(("Tahan ", False), ("lama", True)), G(("Pelbagai ", False), ("saiz", True))]),
    dict(at=26.2, label="penutup zip", kicker="Senang buka, senang tutup", name=[G(("Bag", False)), G(("Aluminium Foil", True))],
         points=[G(("Harga ", False), ("murah", True))]),
]
