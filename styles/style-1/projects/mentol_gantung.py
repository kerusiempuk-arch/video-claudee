# Mentol gantung boleh cas – LED, cas Type-C, 3 mode (Drive 1QAaZIO_XCdtz-ts6mwVR6XBhCvFMWUnc)
# Orang berpaling sebaik lepas "kuning" → bekukan frame 43.45 + senyapkan selepas 43.66, build & cover guna raw_e.mp4:
#   ffmpeg -i raw.mp4 -vf "trim=0:43.45,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.7" -af "volume=0:enable='gte(t,43.66)',apad=whole_dur=44.15" -t 44.15 -c:v libx264 -preset veryfast -crf 13 -pix_fmt yuv420p -c:a aac -b:a 256k raw_e.mp4
SILENCE_DB = -200     # potongan manual: detik lampu menyala dalam gelap (18.65 s) senyap, potongan auto akan membuangnya
REMOVE = [
    (0.00, 0.32),  # bunyi sebelum mula
    (5.30, 6.80),  # klik + 'okay'
    (7.28, 7.70),  # senyap
    (8.20, 8.40),  # senyap
    (9.02, 9.47),  # 'oke' sebelum "sangat terang"
    (10.22, 11.79),  # "dia ada… be… be…" (gagap; owner dengar) sebelum ayat lengkap
    (12.40, 12.60),  # senyap
    (15.30, 15.54),  # senyap
    (16.42, 18.20),  # berjalan masuk bilik gelap (detik lampu menyala KEKAL)
    (20.82, 21.22),  # senyap
    (21.98, 22.42),  # senyap
    (23.14, 24.08),  # senyap
    (26.40, 29.10),  # kamera ke lantai
    (34.10, 34.90),  # 'okay'
    (37.32, 37.58),  # senyap
    (38.46, 39.84),  # 'boleh' pertama (gagap)
]
SRC_END = 44.05
TAIL = 0.45
PUNCH_Y = 0.12        # kepala tinggi dalam frame
END = 30.45
CAPTION_Y = 740       # dagu turun ke ~690
CARD_Y = 1450
CAPTION_ACCENT = (255, 212, 59, 255)   # baju biru muda
BRIGHTEN = {"exposure": 0.1, "shadows": 0.2, "blacks": 0.0}   # muka sedikit gelap; bilik gelap mesti kekal gelap
ZOOM = 0.04
EXTRA_SFX = [(11.94, "click", 0.8)]   # suis lampu

CAPTIONS = [
    (1.95, [('Mentol', 0, True), ('gantung', 0.83, True), ('saja', 1.48, False)]),
    (3.27, [('tak payah', 1.98, False), ('nak tarik', 2.44, False), ('wire', 2.92, True)]),
    (4.03, [('nak apa', 3.30, False)]),
    (4.99, [('Ini', 4.06, False), ('hanger', 4.26, True), ('dia', 4.68, False)]),
    (5.99, [('Nak cas', 5.02, True), ('kat sini', 5.50, False)]),
    (6.58, [('Type-C', 6.02, True)]),
    (7.33, [('Sangat', 6.58, False), ('terang', 6.91, True)]),
    (8.81, [('Dia ada', 7.33, False), ('banyak', 7.96, True), ('saiz', 8.32, True)]),
    (9.71, [('Tengok', 8.84, False), ('aku buka', 9.10, False)]),
    (10.65, [('kat tempat', 9.74, False), ('gelap', 10.29, True)]),
    (11.52, [('Tengok', 10.68, False), ('kat sini', 11.06, True)]),
    (12.97, [('Tengok', 12.62, False)]),
    (14.17, [('Ini', 13.00, False), ('mode', 13.22, True), ('pertama', 13.44, True)]),
    (14.91, [('Sangat', 14.20, False), ('terang', 14.48, True)]),
    (15.63, [('Mode', 14.94, True), ('kedua', 15.14, True)]),
    (16.35, [('dia', 15.66, False), ('malap', 15.82, True), ('sikit', 16.04, False)]),
    (17.19, [('Mode', 16.38, True), ('ketiga', 16.54, True)]),
    (17.97, [('berkelip-kelip', 17.22, True)]),
    (19.65, [('Abang-abang', 18.00, False), ('pasar', 18.88, True), ('malam', 19.16, True)]),
    (20.41, [('abang-abang', 19.68, False), ('yang', 20.26, False)]),
    (22.01, [('penjaja', 20.44, True), ('kat tepi', 20.92, False), ('jalan tu', 21.30, False)]),
    (22.97, [('sangat', 22.04, False), ('sesuai', 22.38, True)]),
    (24.43, [('Nak bawa', 23.00, False), ('pun', 23.54, False), ('senang', 23.72, True)]),
    (25.37, [('Sekali', 24.46, False), ('cas', 24.74, True), ('saja', 24.98, False)]),
    (26.25, [('Habis', 25.40, False), ('berniaga', 25.70, True)]),
    (27.27, [('boleh', 26.28, False), ('simpan', 26.66, True)]),
    (27.89, [('bawa', 27.30, False), ('balik', 27.52, False)]),
    (28.93, [('dan', 27.92, False), ('cas', 28.16, True), ('balik', 28.38, True)]),
    (29.39, [('Berminat', 28.96, False)]),
    (30.45, [('klik', 29.42, False), ('beg', 29.60, True), ('kuning', 29.74, True)]),
]
HOOK = dict(end=3.95, y=1205, title_color=(255, 255, 255), kicker="mentol", title="gantung",
            options=[("Gantung saja", "01"), ("Tak payah wire", "02")], select_at=[0.83, 1.98])
SECTIONS = [
    (5.00, 8.78, "kelebihan", "1 / 4", "cas guna Type-C"),
    (8.82, 12.96, "kelebihan", "2 / 4", "terangkan tempat gelap"),
    (13.00, 17.92, "kelebihan", "3 / 4", "ada 3 mode cahaya"),
    (17.96, 27.90, "kelebihan", "4 / 4", "sesuai untuk niaga malam"),
]
STICKERS = [
    (4.26, 4.95, "ada hanger ✓", 50, 260, 2.0),
    (6.02, 8.74, "cas Type-C ✓", 50, 260, 2.0),
    (6.91, 8.74, "sangat terang ✓", 50, 340, -1.5),
    (7.96, 8.74, "banyak saiz ✓", 50, 420, 1.5),
    (10.29, 11.50, "tempat gelap", 50, 260, 2.0),
    (13.32, 17.90, "mode 1: terang", 50, 260, 2.0),
    (14.98, 17.90, "mode 2: malap", 50, 340, -1.5),
    (16.40, 17.90, "mode 3: berkelip", 50, 420, 1.5),
    (18.88, 22.89, "pasar malam ✓", 50, 260, 2.0),
    (20.44, 22.89, "penjaja ✓", 50, 340, -1.5),
    (23.72, 27.85, "senang bawa ✓", 50, 260, 2.0),
    (24.74, 27.85, "sekali cas saja ✓", 50, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=29.0, text_up=-560, name="Mentol Gantung", points=["Cas Type-C", "3 mode", "Sangat terang"]),
    dict(at=25.2, text_up=-600, name="Mentol Gantung", points=["Tak payah wire", "Senang bawa", "Boleh cas"]),
]
CTA = dict(title="terang", title_at=27.95, title_y=1345, title_color=(255, 255, 255), card_at=28.16, card_y=1520,
           card_label="Mentol gantung", name="Mentol Gantung", tags="Type-C · 3 mode · terang",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
