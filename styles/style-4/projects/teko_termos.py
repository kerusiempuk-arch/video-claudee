# Teko termos (Drive 11zD7G2r5UaFOy8bbHgXIWZ3nqdoYCSyW)
REMOVE = [
    (4.55, 6.58),    # bunyi pendek + "Ini kalau tumpah" (owner: berulang; terus "kalau dia terbalik, dia tak tumpah")
    (14.20, 15.32),  # "aa" sebelum "picu dia"
    (19.06, 20.18),  # "okay" selepas "baru air akan keluar"
    (35.50, 40.84),  # "Nah, ni dia macam ada pusingan dia kat bawah ni. Okay?" (ulang "tapak dia berpusing")
]
SRC_END = 50.28      # bunyi butang kamera selepas ini
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 34.35
HEAD_Y = 90           # kepala dekat atas, tiada pil label (bertindih tajuk)
CAPTION_Y = 1640      # bawah produk
PHOTO = dict(at=49.0, crop=(280, 735, 800, 610))
G = lambda *p: list(p)
CAPTIONS = [  # perkataan selepas "teko" / "ini" tak jelas (style/versi) → tak ditulis
    (1.36, [("Ini", 0.05, False), ("teko", 0.70, True)]),
    (3.00, [("lama", 2.02, True), ("rumah", 2.30, False), ("aku", 2.60, False)]),
    (4.25, [("Ini", 3.10, False), ("yang", 3.64, False), ("baru", 3.88, True)]),
    (5.14, [("Kalau", 4.26, False), ("dia", 4.52, False), ("terbalik", 4.68, True)]),
    (6.06, [("dia", 5.16, False), ("tak", 5.28, True), ("tumpah", 5.44, True)]),
    (7.81, [("Ini", 6.18, False), ("kalau", 6.91, False), ("terbalik", 7.14, True)]),
    (9.46, [("habis", 7.84, False), ("air", 8.34, False), ("tumpah", 8.54, True)]),
    (10.22, [("Sebabnya", 9.58, False)]),
    (11.60, [("dia", 10.48, False), ("ada", 10.64, False), ("picu", 10.86, True)]),
    (12.48, [("Kalau", 11.64, False), ("nak", 11.84, False), ("tuang", 12.02, True), ("air", 12.24, False)]),
    (13.46, [("kita", 12.50, False), ("tekan", 12.68, True), ("sini", 13.00, False)]),
    (14.58, [("baru", 13.50, False), ("air", 13.72, False), ("akan", 13.94, False), ("keluar", 14.12, True)]),
    (15.18, [("Kalau", 14.62, False), ("kita", 14.80, False), ("nak", 15.08, False)]),
    (16.76, [("letak", 15.20, False), ("bawah", 15.82, True), ("ni", 16.26, False)]),
    (17.50, [("dia", 16.82, False), ("punya", 16.92, False), ("tapak", 17.14, True)]),
    (18.56, [("dia", 17.52, False), ("berpusing", 17.70, True)]),
    (19.86, [("Contoh", 18.96, False)]),
    (20.86, [("nak", 19.90, False), ("pusing", 20.06, True), ("ke?", 20.54, False)]),
    (21.74, [("Tengok", 20.98, False)]),
    (22.62, [("Dia", 21.76, False), ("berpusing", 21.98, True)]),
    (23.40, [("Kalau", 22.66, False), ("yang", 22.90, False), ("ini", 23.18, False)]),
    (24.06, [("tak", 23.42, True), ("boleh", 23.52, True)]),
    (25.26, [("Sebab", 24.18, False), ("tapak", 24.42, True), ("dia", 24.86, False)]),
    (26.64, [("rata", 25.48, True), ("macam", 25.74, False), ("tu", 26.10, False), ("saja", 26.36, False)]),
    (28.36, [("Ada", 26.78, False), ("pelbagai", 27.28, False), ("saiz", 27.78, True)]),
    (29.62, [("ada", 28.46, False), ("pelbagai", 28.62, False), ("warna", 29.00, True)]),
]
HOOK = dict(end=4.24, x=40, y=1270, kicker="Teko lama vs baru", title="Teko.", title_at=0.15,
            sub=[(G(("Yang ", False), ("lama", True)), 2.00), (G(("vs yang ", False), ("baru", True), (".", False)), 3.64)])
LABELS = []
HEADLINES = [
    (4.26, 5.14, G(("Kalau ", False), ("terbalik?", True))),
    (5.18, 6.12, G(("Tak ", False), ("tumpah", True), (" ✓", False))),
    (6.18, 7.78, G(("Teko ", False), ("lama?", True))),
    (7.84, 9.52, G(("Habis ", False), ("tumpah", True), (" ✗", False))),
    (15.82, 17.46, G(("Tapak ", False), ("bawah", True))),
    (17.54, 19.86, G(("Boleh ", False), ("berpusing", True), (" ✓", False))),
    (19.90, 21.72, G(("Nak ", False), ("pusing?", True))),
    (21.76, 22.62, G(("Berpusing", True), (" ✓", False))),
    (22.90, 24.12, G(("Yang ini ", False), ("tak boleh", True), (" ✗", False))),
    (24.18, 26.68, G(("Tapak ", False), ("rata", True), (" ✗", False))),
    (26.78, 28.40, G(("Pelbagai ", False), ("saiz", True), (" ✓", False))),
    (28.46, 29.62, G(("Pelbagai ", False), ("warna", True), (" ✓", False))),
]
PANELS = [
    dict(start=9.58, end=14.60, label="sebabnya", title=("Kenapa tak", "tumpah?"),
         items=[(10.86, "01", G(("Ada ", False), ("picu", True))), (12.68, "02", G(("Tekan", True), (" untuk tuang", False))),
                (13.50, "03", "Baru air keluar")]),
]
CTA = dict(at=29.66, y=1150, kicker="TERBALIK TAK TUMPAH", name=[G(("Teko", False)), G(("Berpusing", True))],
           desc=G(("Pelbagai saiz. ", False), ("Pelbagai warna", True), (".", False)), button="Tekan beg kuning", button_at=30.46,
           photo_y=200)
COVERS = [
    dict(at=49.0, label="teko baru", kicker="Terbalik tak tumpah", name=[G(("Teko", False)), G(("Berpusing", True))],
         points=[G(("Pelbagai ", False), ("saiz & warna", True))]),
    dict(at=6.7, label="terbalik", kicker="Tak tumpah", name=[G(("Teko", False)), G(("Berpusing", True))],
         points=[G(("Tekan ", False), ("baru air keluar", True)), G(("Tapak ", False), ("berpusing", True))]),
]
