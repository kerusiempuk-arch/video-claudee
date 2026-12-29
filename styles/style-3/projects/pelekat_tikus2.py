# Pelekat tikus (papan gam) — 10 pieces satu pek, tepi sawah (Drive 1DcSy5Tg4Sp8Il7Q8X_HtWYdhFJPxsCXY) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/pelekat_tikus2.py work/v1/hf
REMOVE = [
    (3.20, 3.60),    # "aa" sebelum "ini pelekat dia"
    (4.86, 5.28),    # "aa"
    (8.45, 9.24),    # "okey"
    (12.25, 13.36),  # "okey, tengok" (tergantung)
    (15.86, 16.05),  # "okey"
    (17.95, 21.39),  # tunduk letak pek + "aa"
    (24.66, 25.29),  # "okey"
    (30.12, 39.28),  # CTA pertama + ulangan (guna yang terakhir)
]
SRC_END = 42.75
TAIL = 0.1
# Berdiri: muka di atas, produk di tengah → tajuk di bawah (y 1240). Duduk buka papan gam: papan di bawah →
# tajuk "Sangat kuat / Laluan tikus / Terus melekat" + CTA di paras dada (POST di bawah, jalan SELEPAS build).
POSITION = "bottom"
END = 26.08
HEADS = [
    dict(start=0.0, end=3.2, kicker="Nak tangkap tikus", title="Susah."),
    dict(start=3.2, end=7.32, kicker="Penyelesaian", title="Pelekat tikus.", pills=[(5.6, "Letak di laluan dia")]),
    dict(start=7.32, end=10.33, kicker="Tikus datang", title="Melekat.", pills=[(8.6, "Lalu atas ni")]),
    dict(start=10.33, end=12.83, kicker="Satu pek", big=[(10.45, "10")], sub="pieces."),
    dict(start=12.83, end=14.73, kicker="Kita tengok", title="Dalam dia."),
    dict(start=14.73, end=16.5, kicker="Buka ni", title="Bergetah."),
    dict(start=16.5, end=18.0, kicker="Getah dia", title="Sangat kuat."),
    dict(start=18.0, end=20.31, kicker="Letak di", title="Laluan tikus."),
    dict(start=20.31, end=22.87, kicker="Dia datang", title="Terus melekat.", pills=[(21.06, "Dia pijak")]),
]
IMAGES = [   # gambar listing (assets/products/pelekat_tikus); tiada kad masa gam ditunjuk depan kamera
    dict(src="assets/products/pelekat_tikus/listing/9_pek_produk.jpg", start=3.3, end=4.7),   # "ini pelekat dia"
    dict(src="assets/products/pelekat_tikus/crop/getah.jpg", start=8.8, end=10.2),            # "dia akan melekat" (owner: getah, bukan gambar tikus)
    dict(src="assets/products/pelekat_tikus/crop/10pcs.jpg", start=11.4, end=12.8),           # "sepuluh pieces"
]
CTA = dict(start=22.87, text="Beli di beg kuning", y=960)
# POST: python3 -I styles/style-3/projects/pelekat_tikus2.py work/v1/hf     (tajuk 2 ke y 1330 bawah pek; tajuk 7–9 ke paras dada y 640)
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 38.1 work/v1/cover.png --style 3 --title "Pelekat Tikus." \
#   --kicker "Satu pek · 10 pieces" --pills "Bergetah,Sangat kuat,Letak di laluan tikus" --pos bottom --y 1300
if __name__ == "__main__":
    import glob, sys
    for n, y in {1: 1330, 6: 640, 7: 640, 8: 640}.items():
        hit = [f for f in glob.glob(sys.argv[1] + "/**/*.html", recursive=True)
               if HEADS[n]["title"] in open(f).read() and "top:1240px" in open(f).read()]
        for f in hit:
            t = open(f).read()
            open(f, "w").write(t.replace("top:1240px", f"top:{y}px"))
        print(HEADS[n]["title"], hit)
