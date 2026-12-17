# Tali ampaian berlubang windproof 2 (Drive 15WpJzRKPcSnFXP8hJtp-0ahHUzKmnFWn)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.62),    # senyap pembuka
    (21.30, 22.50),  # bunyi pendek antara "yang ni" dan "lagi cepat kering"
    (23.68, 28.12),  # "Berminat, …" ambilan CTA pertama (perkataan tak jelas) → simpan ambilan terakhir "Berminat, dapatkan di beg kuning"
]
SRC_END = 30.05
TAIL = 1.5           # video pendek → butang CTA ≥ 2 s
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 21.27
HEAD_Y = 640          # tali + hanger di atas frame, kepala di tengah → tajuk antara produk dan kepala
LABEL_Y = 46
PHOTO = dict(at=22.8, crop=(60, 250, 960, 720))   # tali + hanger tergantung
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.28, [("Tali", 0.00, False), ("ampaian", 0.36, True)]),
    (2.16, [("berlubang", 1.28, True)]),
    (2.78, [("windproof", 2.18, True)]),
    (3.76, [("Nak", 2.80, False), ("sangkut", 3.00, False), ("hanger", 3.34, True)]),
    (5.14, [("macam", 3.76, False), ("ni", 3.96, False)]),
    (6.12, [("walaupun", 5.16, False), ("dia", 5.46, False), ("menggelenduk", 5.66, True)]),
    (7.10, [("dia", 6.14, False), ("tak", 6.32, False), ("merapat", 6.48, True)]),
    (8.06, [("Bila", 7.20, False), ("macam", 7.38, False), ("ni", 7.66, False)]),
    (9.14, [("pengaliran", 8.08, False), ("udara", 8.56, True)]),
    (10.30, [("lancar", 9.16, True)]),
    (11.10, [("Berbanding", 10.34, False)]),
    (12.50, [("tali", 11.12, False), ("biasa", 11.36, True), ("macam", 11.80, False), ("ni", 12.10, False)]),
    (13.70, [("lama-lama", 12.96, False)]),
    (14.58, [("hanger", 13.72, True), ("ni", 14.20, False), ("dia", 14.40, False)]),
    (15.48, [("akan", 14.60, False), ("merapat", 14.76, True)]),
    (16.42, [("Jadinya", 15.52, False), ("kain", 15.94, False)]),
    (17.50, [("dia", 16.44, False), ("susah", 16.62, False), ("nak", 16.88, False), ("kering", 17.08, True)]),
    (18.50, [("Yang", 17.82, False), ("ni", 18.00, False)]),
    (19.08, [("lagi", 18.40, False), ("cepat", 18.52, False), ("kering", 18.82, True)]),
]
HOOK = dict(end=2.76, x=40, y=560, kicker="Tali berlubang", title="Ampaian.", title_at=0.25,
            sub=[(G(("Ber", False), ("lubang", True)), 1.28),
                 (G((" · ", False), ("windproof.", True)), 2.18)])
LABELS = [  # (mula, tamat, teks)
    (10.34, 17.50, "tali biasa"),
    (17.82, 19.08, "tali ni"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (10.34, 12.55, G(("Tali ", False), ("biasa", True))),
    (12.96, 15.48, G(("Hanger ", False), ("rapat", True), (" ✗", False))),
    (15.52, 17.55, G(("Susah ", False), ("kering", True), (" ✗", False))),
    (17.82, 19.08, G(("Lagi ", False), ("cepat kering.", True))),
]
PANELS = [
    dict(start=2.80, end=10.00, label="tali berlubang", title=("Tak", "merapat."),
         items=[(3.00, "01", G(("Sangkut ", False), ("hanger", True))), (6.32, "02", "Hanger tak rapat"), (8.56, "03", G(("Udara ", False), ("lancar", True)))]),
]
CTA = dict(at=19.10, y=1150, kicker="TALI BERLUBANG", name=[G(("Tali", False)), G(("Ampaian", True))],
           desc=G(("Hanger tak rapat. ", False), ("Cepat kering", True), (".", False)),
           button="Tekan beg kuning", button_at=19.25, photo_y=1180)  # muka di paras dada kanan → gambar turun
COVERS = [  # at = masa video ASAL
    dict(at=22.8, label="tali berlubang", kicker="Windproof", name=[G(("Tali", False)), G(("Ampaian", True))],
         points=[G(("Hanger ", False), ("tak rapat", True))]),
    dict(at=9.0, label="ikut lubang", kicker="Cepat kering", name=[G(("Tali", False)), G(("Ampaian", True))],
         points=[G(("Udara ", False), ("lancar", True))]),
]
