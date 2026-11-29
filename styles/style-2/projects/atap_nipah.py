# Atap nipah (Drive 1logVpWPKtXX82kNbD7iDMHMMT_O96YgT) — Style 2
REMOVE = [
    (3.50, 4.18),    # "okay." (+ "aa")
    (10.15, 11.45),  # "aa gantung pada," — ulangan pertama
    (19.62, 20.60),  # "okay. haa"
]
SRC_END = 28.15
TAIL = 1.50

END = 21.30
CAPTION_Y = 655

CAPTIONS = [
    (1.49, [("Atap", 0.06, ""), ("nipah,", 0.63, "box")]),
    (2.77, [("atap", 1.49, ""), ("ni", 1.85, ""), ("sangat", 2.09, "")]),
    (3.50, [("panjang.", 2.77, "serif")]),
    (4.77, [("Atap", 3.50, ""), ("ni", 4.15, ""), ("3", 4.48, "box")]),
    (5.25, [("meter.", 4.77, "")]),
    (5.99, [("Lebar", 5.25, ""), ("dia", 5.59, "")]),
    (7.18, [("0.5", 6.05, "box"), ("meter.", 6.78, "")]),
    (8.80, [("Sesuai", 7.18, "serif"), ("untuk", 7.92, ""), ("nak", 8.25, ""), ("buat", 8.45, "")]),
    (9.30, [("hiasan,", 8.80, "box")]),
    (10.71, [("gantung", 9.30, ""), ("pada", 9.75, ""), ("serambi", 10.15, "box")]),
    (11.49, [("rumah,", 10.71, "")]),
    (12.78, [("atas", 11.19, ""), ("tingkat,", 11.49, ""), ("atas", 12.03, ""), ("pintu,", 12.35, "box")]),
    (13.74, [("sangat", 12.78, ""), ("sesuai.", 13.24, "serif")]),
    (14.86, [("Ataupun", 13.74, ""), ("nak", 14.13, ""), ("buat", 14.31, ""), ("hiasan", 14.58, "")]),
    (15.51, [("pengantin.", 14.86, "box")]),
    (16.54, [("Dia", 15.51, ""), ("tahan,", 15.69, "box"), ("dia", 16.27, "")]),
    (17.26, [("sangat", 16.54, ""), ("lasak,", 16.89, "serif")]),
    (18.21, [("susah", 17.26, ""), ("nak", 17.59, ""), ("mereput.", 17.75, "box")]),
    (19.10, [("Berminat", 18.26, ""), ("dengan", 18.76, "")]),
    (19.99, [("atap", 19.10, ""), ("nipah", 19.40, "box"), ("ni,", 19.72, "")]),
    (20.59, [("klik", 19.99, ""), ("beg", 20.30, "")]),
    (21.30, [("kuning.", 20.59, "serif")]),
]

HOOK = dict(start=0.15, end=3.30, text="review **atap nipah**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.09, end=7.18, kicker="01 · SAIZ", title="Sangat *panjang*",
         items=[("Panjang 3 meter", 4.77), ("Lebar 0.5 meter", 6.78)]),
    dict(kind="check", start=7.18, end=15.51, kicker="02 · SESUAI", title="Untuk *hiasan*",
         items=[("Serambi rumah", 10.15), ("Atas pintu", 12.35), ("Hiasan pengantin", 14.86)]),
    dict(kind="check", start=15.51, end=18.21, kicker="03 · TAHAN", title="Sangat *lasak*",
         items=[("Tahan", 15.69), ("Lasak", 16.89), ("Susah mereput", 17.75)]),
]
RAIL = dict(start=2.09, end=18.21, steps=[(2.09, "Saiz"), (7.18, "Hiasan"), (15.51, "Lasak")])
CTA = dict(start=18.21, button_at=19.99, button="Tekan *beg kuning*",
           items=["Panjang 3 meter", "Hiasan rumah & pengantin", "Tahan & lasak", "Susah mereput"])

# Cover (final): python3 -I tools/cover/make_cover.py <raw.mp4> 25.0 cover.png --style 2 --kicker "3 meter · lasak" \
#   --title "Atap *nipah*" --pills "Hiasan rumah,Hiasan pengantin,Susah mereput"   (pilihan 2: --y 1350, teks bawah produk)
