# Slipper viral / clog kelabu (Drive 13lxJVx5k2eK5ZGhwBJXWQqqhpz6y3rFh)
REMOVE = [
    (0.0, 0.69),     # "nah"
    (4.72, 5.57),    # "okay, nah" sebelum "slipper"
    (8.36, 8.57),    # "nah" sebelum "span"
    (11.28, 11.56),  # "okay"
    (13.90, 14.34),  # "okay" sebelum "dia"
    (16.72, 17.62),  # "okay, nah" sebelum "pakai"
    (22.04, 22.855), # "okay, nah" sebelum "jalan"
    (26.60, 26.86),  # "nah" sebelum "dia"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.6
PUNCH_Y = 0.25
BRIGHTEN = None       # sudah dicerahkan: styles/style-4/tools/prep_bright.sh raw.mp4 raw_b.mp4 → RAW = raw_b.mp4 (build + cover)
TXT_SHADOW = "0 0 4px rgba(0,0,0,1), 0 0 14px rgba(0,0,0,.95), 0 2px 26px rgba(0,0,0,.85)"   # baju biru cerah
CTA_DARK = False      # slipper di tangan kekal jelas

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 26.23
HEAD_Y = 165          # tajuk hanya masa shot tanpa muka (5.5–13.4 s)
CAPTION_Y = 1720      # bawah slipper, atas seluar/meja
PHOTO = dict(at=31.8, crop=(290, 1090, 780, 593))
G = lambda *p: list(p)
CAPTIONS = [
    (0.80, [("Slipper", 0.05, True)]),
    (2.10, [("desain", 0.96, False), ("terkini", 1.40, True)]),
    (3.42, [("tengah", 2.24, False), ("viral", 2.56, True), ("sekarang", 2.90, False), ("ni", 3.32, False)]),
    (4.32, [("Slipper", 3.55, False), ("ni", 3.98, False)]),
    (5.44, [("tengok", 4.36, False), ("tapak", 4.72, True), ("dia", 5.14, False)]),
    (6.24, [("anti-slip", 5.50, True)]),
    (7.06, [("Span", 6.40, True), ("dia", 6.76, False)]),
    (8.00, [("sangat", 7.14, False), ("tebal", 7.52, True)]),
    (8.86, [("Tapak", 8.10, False), ("dia", 8.52, False)]),
    (10.30, [("sangat", 8.90, False), ("selesa", 9.34, True), ("dipakai", 9.72, False)]),
    (10.96, [("belah", 10.36, False), ("dalam", 10.60, True)]),
    (12.50, [("Dia", 10.98, False), ("bentuk", 11.20, False), ("bulat", 11.54, True), ("macam", 11.92, False), ("ni", 12.28, False)]),
    (13.34, [("bentuk", 12.54, False), ("oval", 12.92, True)]),
    (15.00, [("Pakai", 13.42, False), ("tapak", 13.84, False), ("kaki", 14.16, False), ("selesa", 14.44, True)]),
    (15.92, [("tapak", 15.16, False), ("kita", 15.62, False)]),
    (16.62, [("berjalan", 15.94, True), ("pun", 16.36, False)]),
    (17.58, [("sangat", 16.64, False), ("selesa", 16.98, True)]),
    (18.16, [("Jalan", 17.62, False)]),
    (20.06, [("permukaan", 18.24, False), ("simen", 19.06, True), ("basah", 19.56, True)]),
    (20.96, [("lebih", 20.06, False), ("yakin", 20.40, True)]),
    (21.88, [("Dia", 21.00, False), ("bergrip", 21.32, True)]),
]
HOOK = dict(end=3.40, x=40, y=1370, kicker="Desain terkini", title="Slipper viral.", title_at=0.12,
            sub=[(G(("Tengah ", False), ("viral", True)), 2.24), (G((" sekarang ni.", False)), 2.90)])
LABELS = [
    (5.46, 8.00, "tapak dia"),
    (8.90, 13.32, "belah dalam"),
]
HEADLINES = [
    (5.50, 6.36, G(("Anti-slip", True), (" ✓", False))),
    (6.42, 7.98, G(("Span ", False), ("tebal", True), (" ✓", False))),
    (8.92, 10.94, G(("Sangat ", False), ("selesa.", True))),
    (11.20, 12.50, G(("Bentuk ", False), ("bulat.", True))),
    (12.56, 13.34, G(("Bentuk ", False), ("oval.", True))),
]
PANELS = [
    dict(start=17.60, end=21.94, label="simen basah", title=("Lebih", "yakin."),
         items=[(18.30, "01", G(("Permukaan simen ", False), ("basah", True))),
                (20.06, "02", G(("Tapak ", False), ("anti-slip", True))),
                (21.00, "03", G(("Dia ", False), ("bergrip", True)))]),
]
CTA = dict(at=21.96, y=1290, photo_y=300, kicker="TENGAH VIRAL", name=[G(("Slipper", False)), G(("Viral", True))],
           desc=G(("Anti-slip. Span tebal. ", False), ("Selesa", True), (".", False)),
           button="Tekan beg kuning", button_at=23.20)
COVERS = [  # at = masa video ASAL
    dict(at=31.8, y=560, label="tengah viral", kicker="", name=[G(("Slipper", False)), G(("Viral", True))], points=[]),
    dict(at=25.3, y=1310, label="tapak anti-slip", kicker="Lebih yakin", name=[G(("Slipper", False)), G(("Viral", True))], points=[]),
]
