# Set periuk 5 pieces warna merah (Drive 1-FeQkhuH8Yz7_x2Mj-CeqNboGsevlfHz) — produk sama seperti set_periuk.py (video lain)
REMOVE = [
    (0.00, 1.50),   # senyap + bunyi klik di awal
    (7.24, 7.72),   # "stainless" kedua (ulangan) – kekal "Dia stainless tak berkarat"
    (17.95, 18.75), # "a" terpencil sebelum "nak buat bubur"
    (23.62, 24.33), # "okay?" sebelum "Dengan satu set"
]
SRC_END = 33.39     # klip habis ~0.6 s selepas "beg kuning ini" (32.76)
TAIL = 1.2
AUDIO_END = 32.80   # "kuning ini" melekat (tiada jeda) – kekal semua, bisukan selepas
# --- overlay, masa ikut video SELEPAS dipotong
END = 28.11
CAPTION_Y = 655

CAPTIONS = [
    (1.12, [("Set", 0.24, ""), ("periuk", 0.32, "box"), ("5", 0.86, "")]),
    (1.96, [("pieces,", 1.14, "serif")]),
    (3.22, [("ada", 1.82, ""), ("pelbagai", 2.00, ""), ("warna.", 2.75, "box")]),
    (4.36, [("Yang", 3.24, ""), ("aku", 3.50, ""), ("pilih", 3.70, ""), ("ni,", 4.05, "")]),
    (5.10, [("warna", 4.38, ""), ("merah.", 4.64, "serif")]),
    (5.94, [("Dia", 5.10, ""), ("stainless,", 5.34, "serif")]),
    (6.76, [("tak", 5.70, ""), ("berkarat,", 5.94, "box")]),
    (8.34, [("siap", 6.76, ""), ("ada", 7.15, ""), ("penutup", 7.34, "box"), ("lagi.", 7.95, "")]),
    (10.52, [("Nak", 8.34, ""), ("masak", 8.76, ""), ("nasi", 9.28, "serif"), ("boleh,", 9.75, "")]),
    (12.15, [("nak", 10.52, ""), ("gulai", 10.80, "box"), ("lauk", 11.35, ""), ("boleh,", 11.65, "")]),
    (13.74, [("nak", 12.15, ""), ("masak", 12.37, ""), ("kari", 12.71, "serif"), ("ke apa semua.", 12.98, "")]),
    (15.53, [("Nak", 13.74, ""), ("masak", 14.00, ""), ("sayur", 14.44, "box"), ("boleh,", 14.87, "")]),
    (16.86, [("nak", 15.53, ""), ("buat", 15.72, ""), ("bubur", 16.06, "serif"), ("boleh.", 16.40, "")]),
    (18.11, [("Nak", 16.86, ""), ("letak", 17.10, ""), ("apa-apa", 17.35, ""), ("barang", 17.77, "box")]),
    (19.30, [("makan,", 18.11, ""), ("nak", 18.43, ""), ("pun", 18.65, ""), ("boleh.", 18.79, "serif")]),
    (20.48, [("Dengan", 19.30, ""), ("satu", 19.85, ""), ("set", 20.20, "box")]),
    (21.65, [("macam", 20.48, ""), ("ni,", 21.09, ""), ("agak", 21.30, "")]),
    (23.54, [("memang", 21.65, ""), ("sangat", 22.20, ""), ("berbaloi.", 22.81, "box")]),
    (25.53, [("Berminat", 23.54, ""), ("dengan", 24.15, ""), ("set", 24.62, ""), ("periuk", 24.84, "serif")]),
    (26.30, [("5", 25.33, ""), ("pieces", 25.53, "box"), ("ni,", 25.91, "")]),
    (28.11, [("dapatkan", 26.30, ""), ("di", 26.80, ""), ("beg kuning.", 26.92, "box")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **set periuk**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.15, end=5.10, kicker="PILIHAN", title="5 pieces & *warna*",
         items=[("5 pieces", 1.14), ("Pelbagai warna", 2.75), ("Warna merah", 4.64)]),
    dict(kind="check", start=5.10, end=8.34, kicker="01 · STAINLESS", title="Tak *berkarat*",
         items=[("Stainless", 5.34), ("Tak berkarat", 5.94), ("Siap penutup", 7.34)]),
    dict(kind="check", start=8.34, end=13.74, kicker="02 · MASAK", title="Nasi & *gulai*",
         items=[("Masak nasi", 9.28), ("Gulai lauk", 10.80), ("Masak kari", 12.71)]),
    dict(kind="check", start=13.74, end=19.30, kicker="03 · SESUAI", title="Semua *boleh*",
         items=[("Masak sayur", 14.44), ("Buat bubur", 16.06), ("Letak barang makan", 17.77)]),
]
RAIL = dict(start=0.15, end=19.30, steps=[(0.15, "Pilihan"), (5.10, "Stainless"), (8.34, "Masak"), (13.74, "Sesuai")])
CTA = dict(start=19.30, button_at=25.91, button="Tekan *beg kuning*",  # video habis terus selepas "beg kuning" → CTA mula pada "Dengan satu set"
           items=["Set periuk 5 pieces", "Stainless, tak berkarat", "Siap ada penutup", "Sangat berbaloi"])
