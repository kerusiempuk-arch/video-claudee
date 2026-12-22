# Teko termos (Drive 11zD7G2r5UaFOy8bbHgXIWZ3nqdoYCSyW)
REMOVE = [
    (4.55, 5.42),    # bunyi pendek ("haa/okay") selepas "baru"
    (14.20, 15.32),  # "aa" sebelum "picu dia"
    (19.06, 20.18),  # "okay" selepas "baru air akan keluar"
    (35.50, 40.84),  # "Nah, ni dia macam ada pusingan dia kat bawah ni. Okay?" (ulang "tapak dia berpusing")
]
SRC_END = 50.28      # bunyi butang kamera selepas ini
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 35.49
HEAD_Y = 90           # kepala dekat atas, tiada pil label (bertindih tajuk)
CAPTION_Y = 1640      # bawah produk
PHOTO = dict(at=49.0, crop=(280, 735, 800, 610))
G = lambda *p: list(p)
CAPTIONS = [  # perkataan selepas "teko" / "ini" tak jelas (style/versi) → tak ditulis
    (1.36, [("Ini", 0.05, False), ("teko", 0.70, True)]),
    (3.00, [("lama", 2.02, True), ("rumah", 2.30, False), ("aku", 2.60, False)]),
    (4.40, [("Ini", 3.10, False), ("yang", 3.64, False), ("baru", 3.88, True)]),
    (5.42, [("Kalau", 4.42, False), ("tumpah", 4.74, False)]),
    (6.28, [("kalau", 5.44, False), ("dia", 5.66, False), ("terbalik", 5.82, True)]),
    (7.20, [("dia", 6.30, False), ("tak", 6.42, True), ("tumpah", 6.58, True)]),
    (8.95, [("Ini", 7.32, False), ("kalau", 8.05, False), ("terbalik", 8.28, True)]),
    (10.60, [("habis", 8.98, False), ("air", 9.48, False), ("tumpah", 9.68, True)]),
    (11.36, [("Sebabnya", 10.72, False)]),
    (12.74, [("dia", 11.62, False), ("ada", 11.78, False), ("picu", 12.00, True)]),
    (13.62, [("Kalau", 12.78, False), ("nak", 12.98, False), ("tuang", 13.16, True), ("air", 13.38, False)]),
    (14.60, [("kita", 13.64, False), ("tekan", 13.82, True), ("sini", 14.14, False)]),
    (15.72, [("baru", 14.64, False), ("air", 14.86, False), ("akan", 15.08, False), ("keluar", 15.26, True)]),
    (16.32, [("Kalau", 15.76, False), ("kita", 15.94, False), ("nak", 16.22, False)]),
    (17.90, [("letak", 16.34, False), ("bawah", 16.96, True), ("ni", 17.40, False)]),
    (18.64, [("dia", 17.96, False), ("punya", 18.06, False), ("tapak", 18.28, True)]),
    (19.70, [("dia", 18.66, False), ("berpusing", 18.84, True)]),
    (21.00, [("Contoh", 20.10, False)]),
    (22.00, [("nak", 21.04, False), ("pusing", 21.20, True), ("ke?", 21.68, False)]),
    (22.88, [("Tengok", 22.12, False)]),
    (23.76, [("Dia", 22.90, False), ("berpusing", 23.12, True)]),
    (24.54, [("Kalau", 23.80, False), ("yang", 24.04, False), ("ini", 24.32, False)]),
    (25.20, [("tak", 24.56, True), ("boleh", 24.66, True)]),
    (26.40, [("Sebab", 25.32, False), ("tapak", 25.56, True), ("dia", 26.00, False)]),
    (27.78, [("rata", 26.62, True), ("macam", 26.88, False), ("tu", 27.24, False), ("saja", 27.50, False)]),
    (29.50, [("Ada", 27.92, False), ("pelbagai", 28.42, False), ("saiz", 28.92, True)]),
    (30.76, [("ada", 29.60, False), ("pelbagai", 29.76, False), ("warna", 30.14, True)]),
]
HOOK = dict(end=4.35, x=40, y=1270, kicker="Teko lama vs baru", title="Teko.", title_at=0.15,
            sub=[(G(("Yang ", False), ("lama", True)), 2.00), (G(("vs yang ", False), ("baru", True), (".", False)), 3.64)])
LABELS = []
HEADLINES = [
    (4.42, 6.28, G(("Kalau ", False), ("terbalik?", True))),
    (6.32, 7.26, G(("Tak ", False), ("tumpah", True), (" ✓", False))),
    (7.32, 8.92, G(("Teko ", False), ("lama?", True))),
    (8.98, 10.66, G(("Habis ", False), ("tumpah", True), (" ✗", False))),
    (16.96, 18.60, G(("Tapak ", False), ("bawah", True))),
    (18.68, 21.00, G(("Boleh ", False), ("berpusing", True), (" ✓", False))),
    (21.04, 22.86, G(("Nak ", False), ("pusing?", True))),
    (22.90, 23.76, G(("Berpusing", True), (" ✓", False))),
    (24.04, 25.26, G(("Yang ini ", False), ("tak boleh", True), (" ✗", False))),
    (25.32, 27.82, G(("Tapak ", False), ("rata", True), (" ✗", False))),
    (27.92, 29.54, G(("Pelbagai ", False), ("saiz", True), (" ✓", False))),
    (29.60, 30.76, G(("Pelbagai ", False), ("warna", True), (" ✓", False))),
]
PANELS = [
    dict(start=10.72, end=15.74, label="sebabnya", title=("Kenapa tak", "tumpah?"),
         items=[(12.00, "01", G(("Ada ", False), ("picu", True))), (13.82, "02", G(("Tekan", True), (" untuk tuang", False))),
                (14.64, "03", "Baru air keluar")]),
]
CTA = dict(at=30.80, y=1150, kicker="TERBALIK TAK TUMPAH", name=[G(("Teko", False)), G(("Berpusing", True))],
           desc=G(("Pelbagai saiz. ", False), ("Pelbagai warna", True), (".", False)), button="Tekan beg kuning", button_at=31.60,
           photo_y=200)
COVERS = [
    dict(at=49.0, label="teko baru", kicker="Terbalik tak tumpah", name=[G(("Teko", False)), G(("Berpusing", True))],
         points=[G(("Pelbagai ", False), ("saiz & warna", True))]),
    dict(at=6.7, label="terbalik", kicker="Tak tumpah", name=[G(("Teko", False)), G(("Berpusing", True))],
         points=[G(("Tekan ", False), ("baru air keluar", True)), G(("Tapak ", False), ("berpusing", True))]),
]
