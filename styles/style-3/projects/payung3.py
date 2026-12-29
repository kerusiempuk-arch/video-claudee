# Payung auto pemegang cangkuk (Drive 1OJmyRW7oIIxDO-0_E4tYtewI-fMOMa3M) — Style 3
# Plat kereta di latar (perak 0–2.8 s, biru 1.5–7 s & 43–47.5 s) dikaburkan dulu:
#   python -I styles/style-3/projects/payung3_tools/blur_plate_tm.py work/payung3/raw.mp4 work/payung3/rawb.mp4 work/payung3/tm.log 1.4,322,939,33,12,0,2.36
# Bina: python3 -I styles/style-3/build.py work/payung3/rawb.mp4 styles/style-3/projects/payung3.py work/payung3/hf
#   lepas tu: bash styles/style-3/projects/payung3_tools/naik_tajuk.sh work/payung3/hf   (tajuk 9 &10 naik + pudar suara hujung 0.4 → 0.05 s)

REMOVE = [
    (0.00, 0.48),    # bunyi sebelum "musim hujan"
    (4.85, 5.47),    # "okey" sebelum "bukan setakat hujan"
    (8.25, 9.00),    # "okey, aa" sebelum "ada sebuah"
    (21.50, 23.47),  # "aa" selepas "berlipat dengan sendiri payung ni"
    (26.86, 28.60),  # "aa" selepas "kita ikat aja"
    (46.20, 46.82),  # "klik beg" pertama (diulang)
]
SRC_END = 47.64      # "…klik beg kuning" habis 47.50 + ruang supaya pudar suara tak kena "kuning" (owner: "beg kuning terputus")
TAIL = 0.14

# Kepala di atas frame (y ~10–30 %) → tajuk di BAWAH (sama macam projects/payung.py).
POSITION = "bottom"

END = 38.14
HEADS = [
    dict(start=0.0, end=4.38, kicker="Musim hujan", title="Sangat sesuai.",
         pills=[(2.95, "Payung macam ni")]),
    dict(start=4.38, end=7.16, kicker="Bukan setakat hujan", title="Panas pun boleh.",
         pills=[(4.90, "Hujan"), (5.60, "Panas")]),
    dict(start=7.16, end=10.74, kicker="Ada sebuah", title="Letak siap-siap.",
         pills=[(8.35, "Kat rumah"), (9.30, "Kat kereta")]),
    dict(start=10.74, end=12.28, kicker="Payung ni", title="Lain pada lain."),
    dict(start=12.28, end=14.98, kicker="Setiap jejari", title="Ada spring."),
    dict(start=14.98, end=19.00, kicker="Tengok aku tutup", title="Lipat sendiri.",
         pills=[(16.95, "Tutup · terus berlipat")]),
    dict(start=19.00, end=21.94, kicker="Kemudian", title="Ikat tali saja."),
    dict(start=21.94, end=25.95, kicker="Terus kemas", title="Sangat mudah.",
         pills=[(24.00, "Senang buka"), (24.50, "Senang kemas")]),
    dict(start=25.95, end=28.25, kicker="Pemegang lain", title="Ada cangkuk."),
    # 28.25–29.75: tiada tajuk — close-up cangkuk dibiar nampak penuh
    dict(start=29.75, end=33.16, kicker="Lepas guna", title="Sangkut saja.",
         pills=[(30.75, "Boleh gantung"), (31.75, "Tak jatuh")]),
    dict(start=33.16, end=35.28, kicker="Pemegang dia", title="Sangat selesa."),
]
IMAGES = [  # listing payung yang owner pernah hantar (styles/style-1/projects/payung_auto_assets/asal/2)
    dict(src="work/payung3/img/cara.jpg", start=24.00, end=25.40),   # "nak buka senang, nak kemas pun senang" → Cara Penggunaan Payung
]
CTA = dict(start=35.28, text="Beli di beg kuning")   # "Berminat dengan payung auto ni, klik beg kuning"
# Cover: python3 -I tools/cover/make_cover.py work/payung3/rawb.mp4 35.4 work/payung3/cover.png --style 3 --title "Payung Auto." \
#   --kicker "Ada cangkuk · Lipat sendiri" --pills "Hujan · Panas,Senang kemas,Pemegang selesa" --pos bottom --y 700
#   (teks di dada, antara muka dan pemegang cangkuk di pinggang)
