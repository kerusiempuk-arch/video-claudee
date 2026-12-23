# Portable Toilet – baldi + penutup (Drive 1dn4OVq-42mHhvHlqVZnmVqWSIZL4Wh1X)
# RAW = raw_blur.mp4: plat kereta biru + perak di latar dikaburkan (jejak ORB) sebelum build
# Selepas build (video ni sahaja – tandas putih/simen cerah): gelapkan bayang teks tajuk + kapsyen
#   sed -i 's/text-shadow: 0 2px 10px rgba(0,0,0,.55), 0 1px 2px rgba(0,0,0,.6)/text-shadow: 0 0 5px rgba(0,0,0,.95), 0 2px 16px rgba(0,0,0,.9)/' <hf>/compositions/{captions,overlays}.html
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (6.58, 7.34),    # "haa"
    (12.24, 13.40),  # "okay" + "nah" (tinggal nafas selepas "macam ni")
    (15.72, 16.14),  # "nah"
    (20.72, 21.26),  # bunyi pendek
    (30.12, 30.98),  # "okay"
]
PAD = 0.12           # jangan potong rapat sangat ("sangat sesuai" bunyi tak habis – owner)
MIN_SILENCE = 0.36
SRC_END = 34.96      # tamat "beg kuning"; selepas ni bunyi kamera sahaja
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 29.34
HEAD_Y = 80            # kepala dekat atas, ada sedikit ruang → tajuk paling atas
LABEL_Y = 160          # pil label di bawah tajuk (kiri, atas garaj) supaya tak bertindih
CAPTION_Y = 1640       # bawah tandas (badan tandas putih → kapsyen putih tak nampak di 1380)
PHOTO = dict(at=34.5, crop=(20, 560, 1000, 960))   # tandas tutup + baldi
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.42, [("Portable", 0.05, True), ("toilet", 1.02, True)]),
    (3.22, [("ataupun", 1.44, False), ("tandas", 2.06, False), ("mudah", 2.40, True), ("alih", 2.80, True)]),
    (4.37, [("tandas", 3.32, False), ("duduk", 3.54, True)]),
    (5.52, [("Ada", 4.42, False), ("baldi", 4.58, True), ("lagi", 5.00, False)]),
    (6.52, [("kita", 5.56, False), ("letak", 5.72, False), ("kat", 6.02, False), ("sini", 6.16, False)]),
    (7.82, [("Orang", 6.74, False), ("keuzuran", 7.08, True)]),
    (9.14, [("orang", 7.90, False), ("susah", 8.10, False), ("nak", 8.46, False), ("bergerak", 8.64, True)]),
    (9.84, [("sangat", 9.16, False), ("sesuai", 9.42, True)]),
    (11.08, [("ada", 9.86, False), ("tandas", 10.06, False), ("macam", 10.42, False), ("ni", 10.70, False)]),
    (12.85, [("Ini", 11.14, False), ("baldi", 11.28, True), ("untuk", 11.90, False), ("kotoran", 12.20, False)]),
    (14.22, [("Letak", 13.00, False), ("dalam", 13.40, False), ("ni", 13.62, False)]),
    (15.32, [("buka", 14.30, False), ("penutup", 14.44, True), ("dia", 15.00, False)]),
    (16.32, [("Nak", 15.44, False), ("guna", 15.74, False), ("boleh", 16.06, True)]),
    (17.34, [("tak", 16.34, False), ("nak", 16.50, False), ("guna", 16.62, False), ("boleh", 16.92, True)]),
    (18.46, [("Kalau", 17.42, False), ("nak", 17.66, False), ("guna", 17.84, False)]),
    (19.56, [("sarung", 18.52, False), ("plastik", 18.78, True), ("dulu", 19.20, False)]),
    (20.88, [("Kalau", 19.64, False), ("tak", 19.90, False), ("nak", 20.08, False), ("guna", 20.24, False)]),
    (22.38, [("ini", 20.96, False), ("kita", 21.22, False), ("letak", 21.48, False), ("kat", 21.84, False), ("atas", 21.96, False)]),
    (23.76, [("lubang", 22.40, False), ("jamban", 22.76, True), ("rumah", 23.02, False), ("kita", 23.22, False)]),
    (25.56, [("dan", 23.86, False), ("terus", 24.38, True), ("boleh", 24.68, False), ("guna", 25.16, True)]),
]   # ayat "… kuat" sebelum "Berminat" tak jelas → suara kekal, tiada kapsyen (CTA dah mula)
HOOK = dict(end=4.32, x=20, y=110, kicker="Tandas mudah alih", title="Portable.", title_at=0.30,
            sub=[(G(("Tandas ", False), ("duduk", True), (".", False)), 3.32)])
LABELS = [  # (mula, tamat, teks)
    (6.74, 10.82, "sesuai untuk"),
    (15.44, 19.56, "cara guna"),
    (19.64, 25.56, "tanpa baldi"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.42, 6.62, G(("Ada ", False), ("baldi", True), (" lagi.", False))),
    (6.74, 7.90, G(("Orang ", False), ("uzur", True), (" ✓", False))),
    (7.90, 9.16, G(("Susah ", False), ("bergerak", True), (" ✓", False))),
    (9.16, 10.82, G(("Sangat ", False), ("sesuai.", True))),
    (15.44, 16.34, G(("Nak guna? ", False), ("Boleh", True), (" ✓", False))),
    (16.34, 17.40, G(("Tak nak? ", False), ("Boleh", True), (" ✓", False))),
    (18.52, 19.64, G(("Sarung ", False), ("plastik", True), (" ✓", False))),
    (21.96, 24.16, G(("Atas ", False), ("jamban", True), (" ✓", False))),
    (24.38, 25.58, G(("Terus ", False), ("guna.", True))),
]
PANELS = [
    dict(start=11.10, end=15.40, label="dalam ni", title=("Siap", "baldi."),
         items=[(11.90, "01", G(("Untuk ", False), ("kotoran", True))), (13.00, "02", G(("Letak ", False), ("dalam", True))),
                (14.32, "03", G(("Buka ", False), ("penutup", True)))]),
]
CTA = dict(at=25.62, y=1150, kicker="TANDAS MUDAH ALIH", name=[G(("Portable", False)), G(("Toilet", True))],
           desc=G(("Siap ", False), ("baldi", True), (" · sesuai untuk orang uzur.", False)),
           button="Tekan beg kuning", button_at=26.36, photo_w=300, photo_h=290)
EXTRA_SFX = [(9.15, "click", 0.0)]   # senyapkan whoosh atas "sangat sesuai" (SFX < 0.12 s selepasnya dibuang)
COVERS = [  # at = masa video ASAL
    dict(at=34.5, label="tandas mudah alih", kicker="Sesuai untuk orang uzur", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Siap ", False), ("baldi", True)), G(("Mudah ", False), ("alih", True))]),
    dict(at=1.2, label="tandas duduk", kicker="Tandas mudah alih", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Siap ", False), ("baldi", True))]),
]
