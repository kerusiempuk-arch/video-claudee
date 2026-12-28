# Tikar camping (Drive 1Yj6Jo-bBHoJhTsV8bPh2HQu7Sp2Xhh-U)
# Produk sama pernah: style-1 tikar_camping.py / tikar_kemping.py, style-2 tikar_camping.py (branch quirky-faraday), style-4 tikar_camping.py
# Cover: make_cover.py raw.mp4 39.6 cover.png --style 2 --kicker "waterproof · sangat besar" --title "Tikar *camping*" --pills "Senang buka,Senang kemas,Tak basah" --y 1350
REMOVE = [
    (0.0, 0.29),     # bunyi sebelum "tikar"
    (4.90, 5.72),    # "okey" sebelum "aku tunjuk"
    (8.16, 8.40),    # jeda
    (12.02, 12.70),  # "okey" sebelum "dia waterproof"
    (18.04, 18.74),  # "okey" selepas "duduk" + bunyi tikar
    (19.36, 19.86),  # jeda (bunyi tikar)
    (35.92, 38.08),  # "berminat dengan" (ambilan pertama, diulang)
]
SRC_END = 41.88
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 35.55
CAPTION_Y = 690
CAPTION_YS = [(0, 700), (8.0, 655), (29.55, 860)]   # kepala rendah masa "semua boleh"
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.18, [("Tikar", 0.07, ""), ("camping,", 0.49, "box")]),
    (2.55, [("nak", 1.18, ""), ("buka", 1.40, ""), ("senang", 1.80, "serif"), ("ni,", 2.28, "")]),
    (3.46, [("dia siap", 2.57, ""), ("ada", 3.05, ""), ("pelekat,", 3.24, "box")]),
    (4.60, [("macam", 3.46, ""), ("ni", 3.76, ""), ("buka.", 4.06, "")]),
    (5.62, [("Aku", 4.66, ""), ("tunjuk", 4.95, ""), ("yang", 5.20, ""), ("ni,", 5.40, "")]),
    (6.45, [("yang", 5.67, ""), ("dah", 5.80, ""), ("buka,", 6.00, "box")]),
    (8.05, [("saiz", 6.50, ""), ("dia", 6.80, ""), ("sangat", 7.12, ""), ("besar.", 7.45, "serif")]),
    (9.45, [("Nak", 8.12, ""), ("kemas", 8.28, "box"), ("senang,", 8.65, "serif")]),
    (10.72, [("nak", 9.52, ""), ("buka", 9.70, ""), ("pun", 10.00, ""), ("senang.", 10.18, "serif")]),
    (11.66, [("Dia", 10.77, ""), ("waterproof.", 11.05, "box")]),
    (12.52, [("Hujan,", 11.70, "box")]),
    (13.32, [("tempat", 12.56, ""), ("lantai,", 12.83, "")]),
    (14.10, [("tempat", 13.36, ""), ("tanah,", 13.63, "")]),
    (14.95, [("dia", 14.15, ""), ("tak", 14.30, ""), ("basah", 14.50, "serif")]),
    (15.92, [("tempat", 14.98, ""), ("kita", 15.15, ""), ("nak", 15.34, ""), ("duduk.", 15.50, "")]),
    (17.15, [("Untuk", 15.95, ""), ("lepak-lepak", 16.50, "box")]),
    (18.28, [("bersama", 17.18, ""), ("keluarga,", 17.75, "serif")]),
    (19.12, [("camping,", 18.32, "box")]),
    (20.70, [("rekreasi", 19.15, ""), ("kat", 19.60, ""), ("tepi", 19.86, ""), ("pantai,", 20.15, "box")]),
    (21.70, [("tepi", 20.74, ""), ("sungai", 21.00, "box")]),
    (23.65, [("ataupun", 21.74, ""), ("taman", 22.45, ""), ("rekreasi,", 22.88, "")]),
    (24.85, [("sangat", 23.70, ""), ("sesuai.", 24.12, "serif")]),
    (26.72, [("Sambil", 24.88, ""), ("nak", 25.25, ""), ("jamu", 25.66, ""), ("hidangan", 26.05, "box")]),
    (28.05, [("ke", 26.76, ""), ("apa", 27.00, ""), ("semua,", 27.28, "")]),
    (28.76, [("lepak-lepak,", 28.12, "")]),
    (29.58, [("baring-baring,", 28.80, "box")]),
    (30.42, [("semua", 29.62, ""), ("boleh.", 29.95, "serif")]),
    (31.90, [("Harga", 30.45, ""), ("memang", 30.70, ""), ("sangat", 31.10, ""), ("murah.", 31.42, "serif")]),
    (32.96, [("Berminat", 31.95, ""), ("dengan", 32.45, "")]),
    (34.02, [("tikar", 32.99, ""), ("camping", 33.24, "box"), ("ni,", 33.62, "")]),
    (35.55, [("dapatkan", 34.06, ""), ("di", 34.45, ""), ("beg kuning.", 34.55, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **tikar camping**", x=350, y=1250)

CARDS = [
    dict(kind="check", start=1.18, end=6.45, kicker="01 · BUKA", title="Senang *buka*",
         items=[("Senang buka", 1.80), ("Siap ada pelekat", 3.24)]),
    dict(kind="icon", start=6.45, end=8.10, kicker="02 · SAIZ", title="Sangat *besar*", icon="star"),
    dict(kind="check", start=8.10, end=10.75, kicker="03 · KEMAS", title="Senang *kemas*",
         items=[("Nak kemas, senang", 8.65), ("Nak buka, senang", 10.18)]),
    dict(kind="check", start=10.75, end=15.92, kicker="04 · WATERPROOF", title="Dia *tak basah*",
         items=[("Hujan", 11.70), ("Tempat lantai", 12.83), ("Tempat tanah", 13.63)]),
    dict(kind="check", start=15.92, end=24.86, kicker="05 · SESUAI", title="Sangat *sesuai*",
         items=[("Bersama keluarga", 17.75), ("Tepi pantai & sungai", 21.00), ("Taman rekreasi", 22.88)]),
    dict(kind="check", start=24.86, end=30.43, kicker="06 · SANTAI", title="Semua *boleh*",
         items=[("Jamu hidangan", 26.05), ("Lepak-lepak", 28.12), ("Baring-baring", 28.80)]),
]
RAIL = dict(side="right", start=1.18, end=30.43, steps=[(1.18, "Buka"), (6.45, "Saiz"), (8.10, "Kemas"),
            (10.75, "Waterproof"), (15.92, "Sesuai"), (24.86, "Santai")])
CTA = dict(start=30.45, button_at=33.35, button="Tekan *beg kuning*",
           items=["Senang buka & kemas", "Waterproof – tak basah", "Pantai, sungai & taman", "Harga sangat murah"])

IMAGES = [
    dict(src="assets/products/tikar_camping/p5_lapisan_kalis_air.jpg", start=11.05, end=12.45),  # "waterproof, hujan"
    dict(src="assets/products/tikar_camping/p3_family.jpg", start=17.18, end=18.58),             # "bersama keluarga camping"
    dict(src="assets/products/tikar_camping/p7_rehat.jpg", start=28.12, end=29.52),              # "lepak-lepak, baring-baring"
]
