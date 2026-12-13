# Beg waterproof saiz besar (Drive 1VFGHzaDxSQwkEFoBHuLgiz6ec_9RvuYX)
# Bina: python3 -I styles/style-2/build.py work/v1/raw.mp4 styles/style-2/projects/beg_waterproof.py work/v1/hf
# Cover: make_cover.py raw.mp4 1.0 --style 2 --kicker "KALIS AIR · SAIZ BESAR" --title "Beg *waterproof*" --pills "Tak bocor,Tangkai kuat,Sesuai camping" --y 1450 (tengah tutup beg)
REMOVE = [
    (2.40, 3.21),   # "okey, aaa" sebelum "hujan"
    (4.64, 5.62),   # "yang ...usik" – perkataan tak jelas
    (6.62, 8.14),   # "okey, aa, ni" (ulang "ni")
    (13.95, 16.12), # "okey, aa, ni, aa"
    (17.28, 21.72), # "okey, aa, lepas tu, aa, fokus ke ni lah" (arahan kepada jurukamera)
    (22.07, 22.50), # "aa" sebelum "dia ada"
    (26.27, 27.22), # "eh" sebelum "saiz" (selepas "lagi kuat")
    (29.24, 33.64), # "okey" + senyap panjang + "nak" pertama
    (36.36, 37.11), # "okey" sebelum "sangat sesuai"
]
SRC_END = 47.63       # klip habis terus selepas "beg kuning"
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 29.18
CAPTION_Y = 655

CAPTIONS = [
    (1.00, [("Beg", 0.12, ""), ("waterproof", 0.40, "box")]),
    (2.40, [("saiz", 1.00, ""), ("besar.", 1.66, "serif")]),
    (3.94, [("Hujan", 2.48, ""), ("ribut", 2.88, "box"), ("apa", 3.18, ""), ("semua,", 3.42, "")]),
    (4.76, [("dia", 3.94, ""), ("tak", 4.08, ""), ("akan", 4.22, ""), ("bocor.", 4.40, "serif")]),
    (6.34, [("Tangkai", 4.76, "box"), ("dia", 5.28, ""), ("sangat", 5.50, ""), ("kuat.", 6.00, "serif")]),
    (7.76, [("Kita", 6.34, ""), ("tengok", 6.52, ""), ("belah", 6.84, ""), ("dalam.", 7.30, "box")]),
    (8.84, [("Aku", 7.76, ""), ("buka", 8.18, ""), ("dia", 8.42, ""), ("punya", 8.60, "")]),
    (9.54, [("klip", 8.84, "box"), ("dulu.", 9.14, "")]),
    (10.70, [("Dia", 9.54, ""), ("gulung", 9.72, "serif"), ("macam", 10.04, ""), ("ni.", 10.34, "")]),
    (11.88, [("Lepas", 10.70, ""), ("tu,", 10.95, ""), ("dia", 11.15, ""), ("ada", 11.50, "")]),
    (13.26, [("pelekat", 11.88, "box"), ("dia", 12.42, ""), ("sini.", 12.66, "")]),
    (14.86, [("Jadinya", 13.26, ""), ("dia", 14.16, ""), ("lagi", 14.30, ""), ("kuat.", 14.54, "serif")]),
    (15.90, [("Saiz", 14.86, "box"), ("dia", 15.25, ""), ("pun", 15.67, "")]),
    (17.26, [("sangat", 15.90, ""), ("besar.", 16.57, "serif")]),
    (17.82, [("Nak", 17.26, ""), ("letak", 17.47, "")]),
    (18.95, [("barang-barang", 17.82, ""), ("penting,", 18.50, "box")]),
    (20.06, [("sangat", 18.95, ""), ("sesuai.", 19.50, "serif")]),
    (21.41, [("Terutama", 20.06, ""), ("sekali", 20.88, "")]),
    (22.84, [("ketika", 21.41, ""), ("naik", 21.99, ""), ("motor", 22.37, "box")]),
    (25.06, [("ataupun", 22.84, ""), ("nak", 23.30, ""), ("untuk", 23.90, ""), ("camping.", 24.48, "serif")]),
    (26.10, [("Berminat", 25.06, ""), ("dengan", 25.69, "")]),
    (27.46, [("beg", 26.10, ""), ("waterproof", 26.34, "box"), ("ni,", 27.07, "")]),
    (28.25, [("dapatkan", 27.46, ""), ("di", 28.03, "")]),
    (29.18, [("beg kuning.", 28.25, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **beg waterproof**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=2.48, end=4.76, kicker="01 · KALIS AIR", title="Tak *bocor*", icon="shield"),
    dict(kind="icon", start=4.76, end=6.34, kicker="02 · TANGKAI", title="Sangat *kuat*", icon="bolt"),
    dict(kind="check", start=6.34, end=14.86, kicker="03 · PENUTUP", title="Gulung & *klip*",
         items=[("Buka klip", 8.84), ("Gulung", 9.72), ("Ada pelekat", 11.88), ("Lagi kuat", 14.54)]),
    dict(kind="icon", start=14.86, end=17.26, kicker="04 · SAIZ", title="Sangat *besar*", icon="star"),
    dict(kind="check", start=17.26, end=25.06, kicker="05 · SESUAI", title="Sangat *sesuai*",
         items=[("Barang penting", 18.50), ("Naik motor", 22.37), ("Camping", 24.48)]),
]
RAIL = dict(start=2.48, end=25.06, steps=[(2.48, "Kalis air"), (4.76, "Tangkai"), (6.34, "Penutup"), (14.86, "Saiz"), (17.26, "Sesuai")])
CTA = dict(start=25.06, button_at=26.98, button="Tekan *beg kuning*",
           items=["Hujan ribut – tak bocor", "Tangkai sangat kuat", "Gulung, klip & pelekat", "Saiz besar, sesuai camping"])
