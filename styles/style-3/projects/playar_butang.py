# Playar butang baju (Drive 1sMjYoE-thcoybD9pc6mYImQoJ7p4mo5p) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v3/raw.mp4 styles/style-3/projects/playar_butang.py work/v3/hf

REMOVE = [
    (0.0, 0.44),     # "Aa"
    (5.05, 5.54),    # "aa"
    (6.95, 7.40),    # "aa"
    (12.75, 13.27),  # "Ya,"
    (15.85, 16.32),  # "okey?"
    (17.15, 20.10),  # ulangan "Berminat dengan playar berserta dia," (simpan take terakhir)
]
SRC_END = 23.9
TAIL = 0.1

# Kepala di bahagian atas frame (y ~0–25 %), produk di paras pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 17.37
HEADS = [
    dict(start=0.0, end=2.18, kicker="Set ni", title="Playar butang."),
    dict(start=2.18, end=4.32, kicker="Butang baju", title="Tercabut.", pills=[(2.88, "Baju anak · tertanggal")]),
    dict(start=4.32, end=6.90, kicker="Beli set", title="Senang.", pills=[(5.5, "Duduk kat rumah")]),
    dict(start=6.90, end=10.78, kicker="Malam-malam", title="Buat sendiri.",
         pills=[(7.5, "Santai-santai"), (9.35, "Tak payah jahit")]),
    dict(start=10.78, end=14.0, kicker="Cara guna", title="Kepit, klik.",
         pills=[(11.6, "Guna playar saja"), (12.6, "Sangat senang")]),
]
IMAGES = []   # tiada gambar produk diberi
CTA = dict(start=14.0, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v3/raw.mp4 21.4 work/v3/cover.png --style 3 --title "Playar Butang." \
#   --kicker "Tak payah jahit · Senang" --pills "Kepit & klik,Buat sendiri,Set butang baju" --pos bottom --y 1330   # teks bawah produk (dipegang paras dada)
