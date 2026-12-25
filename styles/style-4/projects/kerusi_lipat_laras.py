# Kerusi lipat boleh laras – baring & duduk (Drive 1kFXrt8OaerQ-BoW09w6t12FQPObijt0U)
# bilik gelap, muka gelap → cerahkan salinan raw dahulu, build + cover guna raw_b.mp4:
# ffmpeg -i raw.mp4 -vf "curves=all='0/0 0.12/0.2 0.35/0.5 0.7/0.8 1/1',eq=saturation=1.1" -c:v libx264 -preset veryfast -crf 14 -c:a copy raw_b.mp4
REMOVE = [
    (4.58, 5.00),    # "okay"
    (14.24, 14.80),  # "okay"
    (17.94, 18.92),  # jeda + "nah"
    (23.38, 24.54),  # bunyi klik kerusi + jeda antara "kiri" dan "dan kanan"
    (25.36, 26.16),  # "dia ada" (separuh; simpan "Dua-dua belah dia ada")
    (28.06, 29.02),  # "okay" + bunyi barang
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25
BRIGHTEN = None       # sudah dicerahkan dalam raw_b.mp4

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 26.80
HEAD_Y = 80
LABEL_Y = 190         # pil di bawah tajuk, kiri (kepala di kanan)
SHADE = True          # dinding cerah di belakang tajuk
PHOTO = dict(at=24.4, crop=(0, 200, 1080, 900))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (2.18, [("Kerusi", 0.10, False), ("lipat", 0.94, True), ("serba", 1.26, False), ("guna", 1.64, False)]),
    (3.36, [("Nak", 2.22, False), ("tutup", 2.40, True), ("senang", 2.80, False)]),
    (4.46, [("nak", 3.46, False), ("buka", 3.52, True), ("senang", 3.88, False)]),
    (5.80, [("Dia", 4.54, False), ("span", 4.78, True), ("semua", 5.16, False)]),
    (6.95, [("Bahagian", 5.92, False), ("kepala", 6.20, True)]),
    (8.60, [("bahagian", 7.08, False), ("belakang", 7.92, True)]),
    (10.00, [("bahagian", 8.68, False), ("tepi", 9.34, True)]),
    (10.86, [("kiri", 10.12, False), ("kanan", 10.40, False)]),
    (12.20, [("dan", 10.86, False), ("bahagian", 11.14, False), ("tempat", 11.42, True), ("duduk", 11.66, True)]),
    (13.05, [("Semua", 12.24, False), ("span", 12.58, True)]),
    (14.20, [("Tapak", 13.14, True), ("kaki", 13.34, True), ("ni", 13.78, False)]),
    (15.45, [("kita", 14.32, False), ("boleh", 14.54, False), ("nak", 14.84, False), ("adjust", 15.12, True)]),
    (16.28, [("nak", 15.60, False), ("laras", 15.72, True)]),
    (17.50, [("Kita", 16.34, False), ("nak", 16.54, False), ("baring", 16.72, True), ("boleh", 17.12, False)]),
    (18.90, [("nak", 17.74, False), ("duduk", 17.92, True), ("pun", 18.22, False), ("boleh", 18.42, False)]),
    (20.20, [("Kita", 19.02, False), ("boleh", 19.26, False), ("tekan", 19.42, True), ("sini", 19.78, True)]),
    (21.50, [("kiri", 20.28, False), ("dan", 20.56, False), ("kanan", 20.92, False)]),
    (23.08, [("Dua-dua", 21.58, True), ("belah", 22.36, False), ("dia", 22.58, False), ("ada", 22.84, False)]),
    (24.45, [("Harga", 23.12, False), ("sangat", 23.52, False), ("berbaloi", 23.80, True)]),
]
HOOK = dict(end=4.45, x=20, y=20, kicker="Kerusi lipat serba guna", title="Lipat.", title_at=0.30,
            sub=[(G(("Tutup ", True), ("senang,", False)), 2.40),
                 (G(("buka ", True), ("senang.", False)), 3.52)])
LABELS = [
    (5.92, 12.20, "semua ada span"),
    (19.02, 23.06, "cara laras"),
]
HEADLINES = [
    (4.70, 5.88, G(("Semua ", False), ("span.", True))),
    (6.20, 7.04, G(("Kepala", True), (" ✓", False))),
    (7.92, 8.64, G(("Belakang", True), (" ✓", False))),
    (9.34, 11.10, G(("Tepi ", True), ("kiri kanan ✓", False))),
    (11.42, 12.30, G(("Tempat ", False), ("duduk", True), (" ✓", False))),
    (19.42, 20.24, G(("Tekan ", False), ("sini.", True))),
    (20.28, 23.06, G(("Kiri ", True), ("& ", False), ("kanan", True), (" ✓", False))),
    (23.40, 24.42, G(("Sangat ", False), ("berbaloi.", True))),
]
PANELS = [
    dict(start=13.10, end=18.98, label="tapak kaki", title=("Boleh", "laras"),
         items=[(15.12, "01", "Tapak kaki adjust"), (16.72, "02", G(("Nak ", False), ("baring", True), (" boleh", False))),
                (17.74, "03", G(("Nak ", False), ("duduk", True), (" pun boleh", False)))]),
]
CTA = dict(at=24.46, y=1150, kicker="SERBA GUNA", name=[G(("Kerusi", False)), G(("Lipat", True))],
           desc=G(("Semua span. ", False), ("Boleh baring", True), (" · duduk.", False)),
           button="Tekan beg kuning", button_at=24.78)
COVERS = [  # at = masa video ASAL
    dict(at=31.6, label="serba guna", kicker="Boleh laras", name=[G(("Kerusi", False)), G(("Lipat", True))],
         points=[G(("Boleh baring ", True), ("& duduk", False))]),
    dict(at=24.4, y=1190, label="boleh laras", kicker="Semua ada span", name=[G(("Kerusi", False)), G(("Lipat", True))],
         points=[G(("Tapak kaki ", False), ("boleh adjust", True)), G(("Baring ", True), ("& duduk", False))]),
]
