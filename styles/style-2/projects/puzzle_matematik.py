# Puzzle matematik (Drive 1yXpldQ58FvYxLjW48DhyN8hCUMLSNK92)
# Bina: python3 -I styles/style-2/build.py work/v1/raw.mp4 styles/style-2/projects/puzzle_matematik.py work/v1/hf
# Cover: python3 -I tools/cover/make_cover.py <raw> 21.84 cover.png --style 2 --kicker "nombor · operasi asas" --title "Puzzle *matematik*" --pills "Nombor 0–9,Warna-warni" --y 735

REMOVE = [
    (0.00, 0.28),    # bunyi klik awal
    (1.46, 1.90),    # "aa" sebelum "sesuai"
    (5.38, 7.92),    # "aa" + "belajar sambil bermain" pertama (ulang) – simpan yang kedua
    (9.36, 9.78),    # "aa" sebelum "nombor asas"
]
SRC_END = 23.10
TAIL = 1.2
AUDIO_END = 22.50   # selepas "kuning" penuh

END = 19.12
# muka rendah masa mula (dagu ~740), naik lepas tu
CAPTION_YS = [(0, 800), (1.90, 770), (4.62, 655)]
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.18, [("Puzzle", 0.06, ""), ("matematik", 0.42, "box")]),
    (2.38, [("sesuai", 1.24, "serif"), ("bagi", 2.00, ""), ("ke", 2.28, "")]),
    (3.16, [("anak-anak", 2.38, "box"), ("yang", 2.94, "")]),
    (4.08, [("baru", 3.16, ""), ("nak", 3.44, ""), ("mengenal", 3.65, "")]),
    (4.66, [("nombor", 4.08, "serif"), ("itu.", 4.38, "")]),
    (6.02, [("Belajar", 4.72, ""), ("sambil", 5.12, ""), ("bermain.", 5.50, "serif")]),
    (6.82, [("Nombor", 6.08, ""), ("asas", 6.50, "box")]),
    (7.93, [("daripada", 6.82, ""), ("kosong", 7.35, "box")]),
    (8.84, [("sampai", 7.93, ""), ("sembilan,", 8.29, "box")]),
    (9.77, [("ada", 8.86, ""), ("tambah,", 9.04, "box"), ("tolak,", 9.37, "box")]),
    (10.94, [("darab,", 9.77, "box"), ("bahagi,", 10.26, "box")]),
    (11.82, [("sama dengan,", 10.98, "box")]),
    (12.88, [("berwarna-warni", 11.90, "serif")]),
    (13.66, [("macam", 12.88, ""), ("ni.", 13.24, "")]),
    (14.50, [("Anak", 13.78, "box"), ("belajar", 14.12, "")]),
    (15.38, [("sambil", 14.50, ""), ("bermain.", 14.82, "serif")]),
    (16.36, [("Berminat", 15.44, ""), ("dengan", 15.84, "")]),
    (17.08, [("puzzle", 16.38, ""), ("matematik", 16.70, "box")]),
    (17.74, [("dapatkan", 17.08, ""), ("di", 17.60, "")]),
    (19.12, [("beg kuning.", 17.74, "serif")]),
]
HOOK = dict(start=0.15, end=1.75, text="review **puzzle matematik**", x=300, y=930)

CARDS = [
    dict(kind="check", start=1.75, end=6.04, kicker="01 · SESUAI", title="Mengenal *nombor*",
         items=[("Anak-anak", 2.38), ("Baru nak mengenal nombor", 4.08), ("Belajar sambil bermain", 5.50)]),
    dict(kind="check", start=6.04, end=8.84, kicker="02 · NOMBOR", title="Nombor *asas*",
         items=[("Daripada kosong", 7.35), ("Sampai sembilan", 8.29)]),
    dict(kind="check", start=8.84, end=11.86, kicker="03 · OPERASI", title="Belajar *kira*",
         items=[("Tambah & tolak", 9.37), ("Darab & bahagi", 10.26), ("Sama dengan", 10.98)]),
    dict(kind="icon", start=11.86, end=13.70, kicker="04 · WARNA", title="Warna-*warni*", icon="star"),
    dict(kind="icon", start=13.70, end=15.40, kicker="ANAK BELAJAR", title="Sambil *bermain*", icon="heart"),
]
RAIL = dict(start=1.75, end=13.70, side="right",
            steps=[(1.75, "Sesuai"), (6.04, "Nombor"), (8.84, "Operasi"), (11.86, "Warna")])
CTA = dict(start=15.40, button_at=17.0, button="Tekan *beg kuning*",
           items=["Mengenal nombor 0–9", "Tambah, tolak, darab, bahagi", "Belajar sambil bermain"])
