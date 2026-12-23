# Drain Sink Double Bowl (Drive 1t4gIhf67yWCEFAnDB7LEn7CnNuw2I1Ka)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.82, 3.18),    # "okay"
    (6.20, 6.76),    # "okay"
    (12.38, 13.00),  # "okay"
    (22.95, 23.45),  # bunyi pendek sebelum "Yang spesial"
    (26.20, 27.12),  # "warna…" pertama (gagap) – simpan "warna jernih" yang lengkap
    (28.10, 28.62),  # "okay" sebelum "lutsinar"
    (29.68, 30.08),  # "haa"
]
SRC_END = 38.08
TAIL = 0.55           # bunyi barang selepas 38.1 s → jangan panjangkan
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 30.46
HEAD_Y = 640          # berdiri, kepala di atas frame → tajuk di dada, atas produk
LABEL_Y = 46
CAPTION_Y = 1640      # bawah produk (dipegang di pinggang)
PHOTO = dict(at=2.1, crop=(110, 610, 800, 600))
G = lambda *p: list(p)
def C_(end, *ws):  # ("perkataan", mula) ; awalan * = hijau
    return (end, [(w.lstrip("*"), t, w.startswith("*")) for w, t in ws])
CAPTIONS = [
    C_(1.12, ("Drain", 0.00), ("*sink", 0.74)),
    C_(2.04, ("*double", 1.28), ("*bowl.", 1.58)),
    C_(3.12, ("Sesuai", 2.10), ("untuk", 2.58), ("rumah", 2.88)),
    C_(4.52, ("yang ada", 3.12), ("sinki", 3.54), ("*berkembar", 3.98)),
    C_(5.05, ("macam", 4.54), ("ni.", 4.82)),
    C_(6.14, ("Ini", 5.26), ("boleh", 5.46), ("*laras,", 5.66)),
    C_(7.00, ("nak", 6.16), ("*panjang,", 6.34)),
    C_(7.58, ("nak", 7.04), ("*pendek.", 7.20)),
    C_(8.68, ("Ikut", 7.60), ("kesesuaian", 7.92)),
    C_(9.64, ("*jarak", 8.70), ("lubang", 9.06), ("sinki", 9.28)),
    C_(10.36, ("rumah", 9.66), ("kita.", 9.90)),
    C_(11.56, ("Bagi", 10.48), ("kepala", 10.70), ("dia,", 11.20)),
    C_(12.40, ("bowl", 11.68), ("dia", 11.94)),
    C_(13.10, ("anti", 12.46), ("*odour,", 12.66)),
    C_(14.20, ("anti", 13.18), ("*serangga.", 13.48)),
    C_(15.72, ("*Bau", 14.26), ("daripada", 14.52), ("saluran", 14.86), ("luar,", 15.26)),
    C_(16.56, ("dia", 15.78), ("*tak akan", 15.90), ("*masuk.", 16.14)),
    C_(17.94, ("*Serangga", 16.70), ("daripada", 17.18), ("luar,", 17.48)),
    C_(18.86, ("dia", 18.00), ("*tak akan", 18.12), ("*masuk.", 18.40)),
    C_(19.90, ("Yang", 18.98), ("*spesial", 19.16), ("lagi,", 19.56)),
    C_(20.66, ("dia", 19.96), ("ada", 20.12), ("*filter", 20.22)),
    C_(21.32, ("dia", 20.66), ("kat", 20.92), ("sini.", 21.02)),
    C_(22.06, ("Warna", 21.38), ("*jernih,", 21.66)),
    C_(23.08, ("*lutsinar.", 22.10),),
    C_(23.94, ("*Kelodak", 23.14), ("ke,", 23.66)),
    C_(24.72, ("*tersumbat", 24.00), ("ke,", 24.52)),
    C_(25.52, ("kita", 24.76), ("boleh", 24.96), ("*nampak", 25.12)),
    C_(26.44, ("dan kita", 25.52), ("boleh", 25.92), ("*buka", 26.10)),
    C_(27.34, ("bahagian", 26.46), ("sini", 26.74), ("saja", 27.04)),
    C_(28.06, ("untuk", 27.36), ("nak", 27.66), ("*cuci.", 27.88)),
]
HOOK = dict(end=3.10, x=40, y=1220, kicker="Untuk sinki berkembar", title="Drain sink.", title_at=0.0,
            sub=[(G(("Jenis ", False), ("double bowl", True)), 1.28)])
LABELS = [
    (3.14, 5.05, "sesuai untuk"),
    (5.26, 10.35, "saiz"),
    (16.70, 18.86, "anti serangga"),
    (19.96, 28.03, "filter dia"),
]
HEADLINES = [
    (3.14, 5.05, G(("Sinki ", False), ("berkembar", True), (" ✓", False))),
    (5.26, 6.14, G(("Boleh ", False), ("laras.", True))),
    (6.16, 7.00, G(("Nak ", False), ("panjang", True), (" ✓", False))),
    (7.04, 7.95, G(("Nak ", False), ("pendek", True), (" ✓", False))),
    (8.00, 10.35, G(("Ikut ", False), ("jarak", True), (" sinki", False))),
    (16.70, 18.86, G(("Serangga ", False), ("tak masuk", True))),
    (18.98, 19.92, G(("Yang ", False), ("spesial…", True))),
    (19.96, 21.32, G(("Ada ", False), ("filter.", True))),
    (21.38, 23.08, G(("Warna ", False), ("jernih.", True))),
    (23.14, 23.96, G(("Kelodak?", True),)),
    (24.00, 24.72, G(("Tersumbat?", True),)),
    (24.76, 25.88, G(("Boleh ", False), ("nampak", True), (" ✓", False))),
    (25.92, 27.32, G(("Boleh ", False), ("buka", True), (" ✓", False))),
    (27.36, 28.06, G(("Boleh ", False), ("cuci", True), (" ✓", False))),
]
PANELS = [
    dict(start=10.45, end=16.62, label="drain sink", title=("Kepala dia", "double bowl."),
         items=[(12.46, "01", G(("Anti ", False), ("bau", True))),
                (13.18, "02", G(("Anti ", False), ("serangga", True))),
                (14.52, "03", G(("Bau luar ", False), ("tak masuk", True)))]),
]
CTA = dict(at=28.10, y=1150, kicker="ANTI BAU & SERANGGA", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
           desc=G(("Boleh laras. ", False), ("Filter jernih", True), (", boleh cuci.", False)),
           button="Tekan beg kuning", button_at=28.30)
COVERS = [
    dict(at=2.1, y=1180, label="sinki berkembar", kicker="Anti bau, anti serangga", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
         points=[G(("Boleh ", False), ("laras", True))]),
    dict(at=28.6, y=1180, label="filter jernih", kicker="Nampak kelodak", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
         points=[G(("Boleh ", False), ("buka & cuci", True))]),
]
