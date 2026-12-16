# Scaffolding lipat (Drive 1_Vi-E7wX4bq8yA2KoCxWlRPVvSLieyvM)
REMOVE = [
    (4.40, 5.06),    # "okay"
    (7.60, 8.70),    # "okay" + "nah"
    (18.80, 19.70),  # bunyi pendek antara "Barang" dan "pelbagai"
    (20.82, 21.18),  # "okay"
    (12.86, 13.12),  # "nah"
]
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.83
HEAD_Y = 1150         # kepala naik turun antara shot (140–1000 px) → tajuk di paras pinggang, bawah muka
LABEL_Y = 46
PHOTO = dict(at=3.0, crop=(560, 790, 520, 400))
G = lambda *p: list(p)
CAPTIONS = [
    (0.95, [("Scaffolding", 0.05, True)]),
    (2.10, [("ataupun", 0.96, False), ("staging", 1.54, True)]),
    (3.60, [("Sangat", 2.62, False), ("ringan", 2.94, True)]),
    (4.34, [("Senang", 3.70, False), ("dibawa", 3.94, False)]),
    (5.20, [("ke", 4.36, False), ("mana-mana", 4.52, True)]),
    (5.88, [("Boleh", 5.34, False), ("lipat", 5.46, True)]),
    (6.90, [("Ada", 5.90, False), ("penyokong", 6.08, True), ("dia", 6.62, False)]),
    (7.95, [("ada", 7.08, False), ("dawai", 7.26, True), ("dia", 7.64, False)]),
    (8.86, [("supaya", 8.16, False), ("dia", 8.60, False)]),
    (9.75, [("lagi", 8.88, False), ("stabil", 9.12, True)]),
    (10.84, [("Boleh", 9.86, False), ("ketinggian", 10.08, True)]),
    (11.84, [("boleh", 10.90, False), ("nak", 11.16, False), ("laras", 11.34, True)]),
    (12.52, [("nak", 11.88, False), ("tinggi", 11.98, True)]),
    (13.12, [("nak", 12.58, False), ("rendah", 12.68, True)]),
    (13.98, [("Kita", 13.18, False), ("boleh", 13.32, False), ("adjust", 13.52, True)]),
    # perkataan sebelum "pelbagai" tak jelas ("barang"?) → suara kekal, tiada kapsyen
    (15.56, [("pelbagai", 14.52, False), ("guna", 15.02, True)]),
]
HOOK = dict(end=3.62, x=560, y=110, kicker="Scaffolding ataupun staging", title="Lipat.", title_at=0.30,
            sub=[(G(("Sangat ", False), ("ringan", True), (".", False)), 2.62)])
LABELS = [
    (9.86, 13.98, "ketinggian"),
]
HEADLINES = [
    (3.70, 5.30, G(("Bawa ", False), ("mana-mana", True), (" ✓", False))),
    (5.34, 5.88, G(("Boleh ", False), ("lipat", True), (" ✓", False))),
    (9.86, 11.86, G(("Boleh ", False), ("laras.", True))),
    (11.88, 12.56, G(("Nak ", False), ("tinggi", True), (" ✓", False))),
    (12.58, 13.16, G(("Nak ", False), ("rendah", True), (" ✓", False))),
    (13.18, 13.98, G(("Boleh ", False), ("adjust.", True))),
    (14.52, 15.56, G(("Pelbagai ", False), ("guna.", True))),
]
PANELS = [
    dict(start=5.90, end=9.80, label="lebih stabil", title=("Lagi", "stabil."),
         items=[(6.08, "01", "Ada penyokong"), (7.26, "02", "Ada dawai"), (9.12, "03", G(("Lagi ", False), ("stabil", True)))]),
]
CTA = dict(at=15.56, y=1150, kicker="RINGAN & STABIL", name=[G(("Scaffolding", False)), G(("Lipat", True))],
           desc=G(("Boleh lipat. ", False), ("Laras ketinggian", True), (".", False)),
           button="Tekan beg kuning", button_at=15.64)
COVERS = [  # at = masa video ASAL
    dict(at=22.6, label="ringan & stabil", kicker="Scaffolding ataupun staging", name=[G(("Scaffolding", False)), G(("Lipat", True))],
         points=[G(("Sangat ", False), ("ringan", True)), G(("Boleh ", False), ("lipat", True))]),
    dict(at=3.0, label="boleh laras", kicker="Senang dibawa", name=[G(("Scaffolding", False)), G(("Lipat", True))],
         points=[G(("Laras ", False), ("ketinggian", True)), G(("Ada penyokong · ", False), ("dawai", True))]),
]
