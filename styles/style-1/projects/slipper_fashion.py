# Slipper fashion / clog kelabu (Drive 1dTa_zh3MU-L79CfoOCGcevieutWdHonP)
# RAW = raw_e.mp4: ffmpeg -i raw.mp4 -vf "trim=0:35.0,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.6" -af "volume=0:enable='gte(t,35.22)',apad=whole_dur=35.6" -t 35.6
#   (selepas "kuning" dia terus pusing + ada bunyi lain: frame terakhir dibekukan & bunyi disenyapkan supaya "-ning" tak dipudarkan)
REMOVE = [
    (12.12, 14.60),  # ulangan "… tak berpeluh"
    (19.10, 19.77),  # "okay" sebelum "tengok"
    (29.20, 29.62), (31.94, 32.30),  # jeda
]
SRC_END = 35.42
TAIL = 0.45
PUNCH_Y = 0.4         # tangan + produk dulu, muka di hujung sahaja
END = 27.85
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
    (15.69, W_(("Tengok", 14.57, False), ("anti-slip", 14.99, True))),
    (16.41, W_(("anti-grip", 15.77, True),)),
    (17.89, W_(("jalan", 16.53, False), ("permukaan", 16.95, False), ("basah", 17.41, True))),
    (18.85, W_(("permukaan", 17.95, False), ("licin", 18.41, True))),
    (20.09, W_(("kita", 19.03, False), ("tak jatuh", 19.33, True))),
    (21.49, W_(("Pakai", 20.21, False), ("lebih", 20.63, False), ("yakin", 20.89, True))),
    (22.73, W_(("Tengok", 21.63, False), ("siap ada", 21.97, False), ("tali", 22.33, True))),
    (23.57, W_(("belah", 22.75, False), ("belakang ni", 22.99, True))),
    (24.71, W_(("untuk", 23.59, False), ("kaki", 23.99, False), ("kita", 24.41, False))),
    (25.99, W_(("supaya", 24.73, False), ("lebih", 25.05, False), ("kemas", 25.29, True))),
    (26.89, W_(("Berminat", 26.11, False), ("dapatkan", 26.55, False))),
    (27.85, W_(("di beg", 26.91, True), ("kuning", 27.07, True))),
]
HOOK = dict(end=6.14, y=100, kicker="slipper fashion", title="terbaru",
            options=[("Siap berlubang", "01"), ("Pengaliran udara", "02")], select_at=[3.74, 4.96])
SECTIONS = [
    (6.18, 11.60, "kelebihan", "1 / 3", "kaki tak panas, lebih selesa"),
    (11.68, 21.57, "kelebihan", "2 / 3", "tapak tebal & anti-slip"),
    (21.61, 26.05, "kelebihan", "3 / 3", "ada tali belakang"),
]
STICKERS = [
    (9.12, 11.52, "lebih selesa ✓", 50, 260, 2.0),
    (9.98, 11.52, "tak panas ✓", 80, 340, -1.5),
    (10.78, 11.52, "tak berpeluh ✓", 110, 420, 1.5),
    (13.06, 14.49, "span tebal ✓", 50, 260, 2.0),
    (14.99, 21.49, "anti-slip ✓", 50, 260, 2.0),
    (17.41, 19.90, "permukaan basah ✓", 80, 340, -1.5),
    (18.41, 19.90, "permukaan licin ✓", 110, 420, 1.5),
    (22.33, 25.99, "ada tali ✓", 50, 260, 2.0),
    (25.29, 25.99, "kemas ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="kemas", title_at=26.11, title_y=850, card_at=26.19, card_y=1480,
           card_label="Slipper", name="Slipper Fashion", tags="selesa · anti-slip · ada tali",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
COVERS = [  # at = masa video ASAL
    dict(at=34.1, name="Slipper Fashion", points=["Kaki tak panas", "Anti-slip", "Ada tali"], text_up=20),
    dict(at=1.0, name="Slipper Fashion", points=["Lebih selesa", "Tapak tebal", "Anti-slip"], text_up=-600),
]
