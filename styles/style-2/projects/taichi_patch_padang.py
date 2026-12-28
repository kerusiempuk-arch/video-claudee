# Tai Chi Wellness Patch, padang hijau (Drive 1SFmyNVMVvqVefyMvVafir5LIh7rbLeTF)
# Produk sama pernah diedit: styles/style-2/projects/taichi_patch_5pack.py, styles/style-1/projects/taichi_patch.py, styles/style-4/projects/taichi_patch.py & taichi_patch_kebun.py (video lain)
REMOVE = [
    (0.0, 0.55),      # senyap sebelum "Tai Chi"
    (2.20, 2.70),     # "aa" selepas "Patch"
    (4.96, 6.22),     # "okey, aa" sebelum "aku"
    (6.90, 8.45),     # "okey" sebelum "lima patch"
    (10.93, 12.90),   # "okey, okey" sebelum "bau"
    (14.66, 15.09),   # "okey" sebelum "cara"
    (24.55, 25.17),   # "okey" sebelum "sebelum tidur"
    (31.50, 32.00),   # "okey" selepas "banyak kali"
    (32.80, 33.98),   # senyap + bunyi kecil
    (37.92, 38.24),   # "okey" sebelum "terutama"
    (40.08, 40.74),   # "aa" sebelum "mana"
]
SRC_END = 46.70
TAIL = 1.2
AUDIO_END = 46.40     # bunyi kecil di 46.76
END = 36.57
CAPTION_Y = 655
CAPTION_YS = [(0, 655), (3.95, 715), (7.05, 655), (14.48, 890), (17.10, 800), (18.10, 655)]  # muka turun masa tunjuk pinggang
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (0.46, [("Tai Chi", 0.05, "")]),
    (1.68, [("Wellness", 0.50, ""), ("Patch,", 1.18, "box")]),
    (2.62, [("satu", 1.72, ""), ("pack", 2.08, "box"), ("ni", 2.32, "")]),
    (3.92, [("ada", 2.65, ""), ("lima patch", 2.90, "box"), ("semua.", 3.50, "")]),
    (4.55, [("Aku", 3.95, ""), ("buka,", 4.25, "serif")]),
    (5.44, [("lima", 4.60, ""), ("patch,", 5.02, "box")]),
    (7.05, [("dia", 5.48, ""), ("pelekat", 5.80, ""), ("herba.", 6.40, "serif")]),
    (8.75, [("Bau pun,", 7.10, ""), ("bau", 8.02, ""), ("herba.", 8.28, "serif")]),
    (10.35, [("Cara", 8.80, ""), ("nak", 9.15, ""), ("guna", 9.45, "box"), ("dia,", 9.75, "")]),
    (11.75, [("kita ambil", 10.40, ""), ("satu", 10.90, ""), ("patch", 11.20, "box"), ("ni,", 11.50, "")]),
    (12.52, [("kita", 11.78, ""), ("buka", 12.05, "box"), ("ni,", 12.32, "")]),
    (13.45, [("pelekat", 12.56, "serif"), ("dia ni,", 12.97, "")]),
    (14.48, [("kita", 13.50, ""), ("tampal", 13.85, "box"), ("kat", 14.30, "")]),
    (15.65, [("bahagian", 14.54, ""), ("belakang,", 15.05, "box")]),
    (16.80, [("kita", 15.68, ""), ("kat", 15.98, ""), ("pinggang.", 16.22, "box")]),
    (18.10, [("Ataupun", 16.84, ""), ("bahagian", 17.20, ""), ("depan,", 17.62, "serif")]),
    (19.10, [("sebelum", 18.15, ""), ("tidur,", 18.60, "box")]),
    (20.00, [("selepas", 19.14, ""), ("tidur,", 19.54, "serif")]),
    (21.40, [("baru", 20.04, ""), ("kita", 20.30, ""), ("tanggalkan.", 20.56, "box")]),
    (22.25, [("Satu", 21.45, ""), ("patch", 21.72, "box"), ("ni", 22.00, "")]),
    (24.05, [("kita boleh", 22.28, ""), ("guna", 22.78, ""), ("banyak kali,", 23.08, "box")]),
    (25.35, [("membantu", 24.10, ""), ("melegakan", 24.75, "serif")]),
    (26.50, [("lenguh-lenguh", 25.40, "box"), ("badan,", 26.12, "")]),
    (27.40, [("sakit-sakit,", 26.54, "box"), ("untuk", 27.18, "")]),
    (28.75, [("lemah", 27.50, ""), ("tenaga.", 27.98, "serif")]),
    (29.72, [("Terutama", 28.80, ""), ("sekali,", 29.28, "")]),
    (30.60, [("kaum", 29.76, ""), ("lelaki,", 30.05, "box")]),
    (31.24, [("mana yang", 30.64, ""), ("dah", 31.02, "")]),
    (31.98, [("rasa", 31.26, ""), ("lemah", 31.44, "serif"), ("tu,", 31.75, "")]),
    (33.27, [("boleh", 32.02, ""), ("cuba", 32.35, "box"), ("benda ni.", 32.58, "")]),
    (34.40, [("Harga", 33.30, ""), ("sangat", 33.60, ""), ("murah.", 33.98, "box")]),
    (34.96, [("Berminat,", 34.44, "")]),
    (36.57, [("dapatkan", 35.00, ""), ("di", 35.42, ""), ("beg kuning.", 35.62, "serif")]),
]
HOOK = dict(start=0.15, end=1.72, text="review **Tai Chi patch**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.72, end=3.94, kicker="DAPAT 1 PACK", title="5 patch *satu pack*",
         items=[("Satu pack", 2.08), ("5 patch semua", 2.95)]),
    dict(kind="check", start=3.94, end=8.78, kicker="01 · HERBA", title="Pelekat *herba*",
         items=[("Pelekat herba", 6.40), ("Bau pun herba", 8.28)]),
    dict(kind="check", start=8.78, end=13.48, kicker="02 · CARA GUNA", title="Buka *pelekat*",
         items=[("Ambil satu patch", 10.95), ("Buka pelekat dia", 12.56)]),
    dict(kind="check", start=13.48, end=18.12, kicker="03 · TAMPAL", title="Tampal *di mana*",
         items=[("Bahagian belakang", 15.05), ("Kat pinggang", 16.22), ("Bahagian depan", 17.62)]),
    dict(kind="check", start=18.12, end=21.42, kicker="04 · WAKTU", title="Sebelum *tidur*",
         items=[("Tampal sebelum tidur", 18.60), ("Selepas tidur, tanggalkan", 20.56)]),
    dict(kind="check", start=21.42, end=24.07, kicker="05 · JIMAT", title="Guna *banyak kali*",
         items=[("Satu patch", 21.72), ("Guna banyak kali", 23.08)]),
    dict(kind="check", start=24.07, end=28.78, kicker="06 · SESUAI", title="Badan *lenguh*?",
         items=[("Lenguh-lenguh badan", 25.40), ("Sakit-sakit", 26.54), ("Lemah tenaga", 27.98)]),
    dict(kind="check", start=28.78, end=32.00, kicker="07 · LELAKI", title="Rasa *lemah*?",
         items=[("Terutama kaum lelaki", 30.05), ("Yang dah rasa lemah", 31.44)]),
]
RAIL = dict(start=3.94, end=32.00,
            steps=[(3.94, "Herba"), (8.78, "Cara guna"), (13.48, "Tampal"), (18.12, "Waktu"),
                   (21.42, "Jimat"), (24.07, "Sesuai"), (28.78, "Lelaki")])
CTA = dict(start=32.00, button_at=34.35, button="Tekan *beg kuning*",
           items=["1 pack ada 5 patch", "Tampal sebelum tidur", "Guna banyak kali", "Harga sangat murah"])
# Cover: python3 -I tools/cover/make_cover.py work/taichi_patch3/raw.mp4 3.0 work/taichi_patch3/cover.png --style 2 \
#   --kicker "1 pack · 5 patch" --title "Tai Chi *Wellness Patch*" --pills "Tampal sebelum tidur,Guna banyak kali" --y 560
