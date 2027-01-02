# Stokin murah – anak sekolah, jalan-jalan, kerja (Drive 1FbNRyFGXm5lS8W92H_UauASEb9Mwtmib)
REMOVE = [
    (0.00, 1.03),     # jalan masuk, belum bercakap
    (3.20, 3.53),     # "haa" panjang melekat depan "harga"
    (5.35, 5.69),     # "aa" melekat depan "berbanding"
    (9.62, 10.54),    # "aa" + bunyi latar sebelum "stokin"
    (17.67, 17.88),   # bunyi latar sebelum "berminat"
]
SRC_END = 22.05
TAIL = 1.2
BRIGHTEN = {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05}  # muka gelap (bayang pokok), stokin putih
END = 19.00
CAPTION_Y = 680       # berdiri, kamera naik turun -> dada, bawah dagu (stokin di kiri kanan, dada kosong)
CAPTION_YS = [(0, 540), (3.12, 600), (3.99, 700), (5.35, 870), (6.58, 800), (7.10, 650), (8.76, 635), (10.10, 680), (13.74, 635)]
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.07, [("Saya", 0.07, ""), ("nak", 0.47, ""), ("jual,", 0.63, "box")]),
    (2.13, [("ke nak", 1.09, ""), ("bagi", 1.23, ""), ("sedekah ni?", 1.44, "serif")]),
    (2.82, [("Harga", 2.17, "box"), ("memang", 2.36, "")]),
    (3.97, [("tak", 2.84, ""), ("masuk", 3.12, ""), ("akal.", 3.44, "serif")]),
    (5.31, [("Berbanding", 3.99, ""), ("kalau", 4.55, ""), ("nak", 4.76, ""), ("basuh,", 4.88, "box")]),
    (6.54, [("kos", 5.35, ""), ("lagi", 5.76, ""), ("tinggi", 6.08, "serif")]),
    (7.08, [("berbanding", 6.58, "")]),
    (7.90, [("beli", 7.10, "box"), ("yang", 7.35, ""), ("baru.", 7.46, "box")]),
    (8.74, [("Stokin", 7.94, "box"), ("ni", 8.38, ""), ("bagi", 8.48, "")]),
    (10.10, [("ke anak", 8.76, ""), ("sekolah", 9.05, "box"), ("boleh,", 9.54, "")]),
    (11.96, [("nak pakai", 10.14, ""), ("jalan-jalan", 10.80, "box"), ("boleh,", 11.50, "")]),
    (13.70, [("buat pergi", 12.00, ""), ("kerja", 12.70, "box"), ("pun boleh.", 13.12, "")]),
    (15.08, [("Ada", 13.76, ""), ("pelbagai", 14.08, ""), ("warna.", 14.40, "serif")]),
    (16.10, [("Berminat", 15.15, ""), ("dengan", 15.62, "")]),
    (17.66, [("stokin", 16.15, "box"), ("murah ni,", 17.23, "")]),
    (19.00, [("dapatkan", 17.69, ""), ("di", 18.23, ""), ("beg kuning.", 18.33, "serif")]),
]
HOOK = dict(start=0.15, end=2.13, text="review **stokin murah**", x=410, y=1230)  # atas seluar, bawah stokin

CARDS = [
    dict(kind="icon", start=2.17, end=3.97, kicker="01 · HARGA", title="Tak *masuk akal*", icon="tag"),
    dict(kind="vs", start=3.99, end=7.92, kicker="02 · KOS LAGI TINGGI", old="Nak basuh", new="Beli baru", new_at=7.10),
    dict(kind="check", start=7.94, end=13.70, kicker="03 · SESUAI", title="Semua *boleh*",
         items=[("Anak sekolah", 9.05), ("Jalan-jalan", 10.80), ("Pergi kerja", 12.70)]),
]
IMAGES = [  # gambar listing owner
    dict(src="assets/products/stokin/crop/hitam_pakai.jpg", start=8.74, end=10.10),  # "ke anak sekolah"
    dict(src="assets/products/stokin/crop/warna.jpg", start=13.74, end=15.10),       # "ada pelbagai warna"
]
RAIL = dict(side="right", start=2.17, end=13.70, steps=[(2.17, "Harga"), (3.99, "Kos"), (7.94, "Sesuai")])
CTA = dict(start=15.10, button_at=16.15, button="Tekan *beg kuning*",
           items=["Harga tak masuk akal", "Sekolah, jalan, kerja", "Pelbagai warna"])
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 13.3 work/v1/cover_stokin.png --style 2 --kicker "Sekolah · Jalan-jalan · Kerja" --title "Stokin *murah*" --pills "Harga tak masuk akal,Pelbagai warna" --y 1420 --bright 0.06
