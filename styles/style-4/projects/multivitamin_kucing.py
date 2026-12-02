# Multivitamin kucing 8-in-1 (Drive 1Kqq6NUWjVHgK-WczpQ0Y9ifeKYa9DH3a)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 3.05),    # "ini sahaja" + diam (mula terus dengan nama produk)
    (4.67, 4.90),    # bunyi pendek antara "advanced" & "multivitamin"
    (6.40, 6.84),    # "haa"
    (7.65, 7.94),    # "okay"
    (8.20, 8.62),    # "haa"
    (12.24, 12.52),  # "okay"
    (12.76, 13.12),  # "haa"
    (16.58, 17.20),  # "okay" + bunyi pendek
    (22.15, 23.28),  # "berminat," (gagap – simpan "berminat dengan …")
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 19.17
HEAD_Y = 150
LABEL_Y = 46
PHOTO = dict(at=5.6, crop=(260, 300, 660, 620))   # balang penuh, label jelas
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.00, [("8-in-1", 0.00, True)]),
    (1.75, [("Advanced", 1.04, False)]),
    (2.45, [("multivitamin", 1.78, True)]),
    (3.12, [("soft", 2.50, False), ("chews", 2.72, True)]),
    (3.95, [("Ini", 3.18, False), ("bentuk", 3.22, False), ("dia", 3.64, True)]),
    (5.18, [("Bagi", 4.00, False), ("kat", 4.28, False), ("kucing", 4.40, True), ("saja", 4.70, False)]),
    (6.60, [("kucing", 5.24, False), ("akan", 5.74, False), ("lebih", 5.96, False), ("sihat", 6.22, True)]),
    (7.42, [("lebih", 6.70, False), ("ceria", 6.86, True)]),
    (9.12, [("Masalah", 7.50, False), ("keguguran", 7.86, True)]),
    (10.66, [("bulu", 9.14, True), ("pun", 9.52, False), ("akan", 9.70, False), ("hilang", 10.00, True)]),
    (11.60, [("Dengan", 10.80, False), ("bagi", 11.02, False), ("ni", 11.40, False)]),
    (12.45, [("kucing", 11.68, False), ("sihat", 11.94, True)]),
    (14.20, [("kita", 12.60, False), ("pun", 12.88, False), ("gembira", 13.28, True)]),
]
HOOK = dict(end=3.12, x=40, y=110, kicker="Multivitamin untuk kucing", title="8-in-1.", title_at=0.05,
            sub=[(G(("Advanced ", False), ("multivitamin", True)), 1.04),
                 (G(("Soft ", False), ("chews", True), (".", False)), 2.50)])
LABELS = [  # (mula, tamat, teks)
    (3.18, 5.18, "soft chews"),
    (10.80, 14.20, "lepas bagi"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.18, 3.96, G(("Bentuk ", False), ("dia.", True))),
    (4.00, 5.18, G(("Bagi ", False), ("kucing", True))),
    (10.80, 11.62, G(("Dengan ", False), ("bagi ni", True))),
    (11.68, 12.50, G(("Kucing ", False), ("sihat", True), (" ✓", False))),
    (12.60, 14.30, G(("Kita ", False), ("gembira.", True))),
]
PANELS = [
    dict(start=5.22, end=10.70, label="kesan dia", title=("Kucing", "lebih sihat"),
         items=[(5.96, "01", G(("Lebih ", False), ("sihat", True))), (6.70, "02", G(("Lebih ", False), ("ceria", True))),
                (7.50, "03", G(("Bulu gugur ", False), ("hilang", True)))]),
]
CTA = dict(at=14.46, y=1150, kicker="8-IN-1 SOFT CHEWS", name=[G(("Multivitamin", False)), G(("Kucing", True))],
           desc=G(("Lebih sihat. ", False), ("Lebih ceria", True), (".", False)),
           button="Tekan beg kuning", button_at=15.40)
COVERS = [  # at = masa ASAL
    dict(at=25.5, label="soft chews", kicker="8-in-1 advanced", name=[G(("Multivitamin", False)), G(("Kucing", True))],
         points=[G(("Lebih sihat · ", False), ("lebih ceria", True))]),
    dict(at=5.6, label="kesan dia", kicker="Untuk kucing", name=[G(("Multivitamin", False)), G(("8-in-1", True))],
         points=[G(("Lebih ", False), ("sihat", True), (" · ceria", False)), G(("Bulu gugur ", False), ("hilang", True))]),
]
