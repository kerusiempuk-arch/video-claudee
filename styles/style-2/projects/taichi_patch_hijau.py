# Tai Chi Wellness Patch, baju hijau dalam rumah (Drive 1k9ywqAdIn9Ft712R_ev7x4y-qVafpCcK)
# Produk sama pernah diedit: styles/style-2/projects/taichi_patch_padang.py, taichi_patch_5pack.py (dan style 1 & 4; video lain)
REMOVE = [
    (0.0, 1.52),      # "haa, ini pelekat" (ulangan pertama) -> mula "ini pelekat herba"
    (4.80, 6.18),     # "yang lelaki" (ulangan pertama) -> kekal "yang kaum lelaki"
    (10.70, 10.97),   # "aa" sebelum "buat kerja"
    (14.30, 14.95),   # "aa" sebelum "rasa"
    (16.80, 16.98),   # "aa" sebelum "ini kita"
    (22.84, 23.58),   # "kita boleh" (ulangan pertama)
    (25.50, 26.61),   # "okey, aa" sebelum "bau"
    (27.50, 27.95),   # bunyi hidu
    (29.75, 30.20),   # "okey" sebelum "berminat"
]
SRC_END = 34.40
TAIL = 1.2
AUDIO_END = 33.92     # klik kecil di 33.94, "kuning" habis 33.84
END = 25.77
CAPTION_Y = 720
CAPTION_YS = [(0, 850), (1.28, 720), (3.30, 790), (4.40, 720), (13.50, 790), (14.45, 720), (19.86, 775)]  # ikut dagu, kamera naik turun
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.28, [("Ini", 0.04, ""), ("pelekat", 0.32, ""), ("herba,", 0.75, "serif")]),
    (3.30, [("Tai Chi", 1.30, ""), ("Wellness", 1.93, ""), ("Patch,", 2.86, "box")]),
    (4.40, [("yang", 3.34, ""), ("kaum", 3.60, ""), ("lelaki", 3.85, "box")]),
    (5.80, [("yang dah", 4.43, ""), ("rasa", 4.82, ""), ("lemah badan,", 5.05, "box")]),
    (6.82, [("lesu-lesu", 5.84, "serif"), ("tu,", 6.45, "")]),
    (7.82, [("sangat", 6.86, ""), ("sesuai.", 7.34, "box")]),
    (8.90, [("Buat", 7.86, ""), ("kerja", 8.03, ""), ("berat,", 8.36, "box")]),
    (10.22, [("memandu", 8.93, ""), ("jauh-jauh,", 9.50, "box")]),
    (11.74, [("rasa", 10.25, ""), ("badan", 10.66, ""), ("lemah.", 11.37, "serif")]),
    (12.52, [("Ini", 11.78, ""), ("kita", 12.03, ""), ("tampal", 12.24, "box")]),
    (13.50, [("belah", 12.54, ""), ("belakang,", 12.85, "box")]),
    (14.45, [("sebelum", 13.54, ""), ("tidur,", 13.95, "box")]),
    (15.10, [("bangun", 14.47, ""), ("tidur,", 14.78, "serif")]),
    (16.05, [("baru", 15.12, ""), ("kita", 15.28, ""), ("buka.", 15.45, "box")]),
    (17.05, [("Setiap", 16.08, ""), ("patch", 16.56, "box"), ("ni,", 16.78, "")]),
    (17.98, [("kita", 17.08, ""), ("boleh", 17.23, ""), ("guna", 17.55, "")]),
    (18.98, [("berulang kali.", 18.00, "box")]),
    (19.86, [("Bau", 19.02, ""), ("dia", 19.22, ""), ("apa?", 19.45, "")]),
    (20.95, [("Macam", 19.89, ""), ("bau", 20.25, ""), ("herba,", 20.50, "serif")]),
    (21.65, [("macam", 20.98, ""), ("tu.", 21.40, "")]),
    (22.66, [("Berminat", 21.70, "box"), ("dengan", 22.15, "")]),
    (24.38, [("Tai Chi", 22.70, ""), ("Wellness", 23.05, ""), ("Patch", 23.80, "box"), ("ni,", 24.00, "")]),
    (25.77, [("dapatkan", 24.42, ""), ("di", 24.78, ""), ("beg kuning.", 24.88, "serif")]),
]
HOOK = dict(start=0.15, end=3.28, text="review **Tai Chi patch**", x=350, y=1430)

CARDS = [
    dict(kind="check", start=3.34, end=7.82, kicker="01 · LELAKI", title="Rasa *lemah*?",
         items=[("Kaum lelaki", 3.85), ("Rasa lemah badan", 5.05), ("Lesu-lesu", 5.84)]),
    dict(kind="check", start=7.82, end=11.76, kicker="02 · SESUAI", title="Kerja *berat*?",
         items=[("Buat kerja berat", 8.36), ("Memandu jauh-jauh", 9.50), ("Rasa badan lemah", 11.37)]),
    dict(kind="check", start=11.76, end=16.03, kicker="03 · CARA GUNA", title="Sebelum *tidur*",
         items=[("Tampal belah belakang", 12.85), ("Sebelum tidur", 13.95), ("Bangun tidur, baru buka", 15.45)]),
    dict(kind="check", start=16.03, end=18.98, kicker="04 · JIMAT", title="Guna *berulang kali*",
         items=[("Setiap patch", 16.56), ("Guna berulang kali", 18.00)]),
    dict(kind="icon", start=18.98, end=21.45, kicker="05 · HERBA", title="Macam bau *herba*", icon="star"),
]
RAIL = dict(start=3.34, end=21.45,
            steps=[(3.34, "Lelaki"), (7.82, "Sesuai"), (11.76, "Cara guna"), (16.03, "Jimat"), (18.98, "Herba")],
            label_x=[124, 124, 740, 124, 124], hide=[(10.7, 11.76), (15.0, 16.03)])  # muka lalu di kiri
CTA = dict(start=21.45, button_at=23.57, button="Tekan *beg kuning*",
           items=["Pelekat herba", "Tampal sebelum tidur", "Guna berulang kali"])
# Cover: python3 -I tools/cover/make_cover.py work/new/raw.mp4 12.0 work/new/cover.png --style 2 \
#   --kicker "pelekat herba" --title "Tai Chi *Wellness Patch*" --pills "Tampal sebelum tidur,Guna berulang kali" --y 1390
