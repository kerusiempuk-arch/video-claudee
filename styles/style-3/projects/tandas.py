# Portable toilet (Drive 1PVDIFHSMIVHY6UNMrV5BhwezLwDPg4os) — Style 3 (produk sama pernah: style-3 potty.py, style-1 toilet.py, style-4 portable_toilet.py)
# Bina: python3 -I styles/style-3/build.py work/v3new/raw.mp4 styles/style-3/projects/tandas.py work/v3new/hf

REMOVE = [
    (0.0, 1.95),     # bunyi / "eh" sebelum "Portable toilet"
    (9.79, 12.30),   # "okay, aa" + "ba…" (sebutan tak habis sebelum "boleh dibawa", owner minta buang)
    (20.50, 20.76),  # "aa"
    (21.71, 22.08),  # "aa"
    (25.50, 26.13),  # "okay, aa"
    (34.45, 36.00),  # "okay, aa" (blob 34.29–34.38 = hujung "kotoran", simpan)
]
SRC_END = 40.72      # tamat terus selepas "…klik beg kuning ni"
TAIL = 0.1

# Kepala di bahagian atas frame (y ~5–25 %), produk di paras lutut → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 31.67
HEADS = [
    dict(start=0.0, end=7.30, kicker="Portable toilet", title="Untuk siapa.",
         pills=[(1.95, "Orang uzur"), (3.13, "Orang tua"), (3.74, "Sakit lutut"),
                (4.99, "Isteri mengandung"), (6.03, "Baru bersalin")]),
    dict(start=7.30, end=12.80, kicker="Ke mana-mana", title="Boleh bawa.",
         pills=[(9.06, "Letak dalam kereta"), (10.25, "Balik kampung"), (11.21, "Pergi rumah orang")]),
    dict(start=12.80, end=15.10, kicker="Boleh buka", title="Satu-satu."),
    dict(start=15.10, end=19.70, kicker="Dia ada", title="Lengkap.",
         pills=[(15.15, "Baldi"), (16.25, "Tempat sandar"), (17.15, "Tempat tangan"), (18.47, "Tempat tisu")]),
    dict(start=19.70, end=23.05, kicker="Baldi", title="Ikut suka.",
         pills=[(19.75, "Nak guna · boleh"), (21.41, "Tak guna · boleh")]),
    dict(start=23.05, end=27.85, kicker="Kalau guna baldi", title="Sarung plastik.",
         pills=[(25.16, "Senang nak cuci")]),
    # "Harga sangat berbaloi" (29.58) — tajuk mula awal sedikit (jeda selepas "kotoran") supaya CTA >= 2 s
    dict(start=27.85, end=29.45, kicker="Harga", title="Berbaloi."),
]
IMAGES = [  # screenshot listing owner (crop-listing.py) — 3 daripada 9, hanya yang footage tak tunjuk
    dict(src="work/v3new/img/p1c.jpg", start=2.0, end=3.4),    # 1/9 produk (logo kedai di bucu dipotong) – "orang keuzuran"
    dict(src="work/v3new/img/p6.jpg", start=4.99, end=6.4),    # 6/9 orang duduk + pemegang – "isteri mengandung, baru bersalin"
    dict(src="work/v3new/img/p8.jpg", start=24.05, end=25.45),   # 8/9 beg sampah – "sarung plastik dulu" (footage tak tunjuk plastik)
]
# Tak guna: 7/9 baldi, 4/9 & 5/9 tisu/penutup (footage dah tunjuk); 2/9 150kg, 3/9 & 9/9 warranty/delivery (tak disebut)
# Cover: python3 -I tools/cover/make_cover.py work/v3new/raw.mp4 39.1 work/v3new/cover.png --style 3 --title "Portable Toilet." \
#   --kicker "Boleh bawa · Ada baldi" --pills "Tempat tangan,Tempat sandar,Tempat tisu" --pos bottom --y 380   # kepala atas, produk dipegang di pinggang (--y 600 tutup penutup)
# CTA mula pada "berbaloi" (footage tamat terus selepas "klik beg kuning ni") → butang ~2.2 s
CTA = dict(start=29.45, text="Beli di beg kuning")
