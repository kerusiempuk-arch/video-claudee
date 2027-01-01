# Baju microfiber biru (Drive 1JE1hI2hdkrWc06G2qdSXyn6docv-5lJm)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
# Cover: t=21.4, --style 2 --y 1300 --bright 0.1, 3 pil (muka, kolar + tag nampak)
REMOVE = [
    (0.00, 0.34),    # "aa" sebelum "barang"
    (1.95, 2.205),   # "aa" sebelum "tengah laku keras"
    (3.66, 3.94),    # "aa" melekat depan "ini"
    (12.30, 12.72),  # "aa" sebelum "tak ada masalah"
    (13.74, 14.545), # "okey, dia" -> terus "kain dia"
]
SRC_END = 25.75
TAIL = 1.2
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}  # purata YAVG ~119 tapi muka gelap

# --- overlay, masa ikut video SELEPAS dipotong
END = 21.90
CAPTION_Y = 545      # muka di kiri, baju dibentang: caption atas kolar baju, bawah dagu
CAPTION_YS = [(0, 545), (4.49, 590), (5.84, 740), (14.09, 655)]  # dagu turun bila orang pindah ke kanan
CAPTIONS = [
    (0.98, [("Barang", 0.02, ""), ("tengah", 0.41, ""), ("top", 0.77, "box")]),
    (1.61, [("sekarang", 0.98, ""), ("ni,", 1.35, "")]),
    (2.97, [("tengah", 1.63, ""), ("laku keras", 1.90, "serif"), ("sekarang ni.", 2.37, "")]),
    (4.49, [("Ini", 2.97, ""), ("baju", 3.20, ""), ("microfiber", 3.55, "box")]),
    (5.84, [("untuk", 4.49, ""), ("santai-santai,", 4.80, "serif")]),
    (6.98, [("untuk", 5.84, ""), ("lepak-lepak,", 6.10, "box")]),
    (7.66, [("untuk", 6.98, ""), ("jalan-jalan", 7.10, "box")]),
    (8.90, [("bersama", 7.66, ""), ("kawan-kawan.", 8.09, "")]),
    (9.83, [("Sangat", 8.90, ""), ("sesuai,", 9.38, "serif")]),
    (11.22, [("pakai", 9.83, ""), ("kat", 10.19, ""), ("rumah", 10.35, "box"), ("pun", 10.73, "")]),
    (12.22, [("tak ada", 11.33, ""), ("masalah.", 11.70, "serif")]),
    (13.05, [("Kain", 12.25, "box"), ("dia", 12.60, "")]),
    (14.09, [("sejuk", 13.08, "serif"), ("sahaja,", 13.56, "")]),
    (15.35, [("lembut,", 14.09, "box"), ("senang.", 14.64, "")]),
    (16.90, [("Sangat", 15.45, ""), ("selesa", 15.80, "serif"), ("dipakai,", 16.30, "")]),
    (17.68, [("harga", 16.93, "box"), ("memang", 17.47, "")]),
    (18.76, [("sangat", 17.68, ""), ("berbaloi.", 17.95, "serif")]),
    (19.83, [("Cepat-cepat", 18.78, ""), ("grab,", 19.40, "box")]),
    (21.90, [("sementara", 19.83, ""), ("stok", 20.32, ""), ("masih ada.", 20.62, "serif")]),
]
HOOK = dict(start=0.10, end=2.90, text="review **baju microfiber**", x=350, y=1250)
CARDS = [
    dict(kind="check", start=0.10, end=2.97, kicker="SEKARANG", title="Laku *keras*",
         items=[("Tengah top", 0.77), ("Tengah laku keras", 1.90)]),
    dict(kind="check", start=2.97, end=9.83, kicker="01 · SESUAI", title="Sangat *sesuai*",
         items=[("Santai-santai", 4.80), ("Lepak-lepak", 6.10), ("Jalan-jalan dengan kawan", 7.10)]),
    dict(kind="check", start=9.83, end=12.22, kicker="02 · KAT RUMAH", title="Pakai kat *rumah*",
         items=[("Pakai kat rumah", 10.35), ("Tak ada masalah", 11.33)]),
    dict(kind="check", start=12.22, end=15.35, kicker="03 · KAIN", title="Kain *sejuk*",
         items=[("Sejuk sahaja", 13.08), ("Lembut", 14.09), ("Senang", 14.64)]),
    dict(kind="icon", start=15.35, end=16.90, kicker="04 · SELESA", title="Sangat *selesa*", icon="heart"),
]
# rel mula 6.00 (lepas orang pindah ke kanan – sebelum tu garis kiri kena muka); langkah akhir label di kanan muka
RAIL = dict(start=6.00, end=16.90, label_x=[124, 124, 124, 600],
            steps=[(6.00, "Sesuai"), (9.83, "Rumah"), (12.22, "Kain"), (15.35, "Selesa")])
CTA = dict(start=16.90, button_at=18.80, button="Tekan *beg kuning*",
           items=["Harga sangat berbaloi", "Kain sejuk & lembut", "Sangat selesa dipakai"])
