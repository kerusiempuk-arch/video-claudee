# Tai Chi Wellness Patch, video ke-2 (Drive 1SynUFYd6zTNIWvMrdLMAR4aL_5PCE45K) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.62, 4.42),    # "ah, dia dapat mening… dia dapat mening…" – simpan cubaan ke-3 yang lengkap
    (8.88, 9.90),    # "bau dia, tahu" – ulang, simpan "bau aroma herba"
    (12.15, 13.70),  # "okey, aah"
]
SRC_END = 42.6        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 32.66
CAPTION_Y = 900       # duduk, muka rendah dalam frame
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.94, W_(("Tai", 0.00, False), ("Chi", 0.52, False))),
    (2.06, W_(("Wellness", 0.96, True), ("Patch", 1.48, True))),
    (3.06, W_(("Dia", 2.08, False), ("dapat", 2.68, False))),
    (4.06, W_(("meningkatkan", 3.08, False),)),
    (5.60, W_(("tenaga", 4.08, True), ("lelaki", 4.52, True))),
    (6.48, W_(("Dia", 5.70, False), ("ada", 5.92, False), ("bau", 6.18, False))),
    (7.54, W_(("aroma", 6.50, False), ("herba", 7.02, True))),
    (8.70, W_(("Sesuai", 7.56, False), ("untuk", 8.10, False))),
    (9.68, W_(("lelaki", 8.72, True), ("yang", 9.30, False))),
    (10.80, W_(("selalu", 9.70, False), ("lesu", 9.92, True))),
    (11.96, W_(("Yang", 10.82, False), ("kerja", 11.16, False))),
    (12.52, W_(("penat-penat", 11.70, True),)),
    (13.52, W_(("drebar", 12.54, False), ("lori", 12.90, True), ("ke", 13.22, False))),
    (14.18, W_(("apa", 13.54, False), ("semua", 13.74, False))),
    (15.20, W_(("Kerja-kerja", 14.20, False), ("berat", 14.68, True))),
    (16.20, W_(("sakit", 15.22, False), ("pinggang", 15.40, True))),
    (16.98, W_(("lenguh-lenguh", 16.22, False), ("badan", 16.66, True))),
    (18.08, W_(("sakit", 17.00, False), ("urat", 17.32, True))),
    (18.94, W_(("Ini", 18.10, False), ("sangat", 18.10, False), ("sesuai", 18.36, True))),
    (20.00, W_(("Cara", 18.96, False), ("nak", 19.20, False), ("guna", 19.42, True))),
    (21.38, W_(("kita", 20.02, False), ("buka", 20.14, True), ("pelekat", 20.46, False))),
    (22.16, W_(("Kita", 21.40, False), ("tampal", 21.62, True))),
    (23.40, W_(("belah", 21.98, False), ("belakang", 22.18, True), ("kita", 22.58, False))),
    (24.10, W_(("Pada", 23.42, False), ("waktu", 23.60, False), ("malam", 23.82, True))),
    (25.24, W_(("sebelum", 24.12, False), ("tidur", 24.42, True))),
    (25.80, W_(("Waktu", 25.26, False), ("tidur", 25.40, False))),
    (26.70, W_(("kita", 25.82, False), ("buka", 26.04, True))),
    (27.82, W_(("Akhirnya", 26.72, False), ("kita", 26.94, False), ("akan", 27.18, False), ("rasa", 27.42, False))),
    (28.64, W_(("perubahan", 27.84, True), ("dia", 28.44, False))),
    (29.68, W_(("Berminat", 28.66, False), ("dengan", 29.36, False))),
    (31.52, W_(("Tai Chi", 29.70, False), ("Wellness", 30.46, True), ("Patch", 30.90, True))),
    (32.02, W_(("Dapatkan", 31.54, False), ("di", 31.96, False))),
    (32.66, W_(("beg", 32.04, True), ("kuning", 32.20, True))),
]
HOOK = dict(end=7.5, y=100, kicker="tai chi wellness", title="patch",
            options=[("Tenaga lelaki", "01"), ("Aroma herba", "02")],
            select_at=[4.08, 6.50])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (7.56, 14.10, "kelebihan", "1 / 3", "untuk lelaki yang selalu lesu"),
    (14.20, 18.90, "kelebihan", "2 / 3", "sakit pinggang, lenguh badan"),
    (18.96, 26.60, "kelebihan", "3 / 3", "tampal sebelum tidur"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (9.92, 14.0, "selalu lesu ✓", 50, 260, 2.0),
    (11.70, 14.0, "kerja penat ✓", 80, 340, -1.5),
    (12.90, 14.0, "drebar lori ✓", 110, 420, 1.5),
    (15.40, 18.8, "sakit pinggang ✓", 50, 260, 2.0),
    (16.66, 18.8, "lenguh badan ✓", 80, 340, -1.5),
    (17.32, 18.8, "sakit urat ✓", 110, 420, 1.5),
    (20.14, 26.5, "buka pelekat", 50, 260, 2.0),
    (21.62, 26.5, "tampal kat belakang", 80, 340, -1.5),
    (24.12, 26.5, "sebelum tidur", 110, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = [(27.84, 28.62, "perubahan", True)]
COVERS = [  # at = masa video ASAL
    dict(at=40.5, name="Tai Chi Wellness Patch", points=["tenaga lelaki", "aroma herba", "tampal sebelum tidur"]),
    dict(at=29.0, name="Tai Chi Wellness Patch", points=["sakit pinggang", "lenguh badan", "sakit urat"]),
]
CTA = dict(title="patch", title_at=28.66, title_y=230, card_at=28.8, card_y=1460,
           card_label="Tai Chi Wellness Patch", name="Tai Chi Wellness Patch", tags="tenaga lelaki · aroma herba · sebelum tidur",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
