# Drain Sink Double Bowl 2 (Drive 1oBNJdfQNysZKpnj1Zj2XxBgmh95qdZ_E)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.96, 4.78),    # "okay" (4.08–4.22); "anti" mula 4.84
    (6.66, 7.24),    # "okay"
    (14.40, 15.10),  # "okay"
    (18.42, 19.28),  # "kita cuci," pertama (diulang) – simpan "kita cuci saja"
    (31.22, 32.20),  # "nah" sebelum "yang ini lagi okey"
    (34.08, 34.86),  # "okay" sebelum "bahagian"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 33.68
HEAD_Y = 640          # berdiri, kepala di atas frame → tajuk di dada
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=33.4, crop=(0, 440, 1080, 820))
G = lambda *p: list(p)
def C_(end, *ws):  # ("perkataan", mula) ; awalan * = hijau
    return (end, [(w.lstrip("*"), t, w.startswith("*")) for w, t in ws])
CAPTIONS = [
    C_(1.00, ("Drain", 0.20), ("*sink", 0.62)),
    C_(2.14, ("*double", 1.02), ("*bowl.", 1.46)),
    C_(3.90, ("Ini", 2.56), ("*penutup", 2.96), ("dia.", 3.52)),
    C_(4.70, ("Anti", 4.00), ("*odour,", 4.12)),
    C_(5.60, ("anti", 4.74), ("*bau.", 5.08)),
    C_(6.68, ("*Bau", 5.68), ("daripada", 5.88), ("luar,", 6.22)),
    C_(7.88, ("*serangga", 6.74), ("daripada", 7.10), ("luar,", 7.40)),
    C_(8.46, ("dia", 7.94), ("*tak", 8.06), ("*masuk", 8.20)),
    C_(9.80, ("ke", 8.48), ("ruangan", 8.70), ("*dapur", 8.96), ("kita.", 9.36)),
    C_(10.62, ("Belah", 9.98), ("bawah", 10.22), ("ni", 10.52)),
    C_(11.54, ("*filter", 10.66), ("dia,", 11.14)),
    C_(12.34, ("warna", 11.62), ("*jernih.", 11.92)),
    C_(13.36, ("Ada", 12.38), ("*kelodak", 12.58), ("ke,", 13.12)),
    C_(14.14, ("*tersumbat", 13.42), ("ke,", 13.98)),
    C_(14.52, ("*senang.", 14.16)),
    C_(15.34, ("Kita", 14.54), ("*buka", 14.70), ("dan", 15.10)),
    C_(16.40, ("kita", 15.36), ("*cuci", 15.62), ("saja.", 15.92)),
    C_(17.80, ("Ini", 16.54), ("*jarak", 16.88), ("dia ni,", 17.36)),
    C_(19.10, ("kita", 18.00), ("boleh", 18.12), ("nak", 18.28), ("*laras,", 18.52)),
    C_(19.66, ("nak", 19.12), ("*panjang,", 19.20)),
    C_(20.18, ("nak", 19.68), ("*pendek,", 19.86)),
    C_(21.20, ("ikut", 20.20), ("*kesesuaian", 20.52)),
    C_(22.54, ("saiz", 21.24), ("*sinki", 21.52), ("rumah", 21.84), ("kita.", 22.06)),
    C_(23.64, ("Aku", 22.66), ("nak", 22.82), ("*tukar", 22.94), ("ni,", 23.42)),
    C_(24.36, ("yang", 23.72), ("lama.", 23.96)),
    C_(24.96, ("Aku", 24.42), ("custom", 24.52), ("sendiri,", 24.80)),
    C_(26.20, ("pakai", 24.98), ("batang", 25.24), ("paip", 25.62), ("saja.", 25.86)),
    C_(27.96, ("Ini", 26.56), ("*lagi", 26.84), ("*okey.", 27.44)),
    C_(28.82, ("Bahagian", 28.04), ("salur", 28.54)),
    C_(29.62, ("utama", 28.84), ("ini", 29.30)),
    C_(30.48, ("*fleksibel.", 29.64)),
    C_(31.30, ("*Senang", 30.54), ("nak", 30.70), ("laras.", 30.90)),
]
HOOK = dict(end=2.60, x=40, y=14, kicker="Untuk dua sinki", title="Drain sink.", title_at=0.05,
            sub=[(G(("Jenis ", False), ("double bowl", True)), 1.02)])
LABELS = [
    (2.70, 3.90, "penutup dia"),
    (9.98, 12.34, "filter jernih"),
    (12.38, 15.30, "senang cuci"),
    (22.66, 26.20, "yang lama"),
    (28.04, 31.28, "salur fleksibel"),  # hos di paras tajuk → label sahaja
]
HEADLINES = [
    (8.06, 9.80, G(("Tak masuk ", False), ("dapur.", True))),
    (15.60, 16.44, G(("Buka & ", False), ("cuci", True), (" ✓", False))),
    (18.02, 19.08, G(("Boleh ", False), ("laras.", True))),
    (19.12, 19.66, G(("Nak ", False), ("panjang", True), (" ✓", False))),
    (19.68, 20.50, G(("Nak ", False), ("pendek", True), (" ✓", False))),
    (26.56, 27.98, G(("Ini ", False), ("lagi okey.", True))),
]
PANELS = [
    dict(start=3.95, end=7.95, label="penutup dia", title=("Drain sink", "double bowl."),
         items=[(4.74, "01", G(("Anti ", False), ("bau", True))),
                (5.68, "02", G(("Bau luar ", False), ("tak masuk", True))),
                (6.74, "03", G(("Serangga ", False), ("tak masuk", True)))]),
]
CTA = dict(at=31.32, y=1150, kicker="ANTI BAU & SERANGGA", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
           desc=G(("Boleh laras. ", False), ("Filter jernih", True), (", senang cuci.", False)),
           button="Tekan beg kuning", button_at=31.42)
COVERS = [
    dict(at=33.4, y=1180, label="dua sinki", kicker="Anti bau, anti serangga", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
         points=[G(("Boleh ", False), ("laras", True))]),
    dict(at=16.0, y=1180, label="filter jernih", kicker="Nampak kelodak", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
         points=[G(("Boleh ", False), ("buka & cuci", True))]),
]
