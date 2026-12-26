# Beg vakum v2 (beg simpan bantal/toto/selimut + pam penyedut) (Drive 1oiQMIaCz1_ytdMuTFnzRf2XOPAp_0tJ9) — Style 1
REMOVE = [
    (4.90, 5.175),   # "aa" sebelum "dalam ni"
    (5.60, 6.14),    # "aa" sebelum "dia"
    (7.06, 8.40),    # "dapat" pertama (diulang)
    (9.74, 10.04),   # "okey"
    (13.84, 14.36),  # "haa"
    (15.94, 18.12),  # "okey" + bunyi pam tanpa cakap
    (20.98, 21.56),  # "okey"
]
SRC_END = 27.93
TAIL = 0.0
PUNCH_Y = 0.25

END = 20.61
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # zip + pam biru
BRIGHTEN = {"exposure": 0.3, "shadows": 0.25, "blacks": 0.05}   # muka gelap walaupun YAVG 101 (dinding cerah)

CAPTIONS = [
    (1.32, [("Beg", 0.06, False), ("vakum", 0.48, True)]),
    (2.50, [("Nak", 1.32, False), ("simpan", 1.44, False), ("bantal", 1.86, True)]),
    (3.70, [("nak", 2.50, False), ("simpan", 2.72, False), ("toto", 3.06, True)]),
    (4.62, [("nak", 3.70, False), ("simpan", 3.92, False), ("selimut", 4.20, True)]),
    (5.08, [("dalam", 4.68, False), ("ni", 4.92, False)]),
    (5.72, [("Dia", 5.12, False), ("lebih", 5.42, False)]),
    (6.44, [("dapat", 5.76, False), ("simpan", 6.06, True)]),
    (7.08, [("lebih", 6.44, True), ("lama", 6.70, True)]),
    (8.18, [("Kita", 7.10, False), ("sedut", 7.44, True), ("udara", 7.76, True)]),
    (8.90, [("kat", 8.18, False), ("dalam", 8.36, False), ("ni", 8.64, False)]),
    (9.70, [("pakai", 8.94, False), ("pam", 9.46, True)]),
    (10.86, [("penyedut", 9.72, True), ("yang", 10.12, False), ("diberi", 10.26, False)]),
    (11.58, [("Kita", 10.90, False), ("sedut", 11.20, True)]),
    (12.45, [("macam", 11.60, False), ("tu", 11.84, False), ("saja", 12.02, False)]),
    (13.38, [("Udara", 12.50, True), ("yang", 12.92, False), ("dalam", 13.08, False)]),
    (14.24, [("dia", 13.50, False), ("akan", 13.76, False)]),
    (15.10, [("sedut", 14.26, False), ("keluar", 14.70, True)]),
    (15.92, [("Dengan", 15.12, False), ("macam", 15.48, False), ("ni", 15.68, False)]),
    (16.80, [("dalaman", 15.94, False), ("dia", 16.60, False)]),
    (17.86, [("akan", 16.82, False), ("jadi", 16.96, False), ("vakum", 17.18, True)]),
    (18.78, [("Berminat", 17.88, False), ("dengan", 18.32, False)]),
    (19.68, [("beg", 18.80, False), ("vakum", 19.02, True), ("ni", 19.42, False)]),
    (20.61, [("dapatkan", 19.70, False), ("di beg", 20.04, True), ("kuning", 20.24, True)]),
]
HOOK = dict(end=5.08, y=100, kicker="beg simpan", title="vakum",
            options=[("Bantal", "01"), ("Toto", "02"), ("Selimut", "03")], select_at=[1.86, 3.06, 4.20])
SECTIONS = [
    (5.08, 7.08, "kelebihan", "1 / 3", "simpan dalam beg"),
    (7.08, 12.45, "kelebihan", "2 / 3", "sedut udara guna pam"),
    (12.45, 17.86, "kelebihan", "3 / 3", "dalaman jadi vakum"),
]
STICKERS = [  # muka di kiri atas -> sticker di kanan
    (6.06, 7.04, "lebih lama ✓", 690, 260, 2.0),
    (9.72, 12.40, "pam diberi ✓", 690, 260, 2.0),
    (11.00, 12.40, "sedut macam tu saja ✓", 530, 340, -1.5),
    (14.70, 17.80, "udara keluar ✓", 660, 260, 2.0),
    (17.18, 17.80, "jadi vakum ✓", 690, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=26.4, name="Beg Vakum", points=["Bantal", "Toto", "Selimut"], text_up=-420),
    dict(at=13.4, name="Beg Vakum", points=["Sedut udara", "Pam diberi", "Simpan lebih lama"], text_up=-540),
]
CTA = dict(title="vakum", title_at=17.88, title_y=200, card_at=18.32, card_y=1460,
           card_label="Beg Vakum", name="Beg Vakum", tags="bantal · toto · selimut",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
