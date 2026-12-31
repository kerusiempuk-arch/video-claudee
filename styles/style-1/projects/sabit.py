# Sabit Branok (Drive 18Csh8JmEYx5Pmjhe5T6sb468FtmEqjHH)
# RAW = raw.mp4 + 0.5 s frame beku/senyap di hujung (footage tamat 0.1 s lepas "kuning"; tanpa ni "-ning" dipudarkan):
#   ffmpeg -i raw.mp4 -vf tpad=stop_mode=clone:stop_duration=0.5 -af apad=pad_dur=0.5 -c:v libx264 -crf 14 raw_pad.mp4
# Plat kereta di latar: disemak, terlindung belakang tiang/pagar – tak perlu kabur.
SILENCE_DB = -200     # potongan manual sepenuhnya: hayunan sabit (senyap) mesti kekal, potongan auto buang demo
REMOVE = [
    (0.00, 0.44),     # "ha"
    (1.70, 2.20),     # jeda + "ha"
    (5.86, 7.09),     # jeda + "ha"
    (7.44, 8.15),     # jeda (kekalkan hayunan 8.15–8.75)
    (8.75, 10.20),    # "okay" + "ha"
    (12.05, 12.66),   # "ha"
    (13.87, 14.58),   # "ha"
    (14.89, 15.18),   # burung (kekalkan hayunan 15.18–15.95)
    (15.95, 16.27),   # "ha"
    (17.46, 18.19),   # "ha"
    (18.40, 18.85),   # (kekalkan hayunan 18.85–19.50)
    (19.50, 19.88),   # "ha"
    (20.94, 21.36),   # "ha"
    (22.24, 22.92),   # "okay"
    (24.14, 24.88),   # "okay"
]
SRC_END = 28.95
TAIL = 0.0
PUNCH_Y = 0.25
END = 19.29
CAPTION_Y = 680
CARD_Y = 1450
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju biru muda

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.24, W_(("Sabit", 0.02, True), ("daripada", 0.48, False), ("Branok", 0.84, True))),
    (2.20, W_(("Tengok", 1.28, False), ("aku buat", 1.60, False))),
    (3.46, W_(("Aku cuba", 2.24, False), ("potong", 2.74, True), ("dahan", 3.05, True))),
    (4.34, W_(("Ini aku", 3.50, False), ("dah potong", 3.86, False))),
    (4.90, W_(("dah", 4.36, False), ("sebelum ni", 4.50, False))),
    (5.60, W_(("Tengok", 4.94, True),)),
    (6.52, W_(("Ni aku", 5.88, False), ("potong", 6.16, True))),
    (7.35, W_(("belah", 6.53, False), ("sini", 6.66, False), ("pula", 6.88, False))),
    (8.92, W_(("Sekali", 7.86, True), ("potong", 8.14, True), ("saja", 8.66, False))),
    (9.40, W_(("Sini", 8.95, False),)),
    (11.18, W_(("Sekali", 10.15, True), ("potong", 10.42, True), ("saja", 10.90, False))),
    (11.60, W_(("Ni", 11.20, False),)),
    (13.10, W_(("Sekali", 12.10, True), ("potong", 12.40, True), ("saja", 12.86, False))),
    (13.98, W_(("Sangat", 13.22, False), ("tajam", 13.60, True))),
    (15.20, W_(("Ada", 14.06, False), ("pelbagai", 14.34, True), ("saiz", 14.76, True))),
    (16.26, W_(("Berminat", 15.28, False), ("dengan", 15.76, False))),
    (18.00, W_(("sabit", 16.30, True), ("daripada", 16.82, False), ("Branok ni", 17.30, True))),
    (19.29, W_(("Dapatkan", 18.04, False), ("di beg", 18.40, True), ("kuning", 18.58, True))),
]
HOOK = dict(end=4.90, y=1200, title_color=(255, 255, 255), kicker="cuba guna", title="sabit",   # muka tinggi -> tajuk di bawah, atas seluar gelap
            options=[("Sabit Branok", "01"), ("Potong dahan", "02")], select_at=[0.30, 2.74])
SECTIONS = [
    (4.92, 13.12, "kelebihan", "1 / 2", "sekali potong saja"),
    (13.12, 15.22, "kelebihan", "2 / 2", "tajam, pelbagai saiz"),
]
STICKERS = [  # demo: muka kiri atas -> sticker kanan, pop selepas dahan putus
    (7.86, 9.10, "sekali potong ✓", 600, 260, 2.0),
    (10.15, 11.30, "sekali potong ✓", 600, 260, -1.5),
    (12.10, 13.08, "sekali potong ✓", 600, 260, 2.0),
    (13.60, 15.18, "sangat tajam ✓", 50, 260, 2.0),
    (14.34, 15.18, "pelbagai saiz ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
EXTRA_SFX = [(5.35, "whoosh", 0.5), (7.38, "whoosh", 0.5), (9.55, "whoosh", 0.5), (11.70, "whoosh", 0.5)]  # hayunan sabit
CTA = dict(title="tajam", title_at=16.30, title_y=840, title_color=(255, 255, 255), card_at=15.30, card_y=1460,
           card_label="Sabit", name="Sabit Branok", tags="tajam · pelbagai saiz",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
COVERS = [
    dict(at=28.2, name="Sabit Branok", points=["Sekali potong", "Sangat tajam", "Pelbagai saiz"], text_up=-640),
    dict(at=25.80, name="Sabit Branok", points=["Sekali potong", "Sangat tajam", "Pelbagai saiz"], text_up=-560),
]
