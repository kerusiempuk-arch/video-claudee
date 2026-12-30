# Drain Sink Double Bowl – valve lutsinar (Drive 130irw7CGWHUtZvXRLpXIyDzQ0N_RIjjp)
# Produk sama dengan projects/drain_double_bowl.py – video lain (ID lain).
# Bunyi selepas 34.06 s disenyapkan dahulu: ffmpeg -i raw.mp4 -c:v copy -af "volume=0:enable='gte(t,34.06)'" -c:a aac raw_m.mp4 → build guna raw_m.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.28),    # senyap sebelum "Drain sink"
    (1.90, 2.86),    # "okay" + "aa" sebelum "bowl dia"
    (8.80, 9.32),    # "okay"
    (16.10, 16.70),  # "okay"
    (27.10, 27.62),  # "aa" sebelum "tersumbat"
    (30.30, 30.85),  # "okay"
]
SRC_END = 34.94       # suara habis 34.06; selebihnya senyap (raw_m.mp4)
TAIL = 0.88           # butang CTA ≥ 2 s
PUNCH_Y = 0.25
PAD = 0.12
MIN_SILENCE = 0.36
SHADE = True          # dinding jubin putih di belakang tajuk

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 27.08
HEAD_Y = 165          # ada ruang atas kepala
LABEL_Y = 46
CAPTION_Y = 1500
PHOTO = dict(at=3.75, crop=(60, 840, 860, 650))
G = lambda *p: list(p)
def C_(end, *ws):  # ("perkataan", mula) ; awalan * = hijau
    return (end, [(w.lstrip("*"), t, w.startswith("*")) for w, t in ws])
CAPTIONS = [
    C_(0.86, ("Drain", 0.06), ("*sink", 0.48)),
    C_(1.58, ("*double", 0.88), ("*bowl.", 1.20)),
    C_(3.12, ("Bowl", 1.66), ("dia", 1.92), ("ada", 2.38), ("*dua.", 2.68)),
    C_(4.18, ("Anti", 3.28), ("*odour,", 3.64)),
    C_(5.10, ("anti", 4.24), ("*bau.", 4.54)),
    C_(6.34, ("Ada", 5.20), ("*filter", 5.42), ("lagi.", 5.88)),
    C_(7.44, ("Dia", 6.44), ("*tak", 6.62), ("*berkarat.", 6.78)),
    C_(9.00, ("Ini", 7.52), ("boleh", 8.08), ("nak", 8.40), ("*laras,", 8.70)),
    C_(9.84, ("nak", 9.04), ("*panjang,", 9.24)),
    C_(10.50, ("nak", 9.90), ("*pendek.", 10.06)),
    C_(11.64, ("Ikut", 10.54), ("kesesuaian", 10.86)),
    C_(13.08, ("*jarak", 11.66), ("sinki", 12.06), ("rumah", 12.36), ("kita.", 12.66)),
    C_(14.52, ("Ini", 13.24), ("dia", 13.48), ("*flexible.", 13.70)),
    C_(15.44, ("Ini", 14.60), ("pun", 14.86), ("*sama.", 15.02)),
    C_(16.78, ("Ini", 15.50), ("bahagian", 15.98)),
    C_(17.90, ("dia", 16.84), ("punya", 17.12), ("*valve.", 17.40)),
    C_(18.92, ("Warna", 18.00), ("*jernih,", 18.36)),
    C_(19.72, ("*lutsinar.", 18.98)),
    C_(20.76, ("*Kelodak", 19.82), ("ke,", 20.38)),
    C_(21.54, ("*tersumbat", 20.80), ("ke,", 21.36)),
    C_(22.34, ("kita", 21.58), ("boleh", 21.72), ("*nampak", 21.92)),
    C_(23.52, ("dan terus", 22.36), ("boleh", 22.76), ("*cuci.", 23.02)),
    C_(24.64, ("*Senang", 23.64), ("nak", 23.88), ("*pasang.", 24.06)),
]
HOOK = dict(end=3.14, x=410, y=50, kicker="Untuk sinki berkembar", title="Drain sink.", title_at=0.0,
            sub=[(G(("Jenis ", False), ("double bowl", True)), 0.88)])
LABELS = [
    (7.52, 10.50, "saiz"),
    (13.24, 15.44, "paip dia"),
    (15.50, 17.80, "valve dia"),
    (19.82, 23.52, "valve dia"),
]
HEADLINES = [
    (7.52, 9.00, G(("Boleh ", False), ("laras.", True))),
    (9.04, 9.84, G(("Nak ", False), ("panjang", True), (" ✓", False))),
    (9.90, 10.50, G(("Nak ", False), ("pendek", True), (" ✓", False))),
    (10.54, 11.46, G(("Ikut ", False), ("jarak", True), (" sinki", False))),
    (13.44, 14.54, G(("Dia ", False), ("flexible.", True))),
    (14.60, 15.44, G(("Ini pun ", False), ("sama", True), (" ✓", False))),
    (16.84, 17.80, G(("Dia punya ", False), ("valve.", True))),   # 17.9–19.7 kepala naik → tiada tajuk/pil, kapsyen sahaja
    (19.82, 20.76, G(("Kelodak?", True),)),
    (20.80, 21.54, G(("Tersumbat?", True),)),
    (21.72, 22.72, G(("Boleh ", False), ("nampak", True), (" ✓", False))),
    (22.76, 23.56, G(("Boleh ", False), ("cuci", True), (" ✓", False))),
    (23.64, 24.64, G(("Senang ", False), ("pasang.", True))),
]
PANELS = [
    dict(start=3.18, end=7.46, label="drain sink", title=("Bowl dia", "ada dua."),
         items=[(4.24, "01", G(("Anti ", False), ("bau", True))),
                (5.42, "02", G(("Ada ", False), ("filter", True))),
                (6.62, "03", G(("Tak ", False), ("berkarat", True)))]),
]
CTA = dict(at=24.68, y=1150, kicker="SENANG PASANG", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
           desc=G(("Anti bau. ", False), ("Valve lutsinar", True), (", boleh cuci.", False)),
           button="Tekan beg kuning", button_at=24.82)
COVERS = [
    dict(at=0.5, y=1180, label="sinki berkembar", kicker="Anti bau, tak berkarat", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
         points=[G(("Boleh ", False), ("laras", True))]),
    dict(at=28.9, y=1180, label="valve lutsinar", kicker="Nampak kelodak", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
         points=[G(("Boleh ", False), ("nampak & cuci", True))]),
]
