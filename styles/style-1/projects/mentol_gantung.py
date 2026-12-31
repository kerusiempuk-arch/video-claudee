# Mentol gantung boleh cas – LED, cas Type-C, 3 mode (Drive 1QAaZIO_XCdtz-ts6mwVR6XBhCvFMWUnc)
# Orang berpaling sebaik lepas "kuning" → bekukan frame 43.45 + senyapkan selepas 43.66, build & cover guna raw_e.mp4:
#   ffmpeg -i raw.mp4 -vf "trim=0:43.45,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.7" -af "volume=0:enable='gte(t,43.66)',apad=whole_dur=44.15" -t 44.15 -c:v libx264 -preset veryfast -crf 13 -pix_fmt yuv420p -c:a aac -b:a 256k raw_e.mp4
SILENCE_DB = -200     # potongan manual: detik lampu menyala dalam gelap (18.65 s) senyap, potongan auto akan membuangnya
REMOVE = [
    (0.00, 0.32),  # bunyi sebelum mula
    (5.30, 6.80),  # klik + 'okay'
    (7.28, 7.70),  # senyap
    (8.20, 8.40),  # senyap
    (9.02, 9.26),  # senyap
    (10.22, 11.28),  # 'emm' sebelum 'dia ada'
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
END = 31.17
CAPTION_Y = 740       # dagu turun ke ~690
CARD_Y = 1450
CAPTION_ACCENT = (255, 212, 59, 255)   # baju biru muda
BRIGHTEN = {"exposure": 0.1, "shadows": 0.2, "blacks": 0.0}   # muka sedikit gelap; bilik gelap mesti kekal gelap
ZOOM = 0.04
EXTRA_SFX = [(12.66, "click", 0.8)]   # suis lampu

CAPTIONS = [
    (1.95, [('Mentol', 0, True), ('gantung', 0.83, True), ('saja', 1.48, False)]),
    (3.27, [('tak payah', 1.98, False), ('nak tarik', 2.44, False), ('wire', 2.92, True)]),
    (4.03, [('nak apa', 3.3, False)]),
    (4.99, [('Ini', 4.06, False), ('hanger', 4.26, True), ('dia', 4.68, False)]),
    (5.99, [('Nak cas', 5.02, True), ('kat sini', 5.5, False)]),
    (6.59, [('Type-C', 6.02, True)]),
    (7.57, [('Sangat', 6.62, False), ('terang', 7.12, True)]),
    (9.53, [('Dia ada', 7.6, False), ('banyak', 8.68, True), ('saiz', 9.04, True)]),
    (10.43, [('Tengok', 9.56, False), ('aku buka', 9.82, False)]),
    (11.37, [('kat tempat', 10.46, False), ('gelap', 11.01, True)]),
    (12.24, [('Tengok', 11.4, False), ('kat sini', 11.78, True)]),
    (13.69, [('Tengok', 13.34, False)]),
    (14.89, [('Ini', 13.72, False), ('mode', 13.94, True), ('pertama', 14.16, True)]),
    (15.63, [('Sangat', 14.92, False), ('terang', 15.2, True)]),
    (16.35, [('Mode', 15.66, True), ('kedua', 15.86, True)]),
    (17.07, [('dia', 16.38, False), ('malap', 16.54, True), ('sikit', 16.76, False)]),
    (17.91, [('Mode', 17.1, True), ('ketiga', 17.26, True)]),
    (18.69, [('berkelip-kelip', 17.94, True)]),
    (20.37, [('Abang-abang', 18.72, False), ('pasar', 19.6, True), ('malam', 19.88, True)]),
    (21.13, [('abang-abang', 20.4, False), ('yang', 20.98, False)]),
    (22.73, [('penjaja', 21.16, True), ('kat tepi', 21.64, False), ('jalan tu', 22.02, False)]),
    (23.69, [('sangat', 22.76, False), ('sesuai', 23.1, True)]),
    (25.15, [('Nak bawa', 23.72, False), ('pun', 24.26, False), ('senang', 24.44, True)]),
    (26.09, [('Sekali', 25.18, False), ('cas', 25.46, True), ('saja', 25.7, False)]),
    (26.97, [('Habis', 26.12, False), ('berniaga', 26.42, True)]),
    (27.99, [('boleh', 27.0, False), ('simpan', 27.38, True)]),
    (28.61, [('bawa', 28.02, False), ('balik', 28.24, False)]),
    (29.65, [('dan', 28.64, False), ('cas', 28.88, True), ('balik', 29.1, True)]),
    (30.11, [('Berminat', 29.68, False)]),
    (31.17, [('klik', 30.14, False), ('beg', 30.32, True), ('kuning', 30.46, True)]),
]
HOOK = dict(end=3.95, y=1205, title_color=(255, 255, 255), kicker="mentol", title="gantung",
            options=[("Gantung saja", "01"), ("Tak payah wire", "02")], select_at=[0.83, 1.98])
SECTIONS = [
    (5.0, 9.5, "kelebihan", "1 / 4", "cas guna Type-C"),
    (9.54, 13.68, "kelebihan", "2 / 4", "terangkan tempat gelap"),
    (13.72, 18.64, "kelebihan", "3 / 4", "ada 3 mode cahaya"),
    (18.68, 28.62, "kelebihan", "4 / 4", "sesuai untuk niaga malam"),
]
STICKERS = [
    (4.26, 4.95, "ada hanger ✓", 50, 260, 2.0),
    (6.02, 9.46, "cas Type-C ✓", 50, 260, 2.0),
    (7.12, 9.46, "sangat terang ✓", 50, 340, -1.5),
    (8.68, 9.46, "banyak saiz ✓", 50, 420, 1.5),
    (11.01, 12.22, "tempat gelap", 50, 260, 2.0),
    (14.04, 18.62, "mode 1: terang", 50, 260, 2.0),
    (15.7, 18.62, "mode 2: malap", 50, 340, -1.5),
    (17.12, 18.62, "mode 3: berkelip", 50, 420, 1.5),
    (19.6, 23.61, "pasar malam ✓", 50, 260, 2.0),
    (21.16, 23.61, "penjaja ✓", 50, 340, -1.5),
    (24.44, 28.57, "senang bawa ✓", 50, 260, 2.0),
    (25.46, 28.57, "sekali cas saja ✓", 50, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=29.0, text_up=-560, name="Mentol Gantung", points=["Cas Type-C", "3 mode", "Sangat terang"]),
    dict(at=25.2, text_up=-600, name="Mentol Gantung", points=["Tak payah wire", "Senang bawa", "Boleh cas"]),
]
CTA = dict(title="terang", title_at=28.67, title_y=1345, title_color=(255, 255, 255), card_at=28.88, card_y=1520,
           card_label="Mentol gantung", name="Mentol Gantung", tags="Type-C · 3 mode · terang",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
