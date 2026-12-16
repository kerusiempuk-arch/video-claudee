# FGDAS Laundry Detergent (Drive 1k1PFxZy4axkAWy3bj0loRc7rl3EuyR68) – produk sama pernah diedit Style 2 (style-2/projects/fgdas.py)
REMOVE = [
    (1.88, 3.26),    # "okey" + "aaa" selepas "detergent"
    (12.42, 12.72),  # bunyi pendek sebelum "Lagi satu"
    (16.58, 17.02),  # "oke" sebelum "Berat"
    (26.78, 27.08),  # "okay" sebelum "Harga"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 25.90
# kepala di bucu atas + produk dipegang di dada → tajuk bawah produk
HEAD_Y = 1450
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=19.0, crop=(330, 740, 720, 560))   # gambar produk (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.00, [("Laundry", 0.00, False)]),
    (1.95, [("detergent", 1.02, True)]),
    (3.00, [("Cucian", 2.14, False), ("sangat", 2.64, False)]),
    (3.90, [("berkesan", 3.02, True)]),
    (5.30, [("Antibakteria", 4.00, True)]),
    (6.20, [("pewangi", 5.48, True)]),
    (6.70, [("pelembut", 6.26, True)]),
    (7.75, [("dan", 6.72, False), ("lebih", 6.88, False), ("penting", 7.08, False)]),
    (8.40, [("dia", 7.94, False), ("selamat", 8.08, True)]),
    (9.45, [("untuk", 8.42, False), ("kulit", 8.70, True)]),
    (10.25, [("Lagi", 9.54, False), ("satu", 9.72, False)]),
    (11.36, [("sesuai", 10.52, False), ("untuk", 10.90, False), ("semua", 11.16, False)]),
    (12.50, [("jenis", 11.38, False), ("pakaian", 11.66, True)]),
    (13.30, [("Berat", 12.78, False), ("dia", 13.06, False)]),
    (15.10, [("3.2 kg", 13.32, True)]),
    (16.15, [("Penutup", 15.30, True), ("dia", 15.72, False)]),
    (17.18, [("tengok", 16.36, False), ("macam", 16.70, False), ("ni", 16.94, False)]),
    (17.74, [("Design", 17.22, False), ("dia", 17.60, False)]),
    (18.62, [("sangat", 17.76, False), ("menarik", 18.02, True)]),
    (19.38, [("Tuang", 18.70, False), ("senang", 19.10, True)]),
    (20.14, [("dia", 19.42, False), ("tak", 19.52, False), ("tumpah", 19.66, True)]),
    (20.85, [("tak", 20.18, False), ("meleleh", 20.32, True)]),
    (21.40, [("Harga", 21.00, False), ("memang", 21.20, False)]),
    (22.28, [("sangat", 21.42, False), ("murah", 21.72, True)]),
]
HOOK = dict(end=3.90, x=40, y=1250, kicker="Laundry detergent", title="FGDAS.", title_at=0.30,
            sub=[(G(("Cucian sangat ", False), ("berkesan", True), (".", False)), 2.14)])
LABELS = [  # (mula, tamat, teks) – pil mono kiri atas
    (4.00, 9.45, "kelebihan"),
    (10.52, 12.45, "sesuai untuk"),
    (12.78, 15.20, "berat"),
    (21.00, 22.28, "harga"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.00, 5.42, G(("Antibakteria", True), (" ✓", False))),
    (5.48, 6.22, G(("Pewangi", True), (" ✓", False))),
    (6.26, 7.90, G(("Pelembut", True), (" ✓", False))),
    (7.94, 9.45, G(("Selamat ", False), ("kulit.", True))),
    (10.52, 12.45, G(("Semua ", False), ("pakaian", True), (" ✓", False))),
    (12.78, 15.20, G(("Berat ", False), ("3.2 kg.", True))),
    (21.00, 22.28, G(("Harga ", False), ("murah.", True))),
]
PANELS = [
    dict(start=15.30, end=20.85, label="penutup", title=("Senang", "tuang"),
         items=[(17.22, "01", "Design menarik"), (18.70, "02", "Senang tuang"),
                (19.42, "03", G(("Tak tumpah", True), (", tak meleleh", False)))]),
]
CTA = dict(at=22.32, y=1150, kicker="SELAMAT UNTUK KULIT", name=[G(("Detergent", False)), G(("FGDAS", True))],
           desc=G(("Antibakteria. ", False), ("Pewangi", True), (" · pelembut.", False)),
           button="Tekan beg kuning", button_at=22.80)
COVERS = [  # at = masa video ASAL
    dict(at=19.0, label="laundry detergent", kicker="Cucian berkesan", name=[G(("Detergent", False)), G(("FGDAS", True))],
         points=[G(("Antibakteria · ", False), ("pewangi · pelembut", True))]),
    dict(at=24.0, label="senang tuang", kicker="Selamat untuk kulit", name=[G(("Detergent", False)), G(("FGDAS", True))],
         points=[G(("Berat ", False), ("3.2 kg", True)), G(("Tak tumpah · ", False), ("tak meleleh", True))]),
]
