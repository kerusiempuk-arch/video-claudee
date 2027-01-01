# Fail plastik berbutang (Drive 15EqxwGBtgNDo_pXhSrJF4QmjfLL_pw-_) — Style 2
# Bina: python3 -I styles/style-2/build.py work/new/raw.mp4 styles/style-2/projects/fail_butang.py work/new/hf

REMOVE = [
    (0.0, 0.10),
    # JANGAN potong 0.51–1.05: sambungan sebutan "Fail" (owner: "selepas fail terputus")
    # JANGAN potong 2.08–2.58: 2.25–2.46 ialah "-tang" pada "butang" (owner: "dia ada butang, terputus")
    (10.88, 11.55),  # "okey, aa" sebelum "ini aku ambil"
    (13.95, 14.60),  # "okey" sebelum "harga sangat murah"
    (15.84, 16.48),  # bunyi kecil selepas "murah"
]
SRC_END = 19.56
TAIL = 1.2
AUDIO_END = 18.95    # bunyi klik selepas "beg kuning"
BRIGHTEN = {"exposure": 0.35, "shadows": 0.45, "blacks": 0.1}  # owner: "cahaya kurang terang"; 0.55 buat fail pudar

END = 17.28
CAPTION_Y = 655
CAPTIONS = [
    (2.51, [("Fail,", 0.15, "box"), ("dia", 1.17, ""), ("ada", 1.51, ""), ("butang", 1.71, "box")]),
    (3.69, [("letak", 2.55, ""), ("nota,", 3.33, "box")]),
    (4.53, [("letak", 3.73, ""), ("buku,", 4.13, "box")]),
    (5.58, [("sangat", 4.61, ""), ("sesuai", 5.07, "serif")]),
    (6.67, [("bagi", 5.65, ""), ("kat", 6.01, ""), ("anak-anak", 6.13, "box")]),
    (7.71, [("bawa", 6.70, ""), ("ke", 7.06, ""), ("sekolah", 7.23, "box")]),
    (9.29, [("ataupun", 7.79, ""), ("pergi", 8.19, ""), ("tuisyen.", 8.61, "box")]),
    (10.55, [("Ada", 9.33, ""), ("pelbagai", 9.57, ""), ("warna.", 10.19, "serif")]),
    (11.67, [("Ini", 10.57, ""), ("aku", 11.19, ""), ("ambil,", 11.49, "")]),
    (12.93, [("anak aku", 11.69, "box"), ("dah", 12.39, ""), ("guna ni.", 12.51, "")]),
    (14.18, [("Harga", 12.99, ""), ("sangat", 13.21, ""), ("murah.", 13.61, "serif")]),
    (15.15, [("Dia", 14.25, ""), ("waterproof.", 14.57, "box")]),
    (15.63, [("Berminat,", 15.17, "")]),
    (17.28, [("dapatkan", 15.65, ""), ("di", 16.01, ""), ("beg kuning", 16.13, "box")]),
]
HOOK = dict(start=0.15, end=3.68, text="review **fail berbutang**", x=350, y=860)
CARDS = [
    dict(kind="check", start=1.51, end=4.57, kicker="01 · BUTANG", title="Ada *butang*",
         items=[("Letak nota", 3.33), ("Letak buku", 4.13)]),
    dict(kind="check", start=4.57, end=9.31, kicker="02 · SESUAI", title="Sangat *sesuai*",
         items=[("Anak-anak", 6.13), ("Bawa ke sekolah", 7.23), ("Pergi tuisyen", 8.61)]),
    dict(kind="check", start=9.31, end=12.95, kicker="03 · WARNA", title="Pelbagai *warna*",
         items=[("Pelbagai warna", 10.19), ("Anak aku dah guna", 12.43)]),
]
RAIL = dict(start=1.51, end=12.95, steps=[(1.51, "Butang"), (4.57, "Sekolah"), (9.31, "Warna")], label_x=[640, 640, 124])
CTA = dict(start=12.95, button_at=15.08, button="Tekan *beg kuning*",
           items=["Pelbagai warna", "Harga sangat murah", "Waterproof"])
# Cover: t=0.67, --y 590, 2 pil (kad di dada, muka + dua-dua fail nampak): make_cover.py --style 2 --kicker "sekolah · tuisyen" --title "Fail *berbutang*" --pills "Pelbagai warna,Waterproof" --bright 0.12
# Kabur nama anak / cop sekolah (owner: "kaburkan"): python3 -I styles/style-2/scripts/blur-doc.py <raw.mp4> styles/style-2/projects/fail_butang_blur.json --out <raw_blur.mp4>; guna raw_blur.mp4 untuk build.py & cover
