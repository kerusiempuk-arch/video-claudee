# Gris sintetik (rantai motor) (Drive 1nZO87SumTbHfrJYJl94n3VW5Z6B9Ca9Q)
# Video demo TANPA suara: audio asal ada nada penggera 400–800 Hz sepanjang video, hanya sembang pendek tak jelas (tiada ayat jualan / "beg kuning").
# RAW = raw_mute.mp4:  ffmpeg -i raw.mp4 -map 0:v:0 -map 0:a:0 -c:v copy -af volume=0 -c:a aac -b:a 256k raw_mute.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.00, 6.30),    # letak berus, ambil balang (kamera bergerak)
    (9.00, 12.20),   # balang statik
    (14.70, 15.60),  # tangan tutup balang
    (21.60, 22.80),  # sapuan berulang
]
SRC_END = 26.20
TAIL = 0.0
SILENCE_DB = -200    # tiada suara -> semua potongan manual
PUNCH_Y = 0.5        # tangan + produk sahaja

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 17.60
CAPTION_Y = 680
CARD_Y = 1450
ZOOM = 0.04
CAPTIONS = []        # tiada ayat jelas untuk kapsyen
HOOK = dict(end=3.00, y=100, kicker="gris sintetik untuk", title="rantai",
            options=[("Rantai motor", "01"), ("Gris sintetik", "02")], select_at=[0.5, 1.7])
SECTIONS = [
    (3.00, 5.70, "langkah", "1 / 3", "gris sintetik"),       # tertulis pada label
    (5.70, 9.60, "langkah", "2 / 3", "ambil dengan berus"),
    (9.60, 14.20, "langkah", "3 / 3", "sapu pada rantai"),
]
STICKERS = [
    (3.50, 5.55, "warna jernih ✓", 50, 260, 2.0),
    (8.40, 9.50, "celup berus ✓", 50, 260, -1.5),
    (10.30, 14.05, "sapu saja ✓", 50, 260, 2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=8.0, name="Gris Sintetik", points=["Rantai motor", "Warna jernih", "Sapu saja"], text_up=-540),
    dict(at=13.5, name="Gris Sintetik", points=["Rantai motor", "Warna jernih", "Sapu saja"], text_up=-540),
]
CTA = dict(title="rantai", title_at=14.20, title_y=230, card_at=14.70, card_y=1500,
           card_label="Gris Sintetik", name="Gris Sintetik", tags="rantai motor · sapu saja",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
