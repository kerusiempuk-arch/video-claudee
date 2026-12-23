# Portable Toilet – baldi + penutup (Drive 1dn4OVq-42mHhvHlqVZnmVqWSIZL4Wh1X)
# RAW = raw_blur.mp4: plat kereta biru + perak di latar dikaburkan (jejak ORB) sebelum build
# Selepas build (video ni sahaja – tandas putih/simen cerah): gelapkan bayang teks tajuk + kapsyen
#   sed -i 's/text-shadow: 0 2px 10px rgba(0,0,0,.55), 0 1px 2px rgba(0,0,0,.6)/text-shadow: 0 0 5px rgba(0,0,0,.95), 0 2px 16px rgba(0,0,0,.9)/' <hf>/compositions/{captions,overlays}.html
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (6.58, 7.34),    # "haa"
    (12.12, 13.42),  # "okay" + "nah"
    (15.72, 16.14),  # "nah"
    (20.72, 21.26),  # bunyi pendek
    (30.12, 30.98),  # "okay"
]
SRC_END = 34.96      # tamat "beg kuning"; selepas ni bunyi kamera sahaja
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 28.06
HEAD_Y = 80            # kepala dekat atas, ada sedikit ruang → tajuk paling atas
LABEL_Y = 160          # pil label di bawah tajuk (kiri, atas garaj) supaya tak bertindih
CAPTION_Y = 1640       # bawah tandas (badan tandas putih → kapsyen putih tak nampak di 1380)
PHOTO = dict(at=34.5, crop=(20, 560, 1000, 960))   # tandas tutup + baldi
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.30, [("Portable", 0.05, True), ("toilet", 0.90, True)]),
    (3.10, [("ataupun", 1.32, False), ("tandas", 1.94, False), ("mudah", 2.28, True), ("alih", 2.68, True)]),
    (4.25, [("tandas", 3.20, False), ("duduk", 3.42, True)]),
    (5.40, [("Ada", 4.30, False), ("baldi", 4.46, True), ("lagi", 4.88, False)]),
    (6.40, [("kita", 5.44, False), ("letak", 5.60, False), ("kat", 5.90, False), ("sini", 6.04, False)]),
    (7.70, [("Orang", 6.62, False), ("keuzuran", 6.96, True)]),
    (8.90, [("orang", 7.78, False), ("susah", 7.98, False), ("nak", 8.34, False), ("bergerak", 8.52, True)]),
    (9.60, [("sangat", 8.92, False), ("sesuai", 9.18, True)]),
    (10.60, [("ada", 9.62, False), ("tandas", 9.82, False), ("macam", 10.18, False), ("ni", 10.46, False)]),
    (12.25, [("Ini", 10.66, False), ("baldi", 10.80, True), ("untuk", 11.30, False), ("kotoran", 11.60, False)]),
    (13.50, [("Letak", 12.40, False), ("dalam", 12.80, False), ("ni", 13.02, False)]),
    (14.60, [("buka", 13.58, False), ("penutup", 13.72, True), ("dia", 14.28, False)]),
    (15.60, [("Nak", 14.72, False), ("guna", 15.02, False), ("boleh", 15.34, True)]),
    (16.60, [("tak", 15.62, False), ("nak", 15.78, False), ("guna", 15.90, False), ("boleh", 16.20, True)]),
    (17.60, [("Kalau", 16.68, False), ("nak", 16.92, False), ("guna", 17.10, False)]),
    (18.70, [("sarung", 17.66, False), ("plastik", 17.92, True), ("dulu", 18.34, False)]),
    (19.90, [("Kalau", 18.78, False), ("tak", 19.04, False), ("nak", 19.22, False), ("guna", 19.38, False)]),
    (21.22, [("ini", 19.98, False), ("kita", 20.24, False), ("letak", 20.50, False), ("kat", 20.86, False), ("atas", 20.98, False)]),
    (22.60, [("lubang", 21.24, False), ("jamban", 21.60, True), ("rumah", 21.86, False), ("kita", 22.06, False)]),
    (24.40, [("dan", 22.70, False), ("terus", 23.22, True), ("boleh", 23.52, False), ("guna", 24.00, True)]),
]   # ayat "… kuat" sebelum "Berminat" tak jelas → suara kekal, tiada kapsyen (CTA dah mula)
HOOK = dict(end=4.20, x=20, y=110, kicker="Tandas mudah alih", title="Portable.", title_at=0.30,
            sub=[(G(("Tandas ", False), ("duduk", True), (".", False)), 3.20)])
LABELS = [  # (mula, tamat, teks)
    (6.62, 10.58, "sesuai untuk"),
    (14.72, 18.70, "cara guna"),
    (18.78, 24.40, "tanpa baldi"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.30, 6.50, G(("Ada ", False), ("baldi", True), (" lagi.", False))),
    (6.62, 7.78, G(("Orang ", False), ("uzur", True), (" ✓", False))),
    (7.78, 8.92, G(("Susah ", False), ("bergerak", True), (" ✓", False))),
    (8.92, 10.58, G(("Sangat ", False), ("sesuai.", True))),
    (14.72, 15.62, G(("Nak guna? ", False), ("Boleh", True), (" ✓", False))),
    (15.62, 16.66, G(("Tak nak? ", False), ("Boleh", True), (" ✓", False))),
    (17.66, 18.78, G(("Sarung ", False), ("plastik", True), (" ✓", False))),
    (20.98, 23.00, G(("Atas ", False), ("jamban", True), (" ✓", False))),
    (23.22, 24.42, G(("Terus ", False), ("guna.", True))),
]
PANELS = [
    dict(start=10.62, end=14.68, label="dalam ni", title=("Siap", "baldi."),
         items=[(11.30, "01", G(("Untuk ", False), ("kotoran", True))), (12.40, "02", G(("Letak ", False), ("dalam", True))),
                (13.60, "03", G(("Buka ", False), ("penutup", True)))]),
]
CTA = dict(at=24.46, y=1150, kicker="TANDAS MUDAH ALIH", name=[G(("Portable", False)), G(("Toilet", True))],
           desc=G(("Siap ", False), ("baldi", True), (" · sesuai untuk orang uzur.", False)),
           button="Tekan beg kuning", button_at=25.20, photo_w=300, photo_h=290)
COVERS = [  # at = masa video ASAL
    dict(at=34.5, label="tandas mudah alih", kicker="Sesuai untuk orang uzur", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Siap ", False), ("baldi", True)), G(("Mudah ", False), ("alih", True))]),
    dict(at=1.2, label="tandas duduk", kicker="Tandas mudah alih", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Siap ", False), ("baldi", True))]),
]
