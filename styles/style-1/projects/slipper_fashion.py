# Slipper fashion / clog kelabu (Drive 1dTa_zh3MU-L79CfoOCGcevieutWdHonP)
# RAW = raw_e.mp4: ffmpeg -i raw.mp4 -vf "trim=0:35.0,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.6" -af "volume=0:enable='gte(t,35.22)',apad=whole_dur=35.6" -t 35.6
#   (selepas "kuning" dia terus pusing + ada bunyi lain: frame terakhir dibekukan & bunyi disenyapkan supaya "-ning" tak dipudarkan)
REMOVE = [
    (12.12, 14.60),  # ulangan "… tak berpeluh"
    (19.10, 19.77),  # "okay" sebelum "tengok"
    (21.32, 22.22),  # "anti-grip" (owner minta buang)
    (29.20, 29.62), (31.94, 32.30),  # jeda
]
SRC_END = 35.42
TAIL = 0.45
PUNCH_Y = 0.4         # tangan + produk dulu, muka di hujung sahaja
END = 27.23
CAPTION_Y = 680
CARD_Y = 1420
CAPTION_ACCENT = (255, 212, 59, 255)   # baju biru muda
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.64, W_(("Slipper", 0.20, False), ("fashion", 1.12, True))),
    (3.04, W_(("terbaru", 1.66, True), ("sekarang ni", 2.28, False))),
    (3.74, W_(("tengok", 3.30, False),)),
    (4.86, W_(("siap", 3.74, False), ("berlubang", 4.02, True))),
    (6.14, W_(("pengaliran", 4.96, False), ("udara", 5.44, True))),
    (7.60, W_(("terkena", 6.16, False), ("bahagian", 6.70, False), ("kaki kita", 7.04, False))),
    (8.42, W_(("lebih", 7.62, False), ("lancar", 7.84, True))),
    (9.72, W_(("Pakai", 8.68, False), ("lebih", 8.88, False), ("selesa", 9.12, True))),
    (10.64, W_(("kaki", 9.86, False), ("tak panas", 9.98, True))),
    (11.58, W_(("tak berpeluh", 10.78, True),)),
    (13.00, W_(("Tengok", 11.68, False), ("ada span", 12.04, True), ("lagi", 12.66, False))),
    (14.42, W_(("tebal", 13.06, True), ("bahagian", 13.48, False), ("tapak", 13.90, False))),
    (15.79, W_(("Tengok", 14.57, False), ("anti-slip", 14.99, True))),
    (17.27, W_(("jalan", 15.91, False), ("permukaan", 16.33, False), ("basah", 16.79, True))),
    (18.23, W_(("permukaan", 17.33, False), ("licin", 17.79, True))),
    (19.47, W_(("kita", 18.41, False), ("tak jatuh", 18.71, True))),
    (20.87, W_(("Pakai", 19.59, False), ("lebih", 20.01, False), ("yakin", 20.27, True))),
    (22.11, W_(("Tengok", 21.01, False), ("siap ada", 21.35, False), ("tali", 21.71, True))),
    (22.95, W_(("belah", 22.13, False), ("belakang ni", 22.37, True))),
    (24.09, W_(("untuk", 22.97, False), ("kaki", 23.37, False), ("kita", 23.79, False))),
    (25.37, W_(("supaya", 24.11, False), ("lebih", 24.43, False), ("kemas", 24.67, True))),
    (26.27, W_(("Berminat", 25.49, False), ("dapatkan", 25.93, False))),
    (27.23, W_(("di beg", 26.29, True), ("kuning", 26.45, True))),
]
HOOK = dict(end=6.14, y=100, kicker="slipper fashion", title="terbaru",
            options=[("Siap berlubang", "01"), ("Pengaliran udara", "02")], select_at=[3.74, 4.96])
SECTIONS = [
    (6.18, 11.60, "kelebihan", "1 / 3", "kaki tak panas, lebih selesa"),
    (11.68, 20.95, "kelebihan", "2 / 3", "tapak tebal & anti-slip"),
    (20.99, 25.43, "kelebihan", "3 / 3", "ada tali belakang"),
]
STICKERS = [
    (9.12, 11.52, "lebih selesa ✓", 50, 260, 2.0),
    (9.98, 11.52, "tak panas ✓", 80, 340, -1.5),
    (10.78, 11.52, "tak berpeluh ✓", 110, 420, 1.5),
    (13.06, 14.49, "span tebal ✓", 50, 260, 2.0),
    (14.99, 20.87, "anti-slip ✓", 50, 260, 2.0),
    (16.79, 19.28, "permukaan basah ✓", 80, 340, -1.5),
    (17.79, 19.28, "permukaan licin ✓", 110, 420, 1.5),
    (21.71, 25.37, "ada tali ✓", 50, 260, 2.0),
    (24.67, 25.37, "kemas ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="kemas", title_at=25.49, title_y=850, card_at=25.57, card_y=1480,
           card_label="Slipper", name="Slipper Fashion", tags="selesa · anti-slip · ada tali",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
COVERS = [  # at = masa video ASAL
    dict(at=34.1, name="Slipper Fashion", points=["Kaki tak panas", "Anti-slip", "Ada tali"], text_up=20),
    dict(at=1.0, name="Slipper Fashion", points=["Lebih selesa", "Tapak tebal", "Anti-slip"], text_up=-600),
]
