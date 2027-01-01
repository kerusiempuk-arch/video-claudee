# Fail plastik berbutang (Drive 15EqxwGBtgNDo_pXhSrJF4QmjfLL_pw-_) — Style 2
# Bina: python3 -I styles/style-2/build.py work/new/raw.mp4 styles/style-2/projects/fail_butang.py work/new/hf

REMOVE = [
    (0.0, 0.10),
    # JANGAN potong 0.51–1.05: sambungan sebutan "Fail" (owner: "selepas fail terputus")
    (2.08, 2.58),    # "haa/okey" sebelum "letak nota"
    (10.88, 11.55),  # "okey, aa" sebelum "ini aku ambil"
    (13.95, 14.60),  # "okey" sebelum "harga sangat murah"
    (15.84, 16.48),  # bunyi kecil selepas "murah"
]
SRC_END = 19.56
TAIL = 1.2
AUDIO_END = 18.95    # bunyi klik selepas "beg kuning"
BRIGHTEN = {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05}  # dinding kuning terang (YAVG 140) tapi muka gelap

END = 16.78
CAPTION_Y = 655
CAPTIONS = [
    (2.01, [("Fail,", 0.15, "box"), ("dia", 1.17, ""), ("ada", 1.51, ""), ("butang", 1.71, "box")]),
    (3.19, [("letak", 2.05, ""), ("nota,", 2.83, "box")]),
    (4.03, [("letak", 3.23, ""), ("buku,", 3.63, "box")]),
    (5.08, [("sangat", 4.11, ""), ("sesuai", 4.57, "serif")]),
    (6.17, [("bagi", 5.15, ""), ("kat", 5.51, ""), ("anak-anak", 5.63, "box")]),
    (7.21, [("bawa", 6.20, ""), ("ke", 6.56, ""), ("sekolah", 6.73, "box")]),
    (8.79, [("ataupun", 7.29, ""), ("pergi", 7.69, ""), ("tuisyen.", 8.11, "box")]),
    (10.05, [("Ada", 8.83, ""), ("pelbagai", 9.07, ""), ("warna.", 9.69, "serif")]),
    (11.17, [("Ini", 10.07, ""), ("aku", 10.69, ""), ("ambil,", 10.99, "")]),
    (12.43, [("anak aku", 11.19, "box"), ("dah", 11.89, ""), ("guna ni.", 12.01, "")]),
    (13.68, [("Harga", 12.49, ""), ("sangat", 12.71, ""), ("murah.", 13.11, "serif")]),
    (14.65, [("Dia", 13.75, ""), ("waterproof.", 14.07, "box")]),
    (15.13, [("Berminat,", 14.67, "")]),
    (16.78, [("dapatkan", 15.15, ""), ("di", 15.51, ""), ("beg kuning", 15.63, "box")]),
]
HOOK = dict(start=0.15, end=3.18, text="review **fail berbutang**", x=350, y=860)
CARDS = [
    dict(kind="check", start=1.51, end=4.07, kicker="01 · BUTANG", title="Ada *butang*",
         items=[("Letak nota", 2.83), ("Letak buku", 3.63)]),
    dict(kind="check", start=4.07, end=8.81, kicker="02 · SESUAI", title="Sangat *sesuai*",
         items=[("Anak-anak", 5.63), ("Bawa ke sekolah", 6.73), ("Pergi tuisyen", 8.11)]),
    dict(kind="check", start=8.81, end=12.45, kicker="03 · WARNA", title="Pelbagai *warna*",
         items=[("Pelbagai warna", 9.69), ("Anak aku dah guna", 11.93)]),
]
RAIL = dict(start=1.51, end=12.45, steps=[(1.51, "Butang"), (4.07, "Sekolah"), (8.81, "Warna")], label_x=[640, 640, 124])
CTA = dict(start=12.45, button_at=14.58, button="Tekan *beg kuning*",
           items=["Pelbagai warna", "Harga sangat murah", "Waterproof"])
