# Perangkap Lipas (Drive 1cAEf_Rx2NMFOZKbYnFfH9soa2ps3c4sC) — berdiri di dapur, baju hitam corak kuning; bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (13.02, 13.98),  # "ah" selepas "umpan dia"
]
SRC_END = 27.0
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 23.65
CAPTION_Y = 1010      # bawah corak kuning baju (900 = kata kunci tenggelam atas corak)
CARD_Y = 1450
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju hitam → kuning
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.05}   # dapur dinding kuning, muka gelap

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.86, [("Nak", 0.04, False), ("perangkap", 0.40, False)]),
    (1.76, [("lipas", 0.88, True), ("boleh", 1.36, False)]),
    (2.76, [("Cicak", 1.84, True), ("boleh", 2.32, False)]),
    (4.28, [("Atau", 2.84, False), ("apa-apa", 3.08, False), ("serangga", 3.50, True)]),
    (5.26, [("Letak", 4.46, False), ("kat", 4.78, False), ("rumah", 4.96, True)]),
    (6.24, [("atau", 5.28, False), ("mana-mana", 5.64, True)]),
    (7.60, [("ruang", 6.26, False), ("yang", 6.68, False), ("sesuai", 6.90, True)]),
    (8.56, [("Ini", 7.66, False), ("seal", 7.96, True), ("dia ni", 8.26, False)]),
    (9.54, [("Kita", 8.58, False), ("buka", 8.80, False), ("seal", 9.14, True)]),
    (10.24, [("dia", 9.56, False), ("pelekat", 9.80, True)]),
    (11.00, [("kat", 10.28, False), ("dalam", 10.50, True)]),
    (12.24, [("Ini", 11.10, False), ("umpan", 11.42, True), ("dia", 11.96, False)]),
    (13.18, [("Nanti", 12.28, False), ("kita", 12.60, False), ("tabur", 12.88, True)]),
    (14.24, [("umpan", 13.20, True), ("kat atas", 13.52, False), ("ini", 14.04, False)]),
    (15.30, [("Nanti", 14.28, False), ("serangga", 14.70, True)]),
    (16.22, [("cicak", 15.34, True), ("lipas", 15.82, True)]),
    (17.12, [("dia", 16.24, False), ("akan", 16.42, False), ("datang", 16.58, True)]),
    (18.36, [("Aku", 17.20, False), ("beli", 17.40, False), ("satu set", 17.66, True), ("ini", 18.12, False)]),
    (19.10, [("Satu", 18.40, False), ("kotak", 18.66, True)]),
    (20.56, [("sepuluh", 19.20, True), ("pieces", 19.68, True)]),
    (21.70, [("Harga", 20.78, False), ("sangat", 21.06, False), ("murah", 21.42, True)]),
    (22.76, [("Berminat", 21.74, False), ("dapatkan", 22.30, False)]),
    (23.65, [("di beg", 22.78, True), ("kuning", 22.94, True)]),
]
HOOK = dict(end=4.32, y=700, title_color=(255, 255, 255), kicker="perangkap", title="lipas",
            options=[("Lipas", "01"), ("Cicak", "02"), ("Serangga", "03")], select_at=[0.88, 1.84, 3.50])
SECTIONS = [
    (7.66, 11.04, "kelebihan", "1 / 3", "pelekat kat dalam"),
    (11.10, 17.12, "kelebihan", "2 / 3", "tabur umpan di atas"),
    (17.20, 20.74, "kelebihan", "3 / 3", "satu kotak 10 pieces"),
]
STICKERS = [
    (4.96, 5.60, "kat rumah ✓", 50, 260, 2.0),
    (5.64, 7.58, "mana-mana ✓", 740, 260, -1.5),
    (9.80, 11.00, "ada pelekat ✓", 680, 260, 2.0),
    (11.42, 14.20, "ada umpan ✓", 680, 260, 2.0),
    (14.70, 17.10, "serangga ✓", 790, 260, 2.0),
    (15.34, 17.10, "cicak ✓", 830, 340, -1.5),
    (15.82, 17.10, "lipas ✓", 810, 420, 1.5),
    (19.12, 20.72, "10 pieces ✓", 50, 260, 2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=21.5, name="Perangkap Lipas", points=["ada umpan", "10 pieces", "harga murah"], text_up=-560),
    dict(at=12.5, name="Perangkap Lipas", points=["lipas", "cicak", "serangga"], text_up=-560),
]
CTA = dict(title="murah", title_at=21.42, title_y=1270, title_color=(255, 255, 255), card_at=21.80, card_y=1460,
           card_label="Perangkap Lipas", name="Perangkap Lipas", tags="ada umpan · 10 pieces",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
