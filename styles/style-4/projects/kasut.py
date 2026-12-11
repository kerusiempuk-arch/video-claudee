# Kasut kanvas hitam (Drive 1pTmWGiKTGXaNXt7RHQVR9NRqqv6Li8sJ)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (8.10, 11.25),   # ambilan pertama "Berbanding asyik pakai slipper saja" (diulang terus – simpan ambilan kedua yang lancar)
    (6.30, 6.54),    # "aa" sebelum "sangat sesuai"
    (17.75, 19.52),  # ambilan pertama "Harga, memang ber-" (mula semula: "Harga memang sangat murah")
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 16.60
HEAD_Y = 800          # berdiri, kepala di atas frame bila punch-in → tajuk di dada
LABEL_Y = 46
PHOTO = dict(at=12.5, crop=(160, 800, 900, 680))   # dua kasut sisi (kad panel + CTA)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.95, [("Kasut", 0.00, True)]),
    (2.40, [("Untuk", 1.04, False), ("bersukan", 1.56, True)]),
    (3.30, [("untuk", 2.48, False), ("jalan-jalan", 2.60, True)]),
    (4.45, [("untuk", 3.40, False), ("santai-santai", 3.48, True)]),
    (5.40, [("pergi", 4.54, False), ("kenduri", 4.62, True)]),
    (6.95, [("sangat", 5.52, False), ("sesuai", 5.68, True), ("kasut", 6.14, False), ("ni", 6.58, False)]),
    (7.95, [("Berbanding", 7.08, False), ("asyik", 7.48, False)]),
    (9.05, [("pakai", 7.72, False), ("slipper", 8.00, True), ("saja", 8.46, False)]),
    (10.70, [("Nampak", 9.16, False), ("kalau", 9.50, False), ("pakai", 9.72, False), ("kasut", 9.98, True), ("ni", 10.34, False)]),
    (11.75, [("nampak", 10.82, False), ("lagi", 11.04, False), ("kemas", 11.30, True)]),
    (12.90, [("lagi", 11.82, False), ("smart", 12.36, True)]),
    (14.30, [("Harga", 13.02, False), ("memang", 13.30, False), ("sangat", 13.64, False), ("murah", 13.90, True)]),
]
HOOK = dict(end=2.42, x=40, y=110, kicker="Kasut serba guna", title="Kasut.", title_at=0.10,
            sub=[(G(("Untuk ", False), ("bersukan", True), (",", False)), 1.04)])
LABELS = [  # (mula, tamat, teks)
    (2.48, 6.95, "sesuai untuk"),
    (7.08, 9.10, "berbanding"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.48, 3.38, G(("Jalan-", False), ("jalan", True), (" ✓", False))),
    (3.40, 4.50, G(("Santai", True), (" ✓", False))),
    (4.54, 5.50, G(("Pergi ", False), ("kenduri", True), (" ✓", False))),
    (5.52, 6.98, G(("Sangat ", False), ("sesuai.", True))),
    (7.48, 9.10, G(("Asyik ", False), ("slipper", True), (" ✗", False))),
]
PANELS = [
    dict(start=9.16, end=14.32, label="pakai kasut ni", title=("Nampak", "kemas."),
         items=[(11.30, "01", G(("Nampak ", False), ("kemas", True))),
                (12.36, "02", G(("Lagi ", False), ("smart", True))),
                (13.64, "03", G(("Harga ", False), ("murah", True)))]),
]
CTA = dict(at=14.38, y=1150, kicker="KEMAS & SMART", name=[G(("Kasut", False)), G(("Kanvas", True))],
           desc=G(("Sukan · santai · kenduri. ", False), ("Harga murah", True), (".", False)),
           button="Tekan beg kuning", button_at=14.55)
COVERS = [  # at = masa ASAL
    dict(at=23.0, label="serba guna", kicker="Kemas & smart", name=[G(("Kasut", False)), G(("Kanvas", True))],
         points=[G(("Harga ", False), ("murah", True))]),
    dict(at=12.5, label="sesuai untuk", kicker="Harga murah", name=[G(("Kasut", False)), G(("Kanvas", True))],
         points=[G(("Sukan · ", False), ("jalan-jalan", True)), G(("Santai · ", False), ("kenduri", True))]),
]
