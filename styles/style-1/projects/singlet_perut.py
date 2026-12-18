# Singlet perut (Drive 14enMsts0p8RzbzRmIf98s28bQU3XHMyM) — Style 1; produk sama pernah diedit dalam Style 3 (styles/style-3/projects/singlet.py)
# Bina: python3 -I styles/style-1/build.py work/v14en/raw.mp4 styles/style-1/projects/singlet_perut.py work/v14en/hf
REMOVE = [
    (5.42, 5.78),    # "aa"
    (6.92, 7.14),    # bunyi pendek "eh"
    (11.38, 11.86),  # "okay"
    (15.00, 15.92),  # "okay"
    (25.08, 25.38),  # "nah"
]
SRC_END = 28.10
TAIL = 0.0
PUNCH_Y = 0.25

END = 20.00
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

CAPTIONS = [
    (0.82, [("Ini", 0.00, False), ("bukan", 0.40, False)]),
    (1.20, [("singlet", 0.82, True)]),
    (2.56, [("biasa-biasa", 1.20, False), ("kan", 2.28, False)]),
    (3.66, [("Ini", 2.62, False), ("nak", 3.10, False), ("jaga", 3.32, False)]),
    (4.26, [("badan", 3.66, True)]),
    (4.64, [("nak", 4.28, False), ("badan", 4.38, False)]),
    (5.18, [("lebih", 4.64, False), ("tegak", 4.88, True)]),
    (6.12, [("cuba", 5.18, False), ("ini", 5.54, False)]),
    (6.84, [("Bahagian", 6.18, False), ("perut", 6.50, True)]),
    (7.60, [("dia", 6.84, False), ("ni", 7.14, False), ("tengok", 7.40, False)]),
    (8.54, [("dia", 7.60, False), ("ada", 7.70, False), ("span", 7.90, True)]),
    (8.90, [("dia", 8.54, False), ("lebih", 8.66, False)]),
    (9.56, [("bergetah", 8.90, True)]),
    (10.84, [("dia", 9.56, False), ("cotton", 9.84, True)]),
    (11.26, [("tengok", 10.84, False)]),
    (11.94, [("elastik", 11.26, True)]),
    (13.00, [("ada", 11.94, False), ("warna", 12.16, False), ("hitam", 12.42, True)]),
    (14.30, [("ada", 13.00, False), ("warna", 13.10, False), ("putih", 13.34, True)]),
    (14.78, [("Yang", 14.30, False), ("berminat", 14.40, False)]),
    (15.22, [("nak", 14.78, False), ("jaga", 14.96, False)]),
    (16.04, [("badan", 15.22, True), ("tu", 15.62, False)]),
    (16.68, [("nak", 16.04, False), ("kawal", 16.36, False)]),
    (18.02, [("lemak", 16.68, True), ("pada", 16.98, False), ("perut", 17.34, True)]),
    (18.82, [("cuba", 18.02, False), ("ini", 18.40, False)]),
    (19.44, [("Berminat", 18.82, False)]),
    (20.00, [("tekan", 19.44, False), ("beg", 19.54, True), ("kuning", 19.70, True)]),   # disebut "tekan link di bawah" -> beg kuning (owner)
]
HOOK = dict(end=6.18, y=100, kicker="singlet perut, bukan", title="biasa",
            options=[("Jaga badan", "01"), ("Badan tegak", "02")], select_at=[3.32, 4.38])
SECTIONS = [
    (6.18, 8.54, "kelebihan", "1 / 3", "bahagian perut"),
    (8.54, 11.94, "kelebihan", "2 / 3", "bergetah · cotton"),
    (11.94, 14.30, "kelebihan", "3 / 3", "2 warna"),
]
STICKERS = [
    (7.90, 8.52, "ada span ✓", 50, 260, 2.0),
    (8.90, 11.92, "lebih bergetah ✓", 50, 260, 2.0),
    (9.84, 11.92, "kain cotton ✓", 80, 340, -1.5),
    (11.26, 11.92, "elastik ✓", 110, 420, 1.5),
    (12.42, 14.28, "hitam ✓", 50, 260, 2.0),
    (13.34, 14.28, "putih ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = [  # gambar listing owner (asal penuh dalam singlet_perut_assets/asal/; carta saiz tak guna – fakta tak disebut)
    (0.82, 2.56, "singlet_perut_assets/singlet_hero.jpg", 690, 770, 280, 3.0),    # "singlet biasa-biasa" (logo + swatch warna dipotong)
    (4.38, 6.10, "singlet_perut_assets/badan_tegak.jpg", 690, 770, 280, -2.5),    # "nak badan lebih tegak"
    (6.50, 8.50, "singlet_perut_assets/perut.jpg", 560, 770, 440, 2.5),           # "bahagian perut dia ni"
    (10.84, 11.92, "singlet_perut_assets/elastik.jpg", 540, 770, 480, -2.5),      # "tengok, elastik"
]
BIG_WORDS = []
COVERS = [
    dict(at=26.3, name="Singlet Perut", points=["Jaga badan", "Bergetah", "Kain cotton"]),
    dict(at=11.0, name="Singlet Perut", points=["Badan tegak", "Elastik", "Hitam · Putih"]),
]
YELLOW = (255, 200, 40, 255)
CTA = dict(title="perut", title_at=14.30, title_y=840, card_at=14.60, card_y=1460,
           card_label="Singlet Perut", name="Singlet Perut", tags="jaga badan · bergetah · cotton",
           button="Tekan beg kuning ↓", button_color=YELLOW, button_text_color=(22, 22, 26, 255))
