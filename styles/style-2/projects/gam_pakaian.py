# Gam pakaian – lekat lencana, nama & bendera (Drive 1zOSL2BvbwHxIpzjHyfgL74bIucNuHtgq)
REMOVE = [
    (0.0, 1.36),      # "aa" + bunyi pendek sebelum "musim-musim"
    (3.95, 4.205),    # "aa" melekat depan "macam-macam"
    (8.40, 8.945),    # "aa" melekat depan "lencana"
    (10.95, 12.93),   # "aa ni, gam dia, a" (ulangan) -> terus "gam ni sangat kuat"
    (15.72, 16.59),   # "okey, aa" melekat depan "lekat"
    (23.30, 23.69),   # "okey" sebelum "dia sangat kuat"
    (24.72, 25.785),  # "okey, aa" melekat depan "muncung"
    (26.95, 27.69),   # "okey, aku" bercantum -> terus "cuba buka"
    (28.64, 28.835),  # "aa" melekat depan "macam ni"
    (29.50, 30.05),   # "aa" melekat depan "dia macam jarum"
    (34.45, 34.80),   # "okey" sebelum "terus masuk"
]
SRC_END = 43.85
TAIL = 1.2
AUDIO_END = 43.35
BRIGHTEN = {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05}  # muka gelap, tiub gam putih
END = 33.40
CAPTION_Y = 1330      # duduk di meja, tiub dipegang paras dada -> kapsyen bawah produk
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.50, [("Musim-musim", 0.10, ""), ("baru-baru", 0.83, "")]),
    (2.46, [("buka", 1.51, ""), ("sekolah", 1.83, "box"), ("ni,", 2.25, "")]),
    (4.25, [("macam-macam", 2.51, "serif"), ("nak", 3.02, ""), ("lekat", 3.22, ""), ("kat baju.", 3.62, "")]),
    (5.14, [("Lekat", 4.27, ""), ("nama", 4.57, "box"), ("lah,", 4.92, "")]),
    (6.64, [("lencana", 5.19, "box"), ("sekolah", 5.82, ""), ("lah,", 6.36, "")]),
    (8.65, [("lencana", 6.67, ""), ("bendera", 7.05, "box"), ("Malaysia", 7.57, "box"), ("lah.", 8.18, "")]),
    (9.95, [("Gam ni", 8.62, ""), ("sangat", 9.06, ""), ("kuat.", 9.53, "box")]),
    (11.41, [("Dia", 9.98, ""), ("gam", 10.28, ""), ("untuk", 10.48, ""), ("pakaian.", 10.83, "serif")]),
    (12.81, [("Lekat", 11.46, ""), ("gam", 12.31, "")]),
    (14.46, [("untuk", 12.85, ""), ("bendera", 13.23, ""), ("Malaysia,", 13.71, "box")]),
    (15.94, [("gam", 14.50, ""), ("lencana", 14.76, ""), ("sekolah,", 15.26, "box")]),
    (16.80, [("lekat", 15.98, ""), ("kat", 16.33, ""), ("baju,", 16.51, "")]),
    (17.91, [("sangat", 16.84, ""), ("sesuai.", 17.21, "serif")]),
    (18.76, [("Dia", 17.94, ""), ("sangat", 18.10, ""), ("kuat.", 18.43, "box")]),
    (19.68, [("Muncung", 18.82, "box"), ("dia,", 19.28, "")]),
    (20.21, [("cuba", 19.76, ""), ("buka,", 19.96, "box")]),
    (21.19, [("tengok", 20.26, ""), ("macam ni.", 20.64, "")]),
    (22.14, [("Dia", 21.24, ""), ("macam", 21.46, ""), ("jarum,", 21.76, "box")]),
    (22.81, [("macam", 22.19, ""), ("tu,", 22.51, "")]),
    (23.71, [("kita", 22.85, ""), ("picit", 23.06, "box"), ("saja,", 23.35, "serif")]),
    (24.51, [("dia", 23.76, ""), ("akan", 23.85, ""), ("keluar.", 24.08, "")]),
    (25.21, [("Lepas", 24.56, ""), ("guna,", 24.85, "")]),
    (26.26, [("terus", 25.28, ""), ("masuk", 25.67, ""), ("jarum.", 25.92, "box")]),
    (27.46, [("Kita", 26.32, ""), ("ketatkan", 26.60, "box"), ("balik", 27.12, "")]),
    (28.64, [("supaya", 27.49, ""), ("bahagian", 27.91, ""), ("dalam", 28.32, "")]),
    (29.53, [("tak", 28.69, ""), ("membeku.", 28.96, "serif")]),
    (30.56, [("Berminat", 29.60, ""), ("dengan", 30.08, "")]),
    (31.78, [("gam", 30.60, ""), ("untuk", 30.85, ""), ("pakaian ni,", 31.14, "box")]),
    (33.40, [("dapatkan", 31.82, ""), ("di", 32.25, ""), ("beg kuning.", 32.39, "serif")]),
]
HOOK = dict(start=0.15, end=2.36, text="review **gam pakaian**", x=390, y=1000)  # dada, antara dua tiub

CARDS = [
    dict(kind="check", start=2.39, end=8.57, kicker="BUKA SEKOLAH", title="Nak *lekat* apa?",
         items=[("Nama", 4.57), ("Lencana sekolah", 5.19), ("Lencana bendera Malaysia", 7.05)]),
    dict(kind="check", start=8.60, end=11.42, kicker="01 · GAM", title="Sangat *kuat*",
         items=[("Gam sangat kuat", 9.53), ("Untuk pakaian", 10.83)]),
    dict(kind="check", start=11.46, end=18.76, kicker="02 · SESUAI", title="Lekat kat *baju*",
         items=[("Bendera Malaysia", 13.23), ("Lencana sekolah", 14.76), ("Sangat sesuai", 17.21)]),
    dict(kind="check", start=18.80, end=25.21, kicker="03 · CARA GUNA", title="Picit *saja*",
         items=[("Buka", 19.96), ("Muncung macam jarum", 21.76), ("Picit saja, gam keluar", 23.06)]),
    dict(kind="check", start=25.26, end=29.53, kicker="04 · LEPAS GUNA", title="Ketatkan *balik*",
         items=[("Terus masuk jarum", 25.67), ("Ketatkan balik", 26.60), ("Dalam tak membeku", 28.69)]),
]
RAIL = dict(start=2.39, end=29.53, side="right", hide=[(8.50, 11.66)],  # label kena muka
            steps=[(2.39, "Lekat"), (8.60, "Kuat"), (11.46, "Sesuai"), (18.80, "Guna"), (25.26, "Tutup")])
CTA = dict(start=29.57, button_at=30.64, button="Tekan *beg kuning*",
           items=["Gam untuk pakaian", "Sangat kuat", "Picit saja"])
# Cover: python3 -I tools/cover/make_cover.py work/gam_pakaian/raw.mp4 9.52 work/gam_pakaian/cover.png --style 2 --kicker "Lencana · Nama · Bendera" \
#   --title "Gam *pakaian*" --pills "Sangat kuat,Untuk pakaian,Picit saja" --y 1370
