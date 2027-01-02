# Toilet portable 2 (Drive 13LHfy45zugt8PS1gx8DNLWX2N2eEi6qO)
# Cover: make_cover.py raw.mp4 28.3 cover.png --style 2 --kicker "ada baldi · tempat tisu" --title "Portable *toilet*" --pills "Anti-slip,Tempat sandar" --y 1480
# Produk sama pernah: toilet_portable.py (Style 2), style-1 toilet.py / toilet_v2.py, style-3 potty.py / tandas.py, style-4 portable_toilet*.py
REMOVE = [
    (0.0, 0.72),
    (4.55, 5.20),    # "okey"
    (5.86, 6.50),    # kata tak jelas ("ke aa orang") → "untuk orang | yang susah nak bergerak"
    (9.28, 11.06),   # "okey … aa" sebelum "dia ada baldi"
    (16.80, 17.00),
    (19.22, 19.58),  # "okey"
    (23.60, 23.95),  # "okey" sebelum "dia anti-slip"
]
SRC_END = 30.08
AUDIO_END = 29.75    # bunyi lepas "beg kuning"
TAIL = 1.2
BRIGHTEN = None      # rakaman dah terang (YAVG ~140)

# --- overlay, masa ikut video SELEPAS dipotong
END = 25.11
CAPTION_Y = 655
CAPTION_YS = [(0, 740), (1.38, 655), (2.42, 930), (3.08, 1200), (3.83, 810), (4.49, 655), (6.22, 800), (7.24, 880),
              (9.10, 1325), (11.84, 600), (12.98, 690), (19.22, 540), (20.08, 640)]   # berdiri / duduk / bongkok / close-up baldi
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.38, [("Portable", 0.14, ""), ("toilet,", 0.84, "serif")]),
    (2.42, [("cara", 1.40, ""), ("nak", 1.64, ""), ("guna,", 1.78, "")]),
    (3.08, [("duduk", 2.46, "box"), ("sahaja", 2.74, "")]),
    (3.83, [("kat", 3.10, ""), ("atas", 3.28, ""), ("ni.", 3.58, "")]),
    (4.49, [("Untuk", 3.94, ""), ("orang-orang", 4.16, "")]),
    (5.16, [("yang", 4.62, ""), ("susah", 4.86, "box")]),
    (6.22, [("nak", 5.16, ""), ("bergerak", 5.34, "serif"), ("tu,", 5.78, "")]),
    (7.24, [("sangat", 6.22, ""), ("membantu.", 6.50, "serif")]),
    (8.10, [("Dia", 7.38, ""), ("ada", 7.58, ""), ("baldi", 7.74, "box")]),
    (9.10, [("kat", 8.16, ""), ("dalam", 8.34, ""), ("ni.", 8.66, "")]),
    (10.06, [("Nak", 9.12, ""), ("guna,", 9.32, ""), ("boleh.", 9.58, "serif")]),
    (11.10, [("Tak", 10.10, ""), ("nak", 10.24, ""), ("guna,", 10.42, ""), ("boleh.", 10.68, "serif")]),
    (11.84, [("Kalau", 11.10, ""), ("nak", 11.34, ""), ("guna,", 11.48, "")]),
    (12.98, [("sarung", 11.92, "box"), ("plastik", 12.20, "box"), ("dulu,", 12.68, "")]),
    (14.00, [("supaya", 13.08, ""), ("senang", 13.54, "serif"), ("nak", 13.84, "")]),
    (15.20, [("cuci", 14.00, "box"), ("kotoran.", 14.30, "")]),
    (16.20, [("Kalau", 15.34, ""), ("tak", 15.60, ""), ("nak", 15.72, ""), ("guna,", 15.86, "")]),
    (16.94, [("kita", 16.24, ""), ("boleh", 16.42, ""), ("letak", 16.66, "")]),
    (18.00, [("kat atas", 16.94, ""), ("lubang", 17.20, "box"), ("jamban,", 17.52, "box")]),
    (19.22, [("dan", 18.00, ""), ("terus", 18.14, ""), ("boleh", 18.36, ""), ("guna.", 18.62, "serif")]),
    (20.08, [("Dia", 19.24, ""), ("anti-slip.", 19.44, "serif")]),
    (21.14, [("Ada", 20.26, ""), ("tempat", 20.48, ""), ("tisu,", 20.78, "box")]),
    (22.05, [("tempat", 21.14, ""), ("letak", 21.34, ""), ("tangan,", 21.58, "box")]),
    (23.14, [("ada", 22.10, ""), ("tempat", 22.28, ""), ("sandar.", 22.56, "box")]),
    (23.98, [("Berminat,", 23.14, ""), ("dapatkan", 23.58, "")]),
    (25.11, [("di", 23.98, ""), ("beg kuning.", 24.12, "serif")]),
]

HOOK = dict(start=0.15, end=2.35, text="review **portable toilet**", x=250, y=1400)

CARDS = [
    dict(kind="check", start=1.38, end=3.83, kicker="01 · CARA GUNA", title="Cara nak *guna*",
         items=[("Duduk sahaja", 2.46), ("Kat atas ni", 3.10)]),
    dict(kind="check", start=3.83, end=7.24, kicker="02 · SESUAI", title="Untuk *siapa*",
         items=[("Susah nak bergerak", 4.86), ("Sangat membantu", 6.22)]),
    dict(kind="check", start=7.24, end=12.98, kicker="03 · BALDI", title="Ada *baldi*",
         items=[("Nak guna, boleh", 9.58), ("Tak nak guna, boleh", 10.68), ("Sarung plastik dulu", 11.92)]),
    dict(kind="icon", start=12.98, end=15.20, kicker="04 · CUCI", title="Senang *cuci*", icon="star"),
    dict(kind="check", start=15.20, end=19.22, kicker="05 · TANPA BALDI", title="Terus *boleh guna*",
         items=[("Letak atas lubang jamban", 17.20), ("Terus boleh guna", 18.36)]),
    dict(kind="check", start=19.22, end=22.05, kicker="06 · SIAP ADA", title="Siap *ada*",
         items=[("Anti-slip", 19.44), ("Tempat tisu", 20.78), ("Tempat letak tangan", 21.58)]),
]
RAIL = dict(start=1.38, end=22.05, steps=[(1.38, "Cara guna"), (3.83, "Sesuai"), (7.24, "Baldi"),
                                          (12.98, "Cuci"), (15.20, "Tanpa baldi"), (19.22, "Siap ada")])
# mula CTA pada "ada tempat sandar" (video habis terus selepas "beg kuning") supaya tiap baris >= 2 s
CTA = dict(start=22.05, button_at=22.85, button="Tekan *beg kuning*",
           items=["Dengan atau tanpa baldi", "Anti-slip", "Ada tempat sandar"])
