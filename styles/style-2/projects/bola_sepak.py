# Bola sepak (Drive 12vvAJAQmKKh7MBbdBspLwoRhT4SRdXhQ)
# RAW = raw_fix.mp4: "dapatkan di beg kuning" tenggelam dalam angin; VOICE_BOOST tak terkena pada ~3 s terakhir klip (bingkai akhir loudnorm),
# jadi dikuatkan dahulu: ffmpeg -i raw.mp4 -c:v copy -af "aresample=48000,asetnsamples=n=240,highpass=f=200:enable='between(t,16.08,17.7)',
#   volume=18dB:enable='between(t,16.10,16.62)',volume=14dB:enable='between(t,16.62,17.7)'" -c:a aac -b:a 192k raw_fix.mp4
# Cover: make_cover.py raw.mp4 16.0 --style 2 --kicker "UNTUK ANAK · BERIADAH" --title "Bola *sepak*" --pills "Corak menarik,Main sama-sama,Harga berbaloi" --y 1350
# Berdiri luar rumah, bola (belum dipam) paras pinggang, dagu ~500–600 px
REMOVE = [
    (2.53, 2.83),    # "aa" sebelum "belum pam"
    (3.83, 4.73),    # "aku" pertama (ulang) + bunyi angin
    (7.54, 7.90),    # "aa" sebelum "bermain"
    (9.33, 10.26),   # "okey, aa" sebelum "corak"
    (11.44, 11.86),  # "okey" sebelum "harga"
    (13.84, 14.33),  # "aa" sebelum "berminat"
]
SRC_END = 17.63       # klip asal habis terus selepas "beg kuning"
TAIL = 1.2
AUDIO_END = 17.20     # selepas "kuning" (habis ~17.05) tinggal bunyi angin sahaja
BRIGHTEN = {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05}  # muka teduh, purata ~110, bola putih

# --- overlay, masa ikut video SELEPAS dipotong
END = 14.23
CAPTION_Y = 655
CAPTIONS = [
    (0.88, [("Bola", 0.06, ""), ("sepak", 0.39, "box")]),
    (1.90, [("aku", 0.90, ""), ("baru", 1.15, ""), ("dapat,", 1.45, "serif")]),
    (2.50, [("bola", 1.95, ""), ("ni", 2.31, "")]),
    (3.50, [("belum", 2.56, ""), ("pam", 2.97, "box"), ("lagi.", 3.16, "")]),
    (4.30, [("Aku", 3.58, ""), ("beli", 3.87, ""), ("ni", 4.11, "")]),
    (5.16, [("nak", 4.20, ""), ("bagikan", 4.35, ""), ("anak aku", 4.68, "box")]),
    (6.30, [("untuk", 5.20, ""), ("dia", 5.57, ""), ("beriadah,", 5.77, "serif")]),
    (7.76, [("bermain", 6.37, ""), ("sama-sama.", 6.84, "box")]),
    (8.95, [("Corak", 7.81, "box"), ("sangat", 8.17, ""), ("menarik.", 8.51, "serif")]),
    (9.72, [("Harga", 9.01, "box"), ("pun", 9.46, "")]),
    (10.90, [("memang", 9.76, ""), ("sangat", 10.03, ""), ("berbaloi.", 10.36, "serif")]),
    (11.68, [("Berminat", 10.96, ""), ("dengan", 11.28, "")]),
    (12.74, [("bola", 11.72, ""), ("sepak", 12.02, "box"), ("ni,", 12.50, "")]),
    (13.22, [("dapatkan", 12.79, ""), ("di", 13.16, "")]),
    (14.23, [("beg kuning.", 13.26, "serif")]),
]
HOOK = dict(start=0.15, end=3.45, text="review **bola sepak**", x=350, y=860)
CARDS = [
    dict(kind="check", start=0.90, end=3.50, kicker="BARU DAPAT", title="Belum *pam lagi*",
         items=[("Bola baru dapat", 1.45), ("Belum pam lagi", 2.97)]),
    dict(kind="check", start=3.55, end=7.72, kicker="01 · UNTUK ANAK", title="Main *sama-sama*",
         items=[("Beriadah", 5.77), ("Bermain sama-sama", 6.84)]),
    dict(kind="icon", start=7.76, end=9.46, kicker="02 · CORAK", title="Sangat *menarik*", icon="star"),
]
RAIL = dict(start=3.55, end=9.46, steps=[(3.55, "Anak"), (7.76, "Corak")])
CTA = dict(start=9.46, button_at=10.96,  # mula di tengah ayat harga: klip pendek, senarai CTA perlu >= 2 s
           button="Tekan *beg kuning*",
           items=["Untuk anak beriadah", "Corak sangat menarik", "Harga sangat berbaloi"])
