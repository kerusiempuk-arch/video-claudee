# Beg terapi garam v2 (Drive 1I9nYWu2G2rKkTxJz0_wzQhPJTHciDOD9)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (12.45, 12.76),  # bunyi pendek "eh" sebelum "kita tak payah"
    (16.80, 17.50),  # "okey"
    (19.25, 20.45),  # "ini dalam ini"
    (27.10, 29.10),  # "okey?" + bunyi selepas "terkeluar"
    (41.10, 42.30),  # "aa, ni" sebelum "daripada"
    (45.05, 45.32),  # bunyi pendek sebelum "sampai level"
    (48.10, 48.58),  # bunyi/nafas sebelum "membantu"
    (57.10, 57.62),  # bunyi pendek sebelum "macam buat kerja"
]
SRC_END = 74.62        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 58.08            # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 900       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.95, W_(("Beg", 0.00, False), ("terapi", 0.88, False), ("garam", 1.22, True))),
    (3.70, W_(("Dalam", 2.10, False), ("ni", 2.46, False), ("garam", 2.86, True))),
    (5.80, W_(("Kalau", 4.12, False), ("orang", 4.72, False), ("dulu-dulu", 5.04, False))),
    (7.12, W_(("dia", 5.94, False), ("panaskan", 6.22, True), ("garam", 6.74, False))),
    (8.80, W_(("lepas", 7.12, False), ("bungkus", 7.36, True), ("dengan kain", 7.80, False))),
    (10.20, W_(("Dengan", 9.02, False), ("ada", 9.36, False))),
    (11.10, W_(("alat", 10.28, True), ("macam ni", 10.56, False))),
    (11.95, W_(("kita", 11.14, False), ("tak", 11.36, False), ("payah", 11.60, True))),
    (13.00, W_(("nak", 11.90, False), ("panaskan", 12.22, True))),
    (13.70, W_(("secara", 12.74, False), ("biasa", 13.04, False))),
    (14.90, W_(("dan", 13.56, False), ("bungkus", 13.78, True), ("dengan kain", 14.06, False))),
    (16.40, W_(("Dalam", 15.10, False), ("bentuk", 15.34, False), ("macam ni", 15.68, False))),
    (18.20, W_(("Kita", 16.58, False), ("buka", 16.72, True), ("garam", 17.70, True))),
    (19.35, W_(("Dia", 18.22, False), ("dah buat", 18.40, False), ("elok-elok", 18.80, True))),
    (20.40, W_(("Tak", 19.64, False), ("akan", 19.80, False), ("tumpah", 19.94, True))),
    (21.60, W_(("tak", 20.42, False), ("akan", 20.58, False), ("terkeluar", 20.74, True))),
    (23.55, W_(("Ini", 21.84, False), ("alat", 22.24, False), ("kawalan", 22.64, True))),
    (24.90, W_(("Kita", 23.70, False), ("boleh", 23.94, False), ("kawal", 24.20, True))),
    (26.00, W_(("untuk", 24.66, False), ("jaga", 24.96, False), ("masa", 25.22, True))),
    (26.85, W_(("30", 26.06, True), ("minit", 26.32, False))),
    (28.15, W_(("45", 26.88, True), ("minit", 27.28, False), ("dan", 27.98, False))),
    (28.95, W_(("60", 28.20, True), ("minit", 28.50, False))),
    (30.05, W_(("Dan", 28.98, False), ("satu", 29.30, False), ("lagi", 29.62, False))),
    (31.60, W_(("tahap", 30.58, False), ("kepanasan", 30.92, True))),
    (33.25, W_(("daripada", 31.62, False), ("level", 32.44, False), ("1", 32.76, True))),
    (34.10, W_(("level", 33.34, False), ("2", 33.62, True))),
    (35.05, W_(("hingga", 34.14, False), ("level", 34.22, False), ("9", 34.50, True))),
    (36.45, W_(("Kita", 35.06, False), ("boleh", 35.34, False), ("kawal sendiri", 35.58, True))),
    (38.25, W_(("Membantu", 36.48, False), ("mengatasi", 37.46, False))),
    (39.80, W_(("masalah", 38.26, False), ("sakit", 38.86, False), ("lutut", 39.24, True))),
    (40.75, W_(("Orang", 39.82, False), ("perempuan", 40.16, False))),
    (41.65, W_(("yang", 40.76, False), ("period", 41.16, True))),
    (42.72, W_(("lenguh-lenguh", 41.70, False), ("badan", 42.16, True))),
    (43.75, W_(("macam", 42.74, False), ("buat", 43.10, False), ("kerja", 43.38, False))),
    (45.20, W_(("duduk", 43.78, True), ("lama", 44.10, False), ("kat kerusi", 44.38, False))),
    (46.65, W_(("Sakit", 45.24, False), ("pinggang", 45.58, True))),
    (48.25, W_(("Kita", 46.66, False), ("letak", 47.24, False), ("kat pinggang", 47.60, True))),
    (49.60, W_(("kita", 48.26, False), ("ketatkan", 48.72, True))),
    (51.10, W_(("Ini", 49.62, False), ("dia", 49.90, False), ("ada tali", 50.06, True))),
    (52.14, W_(("Sakit", 51.12, False), ("bahu", 51.76, True))),
    (52.72, W_(("drive", 52.16, True), ("kereta", 52.56, False))),
    (53.65, W_(("jauh-jauh", 52.74, False), ("ke", 53.38, False))),
    (54.60, W_(("Sangat", 53.68, False), ("sesuai", 54.02, True))),
    (55.72, W_(("Berminat", 54.62, False), ("dengan", 55.14, False))),
    (57.12, W_(("beg", 55.74, False), ("terapi", 56.12, True), ("garam ni", 56.40, True))),
    (58.08, W_(("dapatkan", 57.14, False), ("di beg", 57.52, True), ("kuning", 57.74, True))),
]
HOOK = dict(end=3.90, y=100, kicker="beg terapi", title="garam",
            options=[("Beg terapi", "01"), ("Isi garam", "02")], select_at=[0.10, 2.10])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (9.02, 21.70, "kelebihan", "1 / 3", "tak payah panaskan"),
    (21.84, 36.40, "kelebihan", "2 / 3", "set masa & panas"),
    (36.48, 53.60, "kelebihan", "3 / 3", "lutut · pinggang · bahu"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.22, 9.00, "panaskan garam ✗", 50, 250, 2.0),
    (7.36, 9.00, "bungkus kain ✗", 80, 320, -1.5),
    (11.60, 15.00, "tak payah panaskan ✓", 50, 250, 2.0),
    (13.78, 15.00, "tak payah bungkus ✓", 80, 320, -1.5),
    (19.94, 21.70, "tak tumpah ✓", 50, 250, 2.0),
    (20.74, 21.70, "tak terkeluar ✓", 80, 320, -1.5),
    (26.06, 28.95, "30 minit", 50, 260, 2.0),
    (26.88, 28.95, "45 minit", 80, 340, -1.5),
    (28.20, 28.95, "60 minit ✓", 110, 420, 1.5),
    (32.44, 35.05, "level 1", 50, 260, 2.0),
    (33.34, 35.05, "level 2", 80, 340, -1.5),
    (34.22, 35.05, "→ level 9 ✓", 110, 420, 1.5),
    (38.86, 46.60, "sakit lutut ✓", 50, 260, 2.0),
    (41.70, 46.60, "lenguh badan ✓", 80, 340, -1.5),
    (45.24, 46.60, "sakit pinggang ✓", 110, 420, 1.5),
    (50.06, 51.10, "ada tali ✓", 50, 250, 2.0),
    (51.12, 53.60, "sakit bahu ✓", 50, 250, 2.0),
    (52.16, 53.60, "drive jauh ✓", 80, 320, -1.5),
]
CIRCLES = []
BIG_WORDS = [(16.58, 18.20, "garam", True)]  # "sesuai." dibuang: tutup muka
COVERS = [  # at = masa video ASAL
    dict(at=72.5, name="Beg Terapi Garam", points=["Tak payah panaskan", "Set masa 30–60 minit", "9 level panas"]),
    dict(at=36.5, name="Beg Terapi Garam", points=["Set masa", "9 level panas", "Ada tali"]),
]
CTA = dict(title="garam", title_at=54.62, title_y=650, card_at=54.90, card_y=1460,
           card_label="Terapi Garam", name="Beg Terapi Garam", tags="set masa · 9 level · ada tali",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
