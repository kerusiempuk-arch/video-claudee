# Gam pakaian – lekat lencana, nama & bendera (Drive 1zOSL2BvbwHxIpzjHyfgL74bIucNuHtgq)
REMOVE = [
    (0.0, 1.36),      # "aa" + bunyi pendek sebelum "musim-musim"
    (8.40, 8.925),    # "aa" melekat depan "lencana"
    (10.95, 12.86),   # "aa ni, gam dia, a" (ulangan) -> terus "gam ni sangat kuat"
    (15.72, 16.57),   # "okey, aa" melekat depan "lekat"
    (23.30, 23.69),   # "okey" sebelum "dia sangat kuat"
    (24.72, 25.785),  # "okey, aa" melekat depan "muncung"
    (26.95, 27.69),   # "okey, aku" bercantum -> terus "cuba buka"
    (28.64, 28.835),  # "aa" melekat depan "macam ni"
    (29.50, 30.03),   # "aa" melekat depan "dia macam jarum"
    (34.45, 34.80),   # "okey" sebelum "terus masuk"
]
SRC_END = 43.85
TAIL = 1.2
AUDIO_END = 43.35
BRIGHTEN = {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05}  # muka gelap, tiub gam putih
END = 33.77
CAPTION_Y = 1330      # duduk di meja, tiub dipegang paras dada -> kapsyen bawah produk
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.50, [("Musim-musim", 0.10, ""), ("baru-baru", 0.83, "")]),
    (2.66, [("buka", 1.51, ""), ("sekolah", 1.83, "box"), ("ni,", 2.45, "")]),
    (4.48, [("macam-macam", 2.68, "serif"), ("nak", 3.25, ""), ("lekat", 3.45, ""), ("kat baju.", 3.85, "")]),
    (5.38, [("Lekat", 4.51, ""), ("nama", 4.81, "box"), ("lah,", 5.15, "")]),
    (6.88, [("lencana", 5.43, "box"), ("sekolah", 6.06, ""), ("lah,", 6.60, "")]),
    (8.90, [("lencana", 6.93, ""), ("bendera", 7.31, "box"), ("Malaysia", 7.83, "box"), ("lah.", 8.43, "")]),
    (10.28, [("Gam ni", 8.95, ""), ("sangat", 9.38, ""), ("kuat.", 9.85, "box")]),
    (11.75, [("Dia", 10.30, ""), ("gam", 10.60, ""), ("untuk", 10.80, ""), ("pakaian.", 11.15, "serif")]),
    (13.15, [("Lekat", 11.80, ""), ("gam", 12.65, "")]),
    (14.80, [("untuk", 13.20, ""), ("bendera", 13.57, ""), ("Malaysia,", 14.05, "box")]),
    (16.28, [("gam", 14.84, ""), ("lencana", 15.10, ""), ("sekolah,", 15.60, "box")]),
    (17.14, [("lekat", 16.32, ""), ("kat", 16.67, ""), ("baju,", 16.85, "")]),
    (18.25, [("sangat", 17.18, ""), ("sesuai.", 17.55, "serif")]),
    (19.10, [("Dia", 18.28, ""), ("sangat", 18.44, ""), ("kuat.", 18.77, "box")]),
    (20.02, [("Muncung", 19.16, "box"), ("dia,", 19.62, "")]),
    (20.56, [("cuba", 20.10, ""), ("buka,", 20.30, "box")]),
    (21.55, [("tengok", 20.60, ""), ("macam ni.", 20.99, "")]),
    (22.50, [("Dia", 21.60, ""), ("macam", 21.82, ""), ("jarum,", 22.12, "box")]),
    (23.17, [("macam", 22.55, ""), ("tu,", 22.88, "")]),
    (24.08, [("kita", 23.22, ""), ("picit", 23.42, "box"), ("saja,", 23.72, "serif")]),
    (24.88, [("dia", 24.13, ""), ("akan", 24.22, ""), ("keluar.", 24.45, "")]),
    (25.58, [("Lepas", 24.92, ""), ("guna,", 25.22, "")]),
    (26.63, [("terus", 25.65, ""), ("masuk", 26.03, ""), ("jarum.", 26.29, "box")]),
    (27.82, [("Kita", 26.68, ""), ("ketatkan", 26.96, "box"), ("balik", 27.49, "")]),
    (29.00, [("supaya", 27.86, ""), ("bahagian", 28.27, ""), ("dalam", 28.68, "")]),
    (29.90, [("tak", 29.05, ""), ("membeku.", 29.33, "serif")]),
    (30.92, [("Berminat", 29.97, ""), ("dengan", 30.45, "")]),
    (32.15, [("gam", 30.97, ""), ("untuk", 31.22, ""), ("pakaian ni,", 31.50, "box")]),
    (33.77, [("dapatkan", 32.19, ""), ("di", 32.62, ""), ("beg kuning.", 32.76, "serif")]),
]
HOOK = dict(start=0.15, end=2.55, text="review **gam pakaian**", x=390, y=1000)  # dada, antara dua tiub

CARDS = [
    dict(kind="check", start=2.62, end=8.88, kicker="BUKA SEKOLAH", title="Nak *lekat* apa?",
         items=[("Nama", 4.81), ("Lencana sekolah", 5.43), ("Lencana bendera Malaysia", 7.31)]),
    dict(kind="check", start=8.92, end=11.76, kicker="01 · GAM", title="Sangat *kuat*",
         items=[("Gam sangat kuat", 9.85), ("Untuk pakaian", 11.15)]),
    dict(kind="check", start=11.80, end=19.10, kicker="02 · SESUAI", title="Lekat kat *baju*",
         items=[("Bendera Malaysia", 13.57), ("Lencana sekolah", 15.10), ("Sangat sesuai", 17.55)]),
    dict(kind="check", start=19.14, end=25.58, kicker="03 · CARA GUNA", title="Picit *saja*",
         items=[("Buka", 20.30), ("Muncung macam jarum", 22.12), ("Picit saja, gam keluar", 23.42)]),
    dict(kind="check", start=25.62, end=29.90, kicker="04 · LEPAS GUNA", title="Ketatkan *balik*",
         items=[("Terus masuk jarum", 26.03), ("Ketatkan balik", 26.96), ("Dalam tak membeku", 29.05)]),
]
RAIL = dict(start=2.62, end=29.90, side="right", hide=[(8.75, 12.00)],  # label kena muka
            steps=[(2.62, "Lekat"), (8.92, "Kuat"), (11.80, "Sesuai"), (19.14, "Guna"), (25.62, "Tutup")])
CTA = dict(start=29.93, button_at=31.00, button="Tekan *beg kuning*",
           items=["Gam untuk pakaian", "Sangat kuat", "Picit saja"])
