# Set periuk 5 pieces warna merah (Drive 1-FeQkhuH8Yz7_x2Mj-CeqNboGsevlfHz) — produk sama seperti set_periuk.py (video lain)
REMOVE = [
    (0.00, 1.50),   # senyap + bunyi klik di awal
    (17.95, 18.75), # "a" terpencil sebelum "nak buat bubur"
    (23.62, 24.33), # "okay?" sebelum "Dengan satu set"
    (26.22, 27.18), # "memang sangat berb…" pertama (owner: buang) – kekal "harga memang sangat berbaloi"
]
SRC_END = 33.39     # klip habis ~0.6 s selepas "beg kuning ini" (32.76)
TAIL = 1.2
AUDIO_END = 32.80   # "kuning ini" melekat (tiada jeda) – kekal semua, bisukan selepas
# --- overlay, masa ikut video SELEPAS dipotong
END = 27.63
CAPTION_Y = 655

CAPTIONS = [
    (1.12, [("Set", 0.24, ""), ("periuk", 0.32, "box"), ("5", 0.86, "")]),
    (1.96, [("pieces,", 1.14, "serif")]),
    (3.22, [("ada", 1.82, ""), ("pelbagai", 2.0, ""), ("warna.", 2.75, "box")]),
    (4.36, [("Yang", 3.24, ""), ("aku", 3.5, ""), ("pilih", 3.7, ""), ("ni,", 4.05, "")]),
    (5.1, [("warna", 4.38, ""), ("merah.", 4.64, "serif")]),
    (5.97, [("Dia", 5.09, ""), ("stainless", 5.19, "serif"), ("steel,", 5.53, "")]),
    (7.24, [("tak", 5.97, ""), ("berkarat,", 6.16, "box")]),
    (8.82, [("siap", 7.24, ""), ("ada", 7.63, ""), ("penutup", 7.82, "box"), ("lagi.", 8.43, "")]),
    (11.0, [("Nak", 8.82, ""), ("masak", 9.24, ""), ("nasi", 9.76, "serif"), ("boleh,", 10.23, "")]),
    (12.63, [("nak", 11.0, ""), ("gulai", 11.28, "box"), ("lauk", 11.83, ""), ("boleh,", 12.13, "")]),
    (14.22, [("nak", 12.63, ""), ("masak", 12.85, ""), ("kari", 13.19, "serif"), ("ke apa semua.", 13.46, "")]),
    (16.01, [("Nak", 14.22, ""), ("masak", 14.48, ""), ("sayur", 14.92, "box"), ("boleh,", 15.35, "")]),
    (17.34, [("nak", 16.01, ""), ("buat", 16.2, ""), ("bubur", 16.54, "serif"), ("boleh.", 16.88, "")]),
    (18.59, [("Nak", 17.34, ""), ("letak", 17.58, ""), ("apa-apa", 17.83, ""), ("barang", 18.25, "box")]),
    (19.76, [("makan,", 18.59, ""), ("nak", 18.91, ""), ("pun", 19.13, ""), ("boleh.", 19.27, "serif")]),
    (20.58, [("Dengan", 19.76, ""), ("satu", 20.08, ""), ("set", 20.22, "box")]),
    (21.18, [("macam", 20.58, ""), ("ni,", 20.76, "")]),
    (21.65, [("harga", 21.18, "serif")]),
    (23.06, [("memang", 21.65, ""), ("sangat", 22.01, ""), ("berbaloi.", 22.23, "box")]),
    (25.05, [("Berminat", 23.06, ""), ("dengan", 23.67, ""), ("set", 24.14, ""), ("periuk", 24.36, "serif")]),
    (25.82, [("5", 24.85, ""), ("pieces", 25.05, "box"), ("ni,", 25.43, "")]),
    (27.63, [("dapatkan", 25.82, ""), ("di", 26.32, ""), ("beg kuning.", 26.44, "box")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **set periuk**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.15, end=5.1, kicker="PILIHAN", title="5 pieces & *warna*",
         items=[("5 pieces", 1.14), ("Pelbagai warna", 2.75), ("Warna merah", 4.64)]),
    dict(kind="check", start=5.1, end=8.82, kicker="01 · STAINLESS", title="Tak *berkarat*",
         items=[("Stainless steel", 5.53), ("Tak berkarat", 6.16), ("Siap penutup", 7.82)]),
    dict(kind="check", start=8.82, end=14.22, kicker="02 · MASAK", title="Nasi & *gulai*",
         items=[("Masak nasi", 9.76), ("Gulai lauk", 11.28), ("Masak kari", 13.19)]),
    dict(kind="check", start=14.22, end=19.78, kicker="03 · SESUAI", title="Semua *boleh*",
         items=[("Masak sayur", 14.92), ("Buat bubur", 16.54), ("Letak barang makan", 18.25)]),
]
RAIL = dict(start=0.15, end=19.78, steps=[(0.15, "Pilihan"), (5.1, "Stainless"), (8.82, "Masak"), (14.22, "Sesuai")])
CTA = dict(start=19.78, button_at=25.43, button="Tekan *beg kuning*",  # video habis terus selepas "beg kuning" → CTA mula pada "Dengan satu set"
           items=["Set periuk 5 pieces", "Stainless, tak berkarat", "Siap ada penutup", "Harga sangat berbaloi"])
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 31.5 work/v1/cover.png --style 2 --kicker "5 pieces · warna merah" --title "Set periuk *stainless*" --pills "Tak berkarat,Siap penutup,Sangat berbaloi" --y 1450
