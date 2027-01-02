# Headlamp / lampu kepala, kepala boleh dongak-tunduk (Drive 1HIt3YWS0OuD8MdJHrrPAXyvteXGAdxZX)
# Bina: python3 -I styles/style-2/build.py work/new/raw.mp4 styles/style-2/projects/headlamp.py work/new/hf
REMOVE = [
    (0.0, 0.31),     # senyap sebelum "headlamp"
    (1.14, 2.14),    # "okey, aa"
    (7.30, 7.90),    # "okey"
    (8.37, 8.87),    # "aa" (letak, aa, pada kepala)
    (9.82, 10.36),   # "okey"
    (19.22, 19.445), # "okey" (kita tengok)
    (20.37, 21.08),  # "aa, tengok" (ulangan)
    (22.20, 23.56),  # "okey, aa" (ni mod berkelip-kelip)
    (24.66, 26.20),  # "okey, aa" (ni, tengok)
    (31.25, 32.88),  # "okey, aa" (ni yang paling terang)
]
SRC_END = 42.38
TAIL = 1.2
# BRIGHTEN: separuh akhir demo dalam gelap – cerah sikit sahaja supaya tompok cahaya tak pudar
BRIGHTEN = {"exposure": 0.15, "shadows": 0.25, "blacks": 0.05}

# --- overlay, masa ikut video SELEPAS dipotong
END = 31.32
CAPTION_Y = 655
CAPTION_YS = [(0, 655), (13.0, 760), (15.60, 950), (25.79, 645)]   # demo suluh: antara tompok cahaya dan lampu di tangan

CAPTIONS = [
    (0.83, [("Headlamp,", 0.15, "box")]),
    (2.03, [("geng-geng", 0.83, ""), ("outdoor,", 1.23, "serif")]),
    (3.27, [("geng-geng", 2.03, ""), ("memancing,", 2.30, "serif")]),
    (4.63, [("sangat", 3.27, ""), ("sesuai", 3.60, "box"), ("lampu", 3.95, ""), ("ni.", 4.25, "")]),
    (6.03, [("Ataupun", 4.63, ""), ("geng-geng", 4.93, ""), ("cycling.", 5.35, "serif")]),
    (7.47, [("Letak", 6.03, ""), ("pada", 6.49, ""), ("kepala.", 6.91, "box")]),
    (8.97, [("Boleh", 7.47, ""), ("nak", 7.85, ""), ("dongak", 8.02, "box"), ("ke atas,", 8.40, "")]),
    (10.87, [("boleh", 8.97, ""), ("nak", 9.40, ""), ("tunduk", 9.63, "box"), ("ke bawah.", 10.05, "")]),
    (11.78, [("Sekarang", 10.87, ""), ("kita", 11.28, ""), ("tengok", 11.48, "")]),
    (13.10, [("cahaya", 11.78, "box"), ("kat", 12.05, ""), ("tempat", 12.19, ""), ("gelap.", 12.47, "serif")]),
    (14.25, [("Sekarang", 13.10, ""), ("aku", 13.45, ""), ("nak", 13.62, ""), ("suluh", 13.83, "box")]),
    (15.60, [("kat dalam", 14.25, ""), ("bilik", 14.70, ""), ("anak", 15.00, ""), ("aku.", 15.35, "")]),
    (16.45, [("Kita", 15.60, ""), ("tengok.", 15.77, "")]),
    (17.68, [("Memang", 16.45, ""), ("sangat", 16.92, ""), ("terang.", 17.27, "box")]),
    (18.81, [("Ni", 17.68, ""), ("mod", 17.92, ""), ("berkelip-kelip.", 18.07, "serif")]),
    (19.57, [("Ni,", 18.81, ""), ("tengok.", 19.12, "")]),
    (20.25, [("Mod", 19.57, ""), ("pertama,", 19.74, "box")]),
    (21.55, [("mod", 20.25, ""), ("kedua", 20.45, "box"), ("malap", 20.82, ""), ("sikit,", 21.11, "")]),
    (23.23, [("mod", 21.55, ""), ("ketiga", 21.79, "box"), ("lagi", 22.51, ""), ("malap.", 22.80, "")]),
    (24.81, [("Ni", 23.23, ""), ("yang", 23.72, ""), ("paling", 23.95, ""), ("terang.", 24.27, "box")]),
    (25.76, [("Berkelip-kelip", 24.81, "serif")]),
    (27.67, [("Design", 25.79, ""), ("pun", 26.17, ""), ("sangat", 26.65, ""), ("menarik.", 26.97, "serif")]),
    (29.50, [("Berminat", 27.69, ""), ("dengan", 28.07, ""), ("lampu kepala", 28.52, "box"), ("ni,", 29.24, "")]),
    (31.32, [("dapatkan", 29.50, ""), ("di", 29.94, ""), ("beg kuning.", 30.04, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **headlamp**", x=350, y=1352)

CARDS = [
    dict(kind="check", start=0.83, end=6.03, kicker="01 · SESUAI", title="Sangat *sesuai*",
         items=[("Geng outdoor", 1.23), ("Geng memancing", 2.30), ("Geng cycling", 5.35)]),
    dict(kind="check", start=6.03, end=10.87, kicker="02 · LARAS", title="Dongak & *tunduk*",
         items=[("Letak pada kepala", 6.91), ("Dongak ke atas", 8.02), ("Tunduk ke bawah", 9.63)]),
    dict(kind="check", start=10.87, end=17.68, kicker="03 · TERANG", title="Sangat *terang*",
         items=[("Tempat gelap", 12.47), ("Suluh dalam bilik", 14.70), ("Memang sangat terang", 17.27)]),
    dict(kind="check", start=17.68, end=23.23, kicker="04 · MOD", title="Mod *cahaya*",
         items=[("Berkelip-kelip", 18.07), ("Mod kedua, malap sikit", 20.82), ("Mod ketiga, lagi malap", 22.80)]),
    dict(kind="check", start=23.23, end=25.79, kicker="05 · KUASA", title="Paling *terang*",
         items=[("Paling terang", 24.27), ("Berkelip-kelip", 24.81)]),
]
RAIL = dict(start=0.83, end=25.79, steps=[(0.83, "Sesuai"), (6.03, "Laras"), (10.87, "Terang"), (17.68, "Mod"), (23.23, "Kuasa")])
CTA = dict(start=25.79, button_at=29.02, button="Tekan *beg kuning*",
           items=["Sangat terang", "Dongak & tunduk", "Beberapa mod cahaya", "Design sangat menarik"])
# Cover: python3 -I tools/cover/make_cover.py work/new/raw.mp4 3.0 work/new/headlamp_cover.png --style 2 --kicker "outdoor · memancing · cycling" \
#   --title "Headlamp *terang*" --pills "Sangat terang,Dongak & tunduk,Mod cahaya" --y 1340   # berdiri, lampu di pinggang → kad bawah tangan
