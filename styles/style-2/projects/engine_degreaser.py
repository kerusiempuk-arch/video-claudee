# Engine degreaser "2EV Detailing" (Drive 1_T5RzlEX4DCZ5-TsfOzBBGy9ltAA3ZbQ)
REMOVE = [
    (2.80, 3.15),   # "aa"
    (6.20, 9.53),   # "okay, tengok kereta ku. Dekat lah, aa. Okay" (ulangan pertama)
    (10.42, 15.83), # "aa dah kelodak. Ada bahagian bawah tu. Tu ni abang tunjuk. aa lah mega aa" (ulangan)
    (17.55, 25.24), # "jadinya…" + bunyi latar / tak jelas
    (28.00, 28.22), # "okay"
    (33.30, 33.98), # "okay"
    (35.62, 40.62), # "okay aa, tengok sini aku… dekat… aku tak mau" (tak jelas)
    (42.95, 48.87), # "kita tengok" (ulang "tengok") + "…jadi bayar" (tak jelas) + "aa"
    (52.99, 54.18), # "okay aa"
    (58.09, 60.13), # "aduh"
    (64.05, 68.99), # "okay?" + jeda
]
SRC_END = 72.85
TAIL = 1.2
AUDIO_END = 72.23
# Plat kereta di tepi bawah (29.4–32 s ASAL) dikaburkan dulu → RAW = work/<nama>/raw_blur.mp4 (ffmpeg boxblur 220,1790 260×130)

# --- overlay, masa ikut video SELEPAS dipotong
END = 35.45
CAPTION_Y = 655

CAPTIONS = [
    (1.33, [("Masalah", 0.05, ""), ("enjin", 0.49, "box"), ("kereta", 0.91, "")]),
    (2.94, [("berminyak,", 1.33, ""), ("kotor,", 2.39, "serif")]),
    (4.11, [("kelodak", 2.94, "box"), ("sangat", 3.43, ""), ("tu.", 3.89, "")]),
    (5.00, [("Nak", 4.11, ""), ("cuci", 4.28, ""), ("dia", 4.49, ""), ("senang", 4.65, "serif")]),
    (6.00, [("saja", 5.00, ""), ("pakai", 5.36, ""), ("ni.", 5.76, "")]),
    (6.93, [("Tengok", 6.00, ""), ("kereta", 6.33, "box"), ("aku", 6.58, ""), ("ni,", 6.68, "")]),
    (7.85, [("tengok", 6.93, ""), ("bahagian", 7.20, ""), ("bawah", 7.50, ""), ("tu", 7.75, "")]),
    (8.61, [("dah", 7.85, ""), ("kelodak", 8.00, "box"), ("dah.", 8.40, "")]),
    (9.35, [("Aku", 8.61, ""), ("nak", 8.81, ""), ("cuci,", 9.05, ""), ("nak", 9.19, "")]),
    (10.04, [("pakai", 9.35, ""), ("ni,", 9.72, "")]),
    (11.38, [("engine", 10.04, "box"), ("degreaser.", 10.48, "serif")]),
    (12.15, [("Caranya", 11.38, ""), ("dia", 11.75, "")]),
    (13.00, [("senang", 12.15, "serif"), ("saja.", 12.59, "")]),
    (13.84, [("Beli", 13.00, ""), ("ni,", 13.26, ""), ("dia", 13.48, ""), ("dah", 13.66, "")]),
    (14.62, [("bagi", 13.84, ""), ("dah", 14.08, ""), ("sekali", 14.26, "")]),
    (15.58, [("dengan", 14.62, ""), ("berus", 15.09, "box"), ("dia.", 15.40, "")]),
    (16.42, [("Ada", 15.58, ""), ("yang", 15.84, ""), ("spray,", 16.00, "box")]),
    (17.46, [("ada", 16.42, ""), ("yang", 16.60, ""), ("macam", 16.89, ""), ("ni.", 17.14, "")]),
    (18.27, [("Tengok", 17.46, ""), ("sekarang", 17.77, "")]),
    (19.33, [("aku", 18.27, ""), ("nak", 18.53, ""), ("buat", 18.66, ""), ("bahagian", 18.91, "box")]),
    (19.75, [("sini.", 19.33, "")]),
    (20.67, [("Tengok,", 19.75, ""), ("cuci", 20.10, "box"), ("saja", 20.33, "")]),
    (21.20, [("macam", 20.67, ""), ("tu,", 20.95, "")]),
    (22.16, [("menggunakan", 21.20, ""), ("berus", 21.87, "box")]),
    (23.00, [("yang", 22.16, ""), ("diberi", 22.49, ""), ("ni.", 22.82, "")]),
    (24.08, [("Senang", 23.00, "serif"), ("saja,", 23.54, "")]),
    (25.52, [("kotor-kotor,", 24.08, "box")]),
    (26.78, [("ya,", 25.52, ""), ("kelodak-kelodak", 25.84, "")]),
    (27.59, [("berminyak.", 26.78, "box")]),
    (30.05, [("Buat", 27.59, ""), ("macam", 27.94, ""), ("ni", 28.40, ""), ("saja.", 28.58, "")]),
    (31.39, [("Minyak", 30.05, ""), ("akan", 30.45, ""), ("tanggal.", 30.72, "serif")]),
    (32.40, [("Berminat", 31.39, ""), ("dengan", 32.12, "")]),
    (33.55, [("engine", 32.40, "box"), ("degreaser", 32.84, ""), ("ni,", 33.41, "")]),
    (34.28, [("dapatkan", 33.55, ""), ("di", 34.13, "")]),
    (35.45, [("beg kuning.", 34.28, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **engine degreaser**", x=350, y=860)

CARDS = [
    dict(kind="check", start=3.0, end=11.38, kicker="MASALAH", title="Enjin *kelodak*",
         items=[("Berminyak & kotor", 3.0), ("Kelodak sangat", 3.43), ("Bahagian bawah", 8.00)]),
    dict(kind="icon", start=11.38, end=13.00, kicker="01 · SENANG", title="Senang *saja*", icon="bolt"),
    dict(kind="check", start=13.00, end=15.58, kicker="02 · DAPAT SEKALI", title="Bonus *berus*",
         items=[("Engine degreaser", 13.00), ("Berus", 15.09)]),
    dict(kind="check", start=15.58, end=17.46, kicker="03 · PILIHAN", title="Dua *jenis*",
         items=[("Jenis spray", 16.00), ("Jenis botol", 16.89)]),
    dict(kind="check", start=17.46, end=23.00, kicker="04 · CARA", title="Cuci *saja*",
         items=[("Cuci macam tu", 20.10), ("Guna berus diberi", 21.87)]),
    dict(kind="check", start=23.00, end=31.39, kicker="05 · TANGGAL", title="Minyak *tanggal*",
         items=[("Kotor-kotor", 24.08), ("Kelodak berminyak", 26.78), ("Minyak tanggal", 30.72)]),
]
RAIL = dict(start=11.38, end=31.39, steps=[(11.38, "Senang"), (13.00, "Dapat"), (15.58, "Pilihan"),
                                           (17.46, "Cara"), (23.00, "Tanggal")])
CTA = dict(start=31.39, button_at=33.25, button="Tekan *beg kuning*",
           items=["Enjin kelodak & berminyak", "Minyak tanggal", "Dapat berus sekali", "Spray & botol"])
# Cover: python3 -I tools/cover/make_cover.py work/<nama>/raw_blur.mp4 1.2 cover.png --style 2 --kicker "ENJIN · KELODAK" --title "Engine *degreaser*" --pills "Minyak tanggal,Dapat berus" --y 560
