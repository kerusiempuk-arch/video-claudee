# Teapot Tyeso 1000ml (Drive 1D5paNq6nqFN0osnHuKfx7YXldrTYU2N2) – jenama TYESO disahkan owner
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.68, 6.36),    # "okey" + "haa" sebelum "saiz" (saiz mula 6.40)
    (14.68, 15.90),  # "okey"
    (28.20, 28.90),  # "okey"
    (33.12, 33.52),  # "okay/jadi" pendek sebelum "Harga"
]
SRC_END = 39.30  # selepas "kuning" – bunyi hujung
TAIL = 1.0
PUNCH_Y = 0.25


# ---------- overlay – masa ikut video SELEPAS dipotong
END = 29.92
HEAD_Y = 70           # duduk, kepala dekat atas frame → tajuk tinggi, tiada pil label
LABEL_Y = 46
CAPTION_Y = 1700      # bawah teapot di atas dulang
PHOTO = dict(at=9.5, crop=(380, 1040, 720, 560))   # teapot penuh (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.08, [("Teapot", 0.00, True), ("daripada", 0.70, False)]),
    (2.40, [("Tyeso.", 1.08, True)]),
    (3.72, [("ni", 2.76, False), ("warna", 2.96, False), ("putih,", 3.22, True)]),
    (5.20, [("saiz", 3.72, False), ("1000ml.", 4.08, True)]),
    (6.62, [("Nak", 5.38, False), ("tuang", 5.84, False), ("air,", 6.22, False)]),
    (7.78, [("kita", 6.62, False), ("kena", 6.78, False), ("tekan", 6.98, True), ("picu", 7.22, True), ("ni,", 7.66, False)]),
    (8.90, [("baru", 7.78, False), ("air", 8.20, False), ("keluar.", 8.38, False)]),
    (10.06, [("Kalau", 9.06, False), ("tak", 9.30, False), ("tekan,", 9.48, False)]),
    (11.00, [("air", 10.06, False), ("takkan", 10.18, False), ("keluar.", 10.52, True)]),
    (12.36, [("Kita", 11.10, False), ("tengok", 11.30, False), ("belah", 11.60, False), ("dalam,", 11.90, False)]),
    (13.60, [("ia", 12.36, False), ("ada", 12.46, False), ("filter", 12.60, True), ("dia.", 13.12, False)]),
    (15.24, [("Letak", 14.02, False), ("teh", 14.52, True), ("ke,", 14.76, False)]),
    (16.32, [("nescafe", 15.24, True), ("ke,", 15.82, False)]),
    (17.06, [("kopi", 16.32, True), ("ke,", 16.66, False)]),
    (18.64, [("ataupun", 17.06, False), ("apa-apa", 17.40, False), ("nak", 18.12, False), ("buat,", 18.28, False)]),
    (20.00, [("dan", 18.64, False), ("kita", 18.72, False), ("rendam", 18.96, True), ("dalam", 19.36, False), ("ni.", 19.56, False)]),
    (21.30, [("Sebelum", 20.32, False), ("itu", 20.56, False), ("kita", 20.66, False), ("masukkan", 20.88, False)]),
    (22.20, [("air", 21.30, False), ("panas", 21.46, True), ("dulu.", 21.82, False)]),
    (23.62, [("Jadinya,", 22.30, False), ("lagi", 22.92, False), ("senang,", 23.00, True)]),
    (25.10, [("lagi", 23.68, False), ("memudahkan", 23.92, False), ("kerja.", 24.48, True)]),
    (26.30, [("Harga", 25.36, False), ("sangat", 25.54, False), ("murah.", 25.92, True)]),
]
# kepala ada ruang atas pada awal video → kad hook kiri atas
HOOK = dict(end=5.20, x=40, y=40, kicker="Teapot Tyeso", title="Teapot.", title_at=0.0,
            sub=[(G(("Warna ", False), ("putih", True), (" · ", False)), 2.96),
                 (G(("1000ml", True)), 4.08)])
LABELS = []           # kepala dekat atas frame → tiada pil label
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (6.62, 8.90, G(("Tekan ", False), ("picu.", True))),
    (9.06, 11.00, G(("Tak tekan? ", False), ("✗", True))),
    (17.06, 20.20, G(("Rendam ", False), ("dalam.", True))),
    (20.32, 22.20, G(("Air ", False), ("panas", True), (" dulu.", False))),
    (22.30, 23.62, G(("Lagi ", False), ("senang.", True))),
    (23.68, 25.20, G(("Mudahkan ", False), ("kerja.", True))),
    (25.36, 26.34, G(("Sangat ", False), ("murah.", True))),
]
PANELS = [
    dict(start=11.10, end=17.00, label="belah dalam", title=("Ada", "filter."),
         items=[(14.52, "01", G(("Teh", True))),
                (15.24, "02", G(("Nescafe", True))),
                (16.32, "03", G(("Kopi", True)))]),
]
CTA = dict(at=26.36, y=1150, kicker="1000ML · ADA FILTER", name=[G(("Teapot", False)), G(("Tyeso", True))],
           desc=G(("Tekan picu. ", False), ("Harga murah", True), (".", False)),
           button="Tekan beg kuning", button_at=26.80, photo_y=930)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=34.0, y=620, label="1000ml", kicker="Warna putih", name=[G(("Teapot", False)), G(("Tyeso", True))],
         points=[G(("Ada ", False), ("filter", True)), G(("Teh · kopi · ", False), ("nescafe", True))]),
    dict(at=17.5, label="belah dalam", kicker="Rendam teh / kopi", name=[G(("Teapot", False)), G(("Tyeso", True))],
         points=[G(("Tekan ", False), ("picu", True), (" baru keluar", False))]),
]
