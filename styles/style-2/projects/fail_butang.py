# Fail plastik berbutang (Drive 15EqxwGBtgNDo_pXhSrJF4QmjfLL_pw-_) — Style 2
# Bina: python3 -I styles/style-2/build.py work/new/raw.mp4 styles/style-2/projects/fail_butang.py work/new/hf

REMOVE = [
    (0.0, 0.10),
    (0.51, 1.14),    # "aa" panjang selepas "Fail"
    (2.08, 2.58),    # "haa/okey" sebelum "letak nota"
    (10.88, 11.55),  # "okey, aa" sebelum "ini aku ambil"
    (13.95, 14.60),  # "okey" sebelum "harga sangat murah"
    (15.84, 16.48),  # bunyi kecil selepas "murah"
]
SRC_END = 19.56
TAIL = 1.2
AUDIO_END = 18.95    # bunyi klik selepas "beg kuning"
BRIGHTEN = {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05}  # dinding kuning terang (YAVG 140) tapi muka gelap

END = 16.15
CAPTION_Y = 655
CAPTIONS = [
    (1.38, [("Fail,", 0.15, "box"), ("dia", 0.54, ""), ("ada", 0.88, ""), ("butang", 1.08, "box")]),
    (2.56, [("letak", 1.42, ""), ("nota,", 2.20, "box")]),
    (3.40, [("letak", 2.60, ""), ("buku,", 3.00, "box")]),
    (4.45, [("sangat", 3.48, ""), ("sesuai", 3.94, "serif")]),
    (5.54, [("bagi", 4.52, ""), ("kat", 4.88, ""), ("anak-anak", 5.00, "box")]),
    (6.58, [("bawa", 5.57, ""), ("ke", 5.93, ""), ("sekolah", 6.10, "box")]),
    (8.16, [("ataupun", 6.66, ""), ("pergi", 7.06, ""), ("tuisyen.", 7.48, "box")]),
    (9.42, [("Ada", 8.20, ""), ("pelbagai", 8.44, ""), ("warna.", 9.06, "serif")]),
    (10.54, [("Ini", 9.44, ""), ("aku", 10.06, ""), ("ambil,", 10.36, "")]),
    (11.80, [("anak aku", 10.56, "box"), ("dah", 11.26, ""), ("guna ni.", 11.38, "")]),
    (13.05, [("Harga", 11.86, ""), ("sangat", 12.08, ""), ("murah.", 12.48, "serif")]),
    (14.02, [("Dia", 13.12, ""), ("waterproof.", 13.44, "box")]),
    (14.50, [("Berminat,", 14.04, "")]),
    (16.15, [("dapatkan", 14.52, ""), ("di", 14.88, ""), ("beg kuning", 15.00, "box")]),
]
HOOK = dict(start=0.15, end=2.55, text="review **fail berbutang**", x=350, y=860)
CARDS = [
    dict(kind="check", start=0.88, end=3.44, kicker="01 · BUTANG", title="Ada *butang*",
         items=[("Letak nota", 2.20), ("Letak buku", 3.00)]),
    dict(kind="check", start=3.44, end=8.18, kicker="02 · SESUAI", title="Sangat *sesuai*",
         items=[("Anak-anak", 5.00), ("Bawa ke sekolah", 6.10), ("Pergi tuisyen", 7.48)]),
    dict(kind="check", start=8.18, end=11.82, kicker="03 · WARNA", title="Pelbagai *warna*",
         items=[("Pelbagai warna", 9.06), ("Anak aku dah guna", 11.30)]),
]
RAIL = dict(start=0.88, end=11.82, steps=[(0.88, "Butang"), (3.44, "Sekolah"), (8.18, "Warna")], label_x=[640, 640, 124])
CTA = dict(start=11.82, button_at=13.95, button="Tekan *beg kuning*",
           items=["Pelbagai warna", "Harga sangat murah", "Waterproof"])
