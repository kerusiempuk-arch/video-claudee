# Mop putar + baldi Joybos (Drive 1S8aD6M6k1kmrcZjJzsKFDAT3tWs1_muQ)
# 1) styles/style-4/tools/prep_bright.sh raw.mp4 raw30.mp4 --no-bright   2) tools/blur_keys.py raw30.mp4 <projek> raw_blur.mp4 semak.jpg → RAW = raw_blur.mp4 (build + cover)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.42),    # "haa" sebelum "nak mop lantai"
    (2.80, 3.44),    # "nah" sebelum "boleh tegak"
    (5.50, 6.24),    # "okey"
    (10.42, 12.18),  # "okey, tengok, nah"
    (13.52, 14.80),  # "okey, nah"
    (17.05, 18.08),  # "nah" sebelum "baldi pun"
    (22.33, 24.48),  # "okey" + jalan ke tempat lain
    (29.56, 32.76),  # CTA tergantung ("berminat dengan mop daripada…") → simpan ambilan lengkap
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.1
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 26.01
HEAD_Y = 165          # kebanyakan shot tiada muka (lantai / baldi)
LABEL_Y = 46
CAPTION_Y = 1720      # bawah baldi & kepala mop
CAPTION_PILL = True   # lantai pucat
# tiada SHADE: jalur gelap menutup muka (kepala di atas frame semasa "bila dah kotor")
TXT_SHADOW = "0 0 4px rgba(0,0,0,1), 0 0 14px rgba(0,0,0,.95), 0 2px 26px rgba(0,0,0,.85)"
CTA_DARK = True
PHOTO = dict(at=10.3, crop=(90, 890, 1000, 750))
G = lambda *p: list(p)
CAPTIONS = [
    (1.18, [("Nak", 0.04, False), ("mop", 0.34, True), ("lantai", 0.56, True)]),
    (2.36, [("tengok,", 1.28, False), ("lagi", 1.64, False), ("senang", 1.92, True)]),
    (3.14, [("Boleh", 2.52, False), ("tegak,", 2.72, True)]),
    (4.04, [("boleh", 3.30, False), ("senget", 3.60, True)]),
    (5.24, [("Bila", 4.22, False), ("dah", 4.46, False), ("kotor,", 4.66, True)]),
    (6.42, [("kita nak", 5.44, False), ("cuci", 5.78, True), ("balik,", 6.12, False)]),
    (7.24, [("kita", 6.44, False), ("tekan", 6.66, True), ("saja", 7.00, False)]),
    (8.20, [("dalam", 7.26, False), ("baldi", 7.56, True), ("dia", 7.96, False)]),
    (9.52, [("Ini", 8.24, False), ("baldi", 8.40, False), ("berpusing", 8.76, True)]),
    (10.50, [("Sangat", 9.64, False), ("senang,", 9.94, True)]),
    (11.78, [("sangat", 10.54, False), ("memudahkan", 10.80, True)]),
    (12.50, [("Baldi", 11.86, True), ("pun", 12.24, False)]),
    (13.70, [("ada", 12.54, False), ("tangkai", 12.88, True)]),
    (14.90, [("Senang", 13.80, True), ("kita", 14.36, False), ("nak", 14.66, False)]),
    (16.04, [("buang", 14.92, False), ("air", 15.16, False), ("kotor", 15.44, True)]),
    (17.28, [("Ini", 16.14, False), ("pemegang", 16.58, False), ("dia", 17.08, False)]),
    (18.30, [("stainless", 17.30, True), ("steel", 17.78, True)]),
    (19.52, [("Tapak", 18.54, False), ("pegang", 18.92, False), ("tangan", 19.16, False)]),
    (20.32, [("selesa", 19.56, True)]),
]
HOOK = dict(end=2.36, x=40, y=60, kicker="Nak mop lantai?", title="Mop putar.", title_at=0.30,
            sub=[(G(("Lagi ", False), ("senang", True), (".", False)), 1.64)])
LABELS = [
    (2.42, 4.04, "mop lantai"),
    (4.66, 9.52, "cara cuci"),
    (11.86, 15.70, "baldi dia"),
]
HEADLINES = [
    (2.54, 3.16, G(("Boleh ", False), ("tegak", True), (" ✓", False))),
    (3.30, 4.04, G(("Boleh ", False), ("senget", True), (" ✓", False))),
    (6.64, 8.18, G(("Tekan ", False), ("saja.", True))),
    (8.36, 9.52, G(("Baldi ", False), ("berpusing.", True))),
    (9.64, 10.50, G(("Sangat ", False), ("senang.", True))),
    (12.54, 13.74, G(("Ada ", False), ("tangkai", True), (" ✓", False))),
    (14.50, 15.90, G(("Buang ", False), ("air kotor", True), (" ✓", False))),
]
PANELS = [
    dict(start=16.08, end=20.34, label="pemegang", title=("Stainless", "steel."),
         items=[(16.58, "01", G(("Pemegang ", False), ("mop", True))),
                (18.54, "02", G(("Tapak pegang ", False), ("tangan", True))),
                (19.56, "03", G(("Selesa", True)))]),
]
CTA = dict(at=20.38, y=1230, kicker="SANGAT MEMUDAHKAN", name=[G(("Mop Baldi", False)), G(("Berputar", True))],
           desc=G(("Baldi ada tangkai. ", False), ("Stainless steel", True), (".", False)),
           button="Tekan beg kuning", button_at=22.40, photo_y=100)
COVERS = [  # at = masa video ASAL
    dict(at=7.6, y=1130, label="mop lantai", kicker="Sangat senang", name=[G(("Mop", False)), G(("Berputar", True))],
         points=[G(("Boleh tegak, boleh ", False), ("senget", True))]),
    dict(at=12.0, y=1290, label="mop + baldi", kicker="Tekan saja", name=[G(("Mop", False)), G(("Berputar", True))],
         points=[G(("Baldi ada ", False), ("tangkai", True))]),
]

# nama "ColourLite" pada baldi cat di latar → tools/blur_keys.py
BLUR_KEYS=[
 {12.45:(990,-40,90,60),12.6:(980,-10,100,60),12.8:(980,20,100,80),13.0:(990,45,90,80),13.3:(990,95,90,70),13.6:(990,120,90,75)},
 {14.7:(990,130,90,75),15.0:(1000,195,80,75),15.2:(955,240,125,115),15.4:(915,370,190,100),15.5:(870,415,220,130),15.8:(735,915,200,95),16.2:(690,1042,158,80),16.6:(712,1138,150,70),17.0:(725,1238,150,70),17.1:(725,1258,150,70)},
 {18.03:(890,850,175,80),18.1:(895,820,175,72),18.3:(925,758,170,66),18.5:(930,735,150,80),18.7:(960,700,120,80)},
 {20.6:(1000,500,90,120),20.8:(990,590,100,80),21.2:(865,640,205,82),21.6:(820,668,215,72),22.0:(805,680,200,70),22.2:(792,755,190,70),22.4:(792,790,190,70)},
 {24.4:(905,1452,180,80),25.6:(905,1490,215,95),26.4:(915,1605,205,100),26.7:(930,1660,150,90)},
 {32.7:(1000,1580,110,110),33.2:(1000,1565,110,105),35.7:(990,1560,120,115),36.7:(980,1545,130,115),38.2:(1035,1535,60,80),38.5:(1035,1535,60,80)}]
