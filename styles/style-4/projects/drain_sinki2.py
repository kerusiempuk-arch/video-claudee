# Drain sinki double bowl 2 (Drive 1vEvDLOcY0wBSSZNklhMaFPer_885RlDp) — Style 4
# Bina: python3 -I styles/style-4/build.py work/v1vEv/raw.mp4 styles/style-4/projects/drain_sinki2.py work/v1vEv/hf
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (6.95, 7.55),    # "okay"
    (11.30, 11.75),  # bunyi pendek di jeda selepas "nak pendek"
    (21.00, 21.92),  # "ha" sebelum "ini bahagian"
    (27.55, 28.10),  # "ha, nak…" sebelum "ada kelodak"
    (34.10, 36.20),  # "salur dia. Boleh." – ulang, simpan "salur dia fleksibel"
]
SRC_END = 40.05      # selepas "…dapatkan di beg kuning ni" + senyap (buang "kalau abah tu" @40.16)
TAIL = 1.5            # butang CTA ≥ 2 s
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 31.52
# mencangkung, kepala di bahagian atas frame, produk di paras lutut/riba → tajuk paras dada
HEAD_Y = 680
LABEL_Y = 46
PHOTO = dict(at=10.0, crop=(60, 820, 1000, 750))   # drain double penuh (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.98, [("Drain", 0.00, False), ("sinki,", 0.62, True)]),
    (1.76, [("double", 1.04, False), ("bowl.", 1.26, True)]),
    (2.58, [("Anti", 1.88, False), ("odour,", 2.20, True)]),
    (3.76, [("anti", 2.76, False), ("serangga.", 3.04, True)]),
    (4.26, [("Siap", 3.84, False), ("ada", 4.08, False)]),
    (5.16, [("filter", 4.26, True), ("lagi,", 4.72, False)]),
    (6.34, [("tak", 5.46, False), ("berkarat.", 5.64, True)]),
    (7.22, [("Jarak", 6.46, False), ("dia", 6.82, False)]),
    (7.86, [("boleh", 7.36, False), ("laras,", 7.52, True)]),
    (8.60, [("nak", 7.86, False), ("panjang,", 8.08, True)]),
    (9.54, [("nak", 8.80, False), ("pendek.", 8.98, True)]),
    (11.12, [("Ikut", 9.84, False), ("kesesuaian,", 10.14, False)]),
    (12.08, [("saiz", 11.12, False), ("jarak", 11.36, False), ("singki", 11.70, True)]),
    (12.68, [("rumah", 12.08, False), ("kita.", 12.34, False)]),
    (13.82, [("Ini", 13.08, False), ("yang", 13.36, False), ("lama", 13.54, True)]),
    (14.28, [("rumah", 13.82, False), ("aku.", 14.12, False)]),
    # 14.28–16.60 "aku … sendiri saja pakai … saja" – perkataan tak jelas, tiada kapsyen
    (17.86, [("Yang", 16.76, False), ("spesialnya", 16.96, True), ("lagi,", 17.52, False)]),
    # 18.00–19.18 "bahagian … dia" – "waf" tak jelas, tiada kapsyen
    (20.02, [("ada", 19.32, False), ("filter", 19.48, True)]),
    (20.82, [("one", 20.02, True), ("way.", 20.58, True)]),
    (21.74, [("Warna", 21.02, False), ("jernih,", 21.24, True)]),
    (22.38, [("lutsinar.", 21.84, True)]),
    (23.64, [("Ada", 22.50, False), ("kelodak", 22.94, True), ("ke,", 23.48, False)]),
    (24.38, [("tersumbat", 23.66, True), ("ke,", 24.20, False)]),
    (24.88, [("senang", 24.46, False), ("kita", 24.68, False)]),
    (25.40, [("nak", 24.88, False), ("nampak", 25.04, True)]),
    (26.10, [("dan", 25.40, False), ("terus", 25.58, False), ("boleh", 25.82, False)]),
    (26.42, [("buka,", 26.10, True)]),
    (27.14, [("kita", 26.48, False), ("cuci.", 26.68, True)]),
    (27.82, [("Nah", 27.30, False), ("ni,", 27.50, False)]),
    (28.56, [("salur", 27.98, False), ("dia", 28.22, False)]),
    (29.20, [("fleksibel.", 28.72, True)]),
]
HOOK = dict(end=3.80, x=40, y=560, kicker="Double bowl", title="Drain Sinki.", title_at=0.0,
            sub=[(G(("Anti ", False), ("bau", True), (",", False)), 1.88),
                 (G(("anti ", False), ("serangga", True), (".", False)), 2.76)])
LABELS = [  # (mula, tamat, teks)
    (3.84, 6.40, "kelebihan"),
    (6.46, 12.68, "jarak"),
    (13.08, 16.60, "drain lama"),
    (22.50, 27.14, "senang nampak"),
    (27.30, 28.90, "salur"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.84, 5.40, G(("Ada ", False), ("filter", True), (" ✓", False))),
    (5.46, 6.40, G(("Tak ", False), ("berkarat", True), (" ✓", False))),
    (6.46, 9.80, G(("Boleh ", False), ("laras.", True))),
    (9.84, 12.68, G(("Ikut ", False), ("singki.", True))),
    (13.08, 16.60, G(("Yang ", False), ("lama.", True))),
    (22.50, 24.40, G(("Kelodak? ", True), ("Sumbat?", True))),
    (24.46, 26.06, G(("Senang ", False), ("nampak.", True))),
    (26.10, 27.20, G(("Boleh ", False), ("cuci.", True))),
    (27.30, 28.90, G(("Salur ", False), ("fleksibel.", True))),
]
PANELS = [
    dict(start=16.76, end=22.44, label="spesial", title=("Yang", "spesial."),
         items=[(19.32, "01", G(("Filter ", False), ("one way", True))),
                (21.02, "02", G(("Warna ", False), ("jernih", True))),
                (21.84, "03", G(("Tabung ", False), ("lutsinar", True)))]),
]
CTA = dict(at=28.90, y=1150, kicker="DOUBLE BOWL", name=[G(("Drain", False)), G(("Sinki", True))],
           desc=G(("Anti bau. ", False), ("Boleh laras", True), (".", False)),
           button="Tekan beg kuning", button_at=29.10)
COVERS = [  # at = masa ASAL
    dict(at=10.0, label="double bowl", kicker="Anti bau, anti serangga", name=[G(("Drain", False)), G(("Sinki", True))],
         points=[G(("Boleh ", False), ("laras", True)), G(("Filter ", False), ("one way", True))]),
    dict(at=30.0, label="drain sinki", kicker="Tabung jernih", name=[G(("Drain", False)), G(("Sinki", True))],
         points=[G(("Senang ", False), ("cuci", True))]),
]
