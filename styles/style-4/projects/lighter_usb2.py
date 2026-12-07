# Lighter USB v2 (Drive 1QWg69rIuO0C_Lx5bxzkG42TZ0Cy-8w81)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (13.30, 13.74),  # "okay"
    (16.40, 19.30),  # CTA ambilan pertama (tergantung) – simpan ambilan terakhir
]
SRC_END = 23.34      # "kumpul men" selepas CTA
TAIL = 1.0
PUNCH_Y = 0.5         # tiada muka (tangan + produk)

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 18.54
HEAD_Y = 165          # "Tangan basah ✗" bertindih pil label pada 105
LABEL_Y = 46
PHOTO = dict(at=22.0, crop=(120, 160, 760, 570))   # lighter emas tegak di tangan (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.60, [("Ini", 0.00, False), ("lighter", 0.64, False), ("USB,", 0.92, True)]),
    (3.20, [("ini", 1.84, False), ("lighter", 1.98, False), ("biasa.", 2.30, True)]),
    (4.55, [("Ini", 3.40, False), ("pakai", 3.70, False), ("gas.", 4.14, True)]),
    (5.65, [("Udara", 4.66, False), ("berangin,", 4.92, True)]),
    (6.58, [("tangan", 5.78, False), ("basah,", 5.96, True)]),
    (7.32, [("dia", 6.64, False), ("tak", 6.74, False), ("hidup.", 6.90, False)]),
    (8.15, [("Ini", 7.38, False), ("tak", 7.84, False), ("ada", 8.00, False)]),
    (8.80, [("masalah.", 8.18, True)]),
    (9.66, [("Nak", 8.82, False), ("buka,", 9.08, True)]),
    (10.14, [("dia", 9.70, False), ("tolak", 9.96, True)]),
    (11.10, [("ke", 10.16, False), ("belakang", 10.34, False), ("saja,", 10.68, False)]),
    (12.15, [("dia", 11.34, False), ("terus", 11.40, False), ("hidup.", 11.60, True)]),
    (13.50, [("Pakai", 12.26, False), ("cas", 12.42, True), ("sahaja.", 12.76, False)]),
    (14.90, [("Harga", 13.80, False), ("sangat", 14.06, False), ("murah.", 14.34, True)]),
]
HOOK = dict(end=3.30, x=40, y=900, kicker="Lighter tanpa gas", title="Lighter.", title_at=0.0,
            sub=[(G(("Lighter ", False), ("USB", True), (",", False)), 0.64),
                 (G(("bukan ", False), ("biasa", True), (".", False)), 1.84)])
LABELS = [  # (mula, tamat, teks)
    (3.40, 7.34, "lighter gas"),
    (13.42, 14.95, "harga"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.40, 4.62, G(("Pakai ", False), ("gas", True))),
    (4.66, 5.74, G(("Angin", True), (" ✗", False))),
    (5.78, 6.60, G(("Tangan ", False), ("basah", True), (" ✗", False))),
    (6.64, 7.34, G(("Tak ", False), ("hidup", True), (" ✗", False))),
    (13.50, 14.95, G(("Harga ", False), ("murah", True))),
]
PANELS = [
    dict(start=7.38, end=13.45, label="lighter usb", title=("Tak ada", "masalah."),
         items=[(9.96, "01", G(("Tolak ke ", False), ("belakang", True))),
                (11.40, "02", G(("Terus ", False), ("hidup", True))),
                (12.26, "03", G(("Pakai ", False), ("cas", True)))]),
]
CTA = dict(at=15.00, y=1150, kicker="TANPA GAS", name=[G(("Lighter", False)), G(("USB", True))],
           desc=G(("Tolak, terus hidup. ", False), ("Harga murah", True), (".", False)),
           button="Tekan beg kuning", button_at=16.00, photo_y=960)   # 680 tutup lighter dipegang
COVERS = [  # at = masa ASAL; A = produk penuh, B = sudut lain/kegunaan
    dict(at=22.0, label="tanpa gas", kicker="Harga murah", name=[G(("Lighter", False)), G(("USB", True))],
         points=[G(("Pakai ", False), ("cas", True)), G(("Tolak, terus ", False), ("hidup", True))]),
    dict(at=11.5, label="lighter usb", kicker="Tak takut angin", name=[G(("Lighter", False)), G(("USB", True))],
         points=[G(("Tak perlu ", False), ("gas", True))]),
]
