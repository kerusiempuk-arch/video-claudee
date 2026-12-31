# Drain sink double bowl v2 – injap lutsinar, boleh laras (Drive 1yW-6WFYLr0aLVe0csITWnPYEcEeB9WQF)
# Pembukaan (2.36–3.98) kamera terjunam ke lantai → gambar diganti dengan 0.20–1.82 (muka + produk penuh), suara kekal:
#   ffmpeg -i raw.mp4 -filter_complex "[0:v]split[a][b];[b]trim=0.20:1.84,setpts=PTS-STARTPTS+2.35/TB[c];[a][c]overlay=eof_action=pass:enable='between(t,2.35,3.98)'[v]" -map "[v]" -map 0:a -c:a copy -c:v libx264 -crf 13 -pix_fmt yuv420p raw_m.mp4  → build guna raw_m.mp4
REMOVE = [
    (0.00, 2.36),     # bunyi / belum mula bercakap
    (4.10, 6.37),     # senyap + "okay, haa"
    (12.78, 14.06),   # "haa, belah…" (tak jelas, tak habis)
    (15.70, 16.20),   # "one…" (tersasul) sebelum "one way"
    (32.14, 32.66),   # "okay"
    (36.08, 36.58),   # "okay"
]
SRC_END = 42.50
TAIL = 0.45
PUNCH_Y = 0.25
END = 31.49
CAPTION_Y = 900       # muka turun sampai y~775 pada 32.5 s; tajuk hook/CTA duduk di dada (atas kapsyen)
CARD_Y = 1420
CAPTION_ACCENT = (255, 212, 59, 255)   # baju kelabu-biru
ZOOM = 0.04
SFX_WHOOSH = "drop"   # produk dapur / sinki

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (0.80, W_(("Drain", 0.08, False), ("sink", 0.45, True))),
    (1.66, W_(("double", 0.84, True), ("bowl", 1.28, True))),
    (3.20, W_(("Ini", 1.70, False), ("yang", 2.04, False), ("spesialnya", 2.32, True))),
    (4.02, W_(("Bowl", 3.24, True), ("dia ni", 3.56, False))),
    (5.18, W_(("dia ada", 4.04, False), ("filter", 4.26, True), ("dia", 4.80, False))),
    (6.02, W_(("Anti", 5.20, False), ("odour", 5.50, True))),
    (6.90, W_(("anti", 6.06, False), ("bau", 6.42, True))),
    (7.68, W_(("Ni", 6.94, False), ("dia ada", 7.40, False))),
    (8.62, W_(("injap", 7.82, True), ("dia", 8.24, False))),
    (9.36, W_(("one", 8.64, True), ("way", 8.98, True))),
    (10.36, W_(("warna", 9.42, False), ("jernih", 9.72, True), ("ni", 10.10, False))),
    (11.56, W_(("Jadinya", 10.38, False), ("kelodak ke", 10.90, True))),
    (12.80, W_(("tersumbat ke", 11.58, True), ("apa semua", 12.28, False))),
    (14.08, W_(("kita terus", 12.84, False), ("boleh", 13.30, False), ("nampak", 13.50, True))),
    (15.42, W_(("Dan kita", 14.12, False), ("buka saja", 14.48, True), ("sini", 15.08, False))),
    (16.28, W_(("boleh", 15.50, False), ("cuci", 15.74, True))),
    (17.90, W_(("Jadi ni", 16.30, False), ("dia punya", 16.80, False), ("jarak", 17.08, True))),
    (18.98, W_(("Kita", 17.94, False), ("boleh nak", 18.10, False), ("adjust", 18.58, True))),
    (19.80, W_(("nak", 19.00, False), ("panjang", 19.20, True))),
    (20.62, W_(("nak", 19.82, False), ("pendek", 19.98, True))),
    (22.00, W_(("ikut", 20.66, False), ("kesesuaian", 20.90, True))),
    (23.20, W_(("lubang", 22.02, False), ("sinki", 22.22, True), ("rumah kita", 22.44, False))),
    (24.40, W_(("Ini", 23.26, False), ("saluran", 23.44, False), ("utama", 23.78, True))),
    (25.36, W_(("saluran", 24.48, False), ("buang", 24.86, True))),
    (26.18, W_(("fleksibel", 25.40, True),)),
    (27.14, W_(("sangat", 26.24, False), ("tahan", 26.58, True))),
    (28.38, W_(("Berminat", 27.18, False), ("dengan", 27.80, False))),
    (29.08, W_(("drain", 28.42, True), ("sink", 28.72, True))),
    (30.16, W_(("double", 29.10, True), ("bowl", 29.48, True), ("ni", 29.80, False))),
    (31.49, W_(("dapatkan", 30.20, False), ("di beg", 30.54, True), ("kuning", 30.74, True))),
]
HOOK = dict(end=6.88, y=660, title_color=(255, 255, 255), kicker="drain sink, double", title="bowl",
            options=[("Ada filter", "01"), ("Anti odour", "02"), ("Anti bau", "03")], select_at=[4.26, 5.20, 6.06])
SECTIONS = [
    (6.94, 10.36, "kelebihan", "1 / 4", "ada injap one way"),
    (10.38, 16.28, "kelebihan", "2 / 4", "nampak & mudah dicuci"),
    (16.30, 23.20, "kelebihan", "3 / 4", "jarak boleh adjust"),
    (23.22, 27.12, "kelebihan", "4 / 4", "fleksibel & tahan"),
]
STICKERS = [
    (7.82, 10.30, "injap one way ✓", 600, 260, 2.0),
    (9.42, 10.30, "warna jernih ✓", 640, 340, -1.5),
    (13.50, 16.22, "terus nampak ✓", 640, 260, 2.0),
    (14.48, 16.22, "buka & cuci ✓", 680, 340, -1.5),
    (19.20, 20.62, "nak panjang ✓", 765, 260, 2.0),
    (19.98, 20.62, "nak pendek ✓", 780, 340, -1.5),
    (22.02, 23.14, "ikut lubang sinki ✓", 50, 260, 2.0),
    (23.78, 25.36, "saluran utama", 50, 260, 2.0),
    (24.86, 25.36, "saluran buang", 80, 340, -1.5),
    (25.40, 27.08, "fleksibel ✓", 50, 260, 2.0),
    (26.58, 27.08, "sangat tahan ✓", 50, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=40.0, text_up=-560, name="Drain Sink Double Bowl", points=["Anti bau", "Injap one way", "Boleh adjust"]),
    dict(at=22.5, text_up=-540, name="Drain Sink Double Bowl", points=["Warna jernih", "Mudah dicuci", "Fleksibel"]),
]
CTA = dict(title="tahan", title_at=27.18, title_y=660, title_color=(255, 255, 255), card_at=28.42, card_y=1460,
           card_label="Drain sink", name="Drain Sink Double Bowl", tags="anti bau · one way · fleksibel",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
