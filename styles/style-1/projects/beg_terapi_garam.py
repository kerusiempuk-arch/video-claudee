# Beg terapi garam (Drive 1eauRlKm4ItWEiYdqRD2V8CiiBYE91nkm) — Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.78, 2.47),    # "okey" + "ah" selepas "garam"
    (5.40, 6.30),    # "okey" + "haa" selepas "garam ni"
]
SRC_END = 17.2        # selepas "45 minit" tiada suara — simpan 2.5 s close-up alat kawalan untuk CTA
TAIL = 2.5
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 12.81
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju corak biru — aksen biru tenggelam → kuning
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.84, W_(("Beg", 0.00, False), ("terapi", 0.50, True))),
    (1.80, W_(("garam", 0.84, True))),
    (2.62, W_(("Cara", 1.82, False), ("dia", 2.02, False))),
    (3.92, W_(("panaskan", 2.64, True), ("garam", 3.14, False), ("ni", 3.64, False))),
    (4.74, W_(("Ini", 3.92, False), ("dia", 4.24, False), ("punya", 4.38, False))),
    (5.90, W_(("alat", 4.74, False), ("kontrol", 5.10, True), ("dia", 5.56, False))),
    (6.92, W_(("Kita", 5.92, False), ("boleh", 6.14, False), ("kawal", 6.38, True))),
    (8.50, W_(("ada", 6.92, False), ("segi", 7.24, False), ("masa dia", 7.56, True))),
    (9.40, W_(("30", 8.58, True), ("minit", 8.90, False))),
    (10.70, W_(("45", 9.42, True), ("minit", 9.86, False))),
]
HOOK = dict(end=3.90, y=100, kicker="beg terapi", title="garam",
            options=[("Terapi", "01"), ("Panaskan", "02")], select_at=[0.50, 2.64])
SECTIONS = [  # (mula, tamat, label, "n / 2", subtajuk)
    (3.92, 6.92, "kelebihan", "1 / 2", "ada alat kawalan"),
    (6.92, 10.56, "kelebihan", "2 / 2", "boleh kawal masa"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (5.10, 6.85, "alat kontrol ✓", 50, 260, 2.0),
    (8.58, 10.50, "30 minit ✓", 50, 260, 2.0),
    (9.42, 10.50, "45 minit ✓", 80, 340, -1.5),
]
CIRCLES = []
BIG_WORDS = []
COVERS = []
CTA = dict(title="garam", title_at=10.60, title_y=230, card_at=10.75, card_y=520,
           card_label="Beg Terapi Garam", name="Beg Terapi Garam", tags="panaskan garam · kawal masa · 30/45 minit",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
