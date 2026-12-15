# Paip singki hitam fleksibel (Drive 1WmTATrorJ3gXSZZFa5DSbVbUjqKuXNWX) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1WmT/raw.mp4 styles/style-3/projects/paip_singki2.py work/v1WmT/hf

REMOVE = [
    (1.38, 1.63),    # "aa" (selepas "Paip singki" — "-ki" habis 1.35, dikekalkan)
    (3.31, 3.97),    # "okay"
    (10.42, 10.66),  # "aa"
    (13.72, 15.18),  # "okay, aa" (sebelum "ada dua jenis")
    (19.88, 20.78),  # "aa" (selepas "boleh laras")
]
SRC_END = 27.72      # selepas "…beg kuning ni"
TAIL = 0.1

# Kepala di jalur tajuk atas (y ~10–30 %), paip dipegang paras dada–pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 21.53
HEADS = [
    dict(start=0.0, end=3.06, kicker="Kat dapur", title="Paip singki.", pills=[(1.41, "Tengok · Ada dua")]),
    dict(start=3.06, end=11.86, kicker="Ada butang", title="Tukar air.",
         pills=[(6.75, "Lubang tengah"), (7.95, "Semua lubang"), (9.68, "Tekan sini")]),
    dict(start=11.86, end=14.63, kicker="Pilihan", title="Dua jenis.", pills=[(13.11, "Tiang · Dinding")]),
    dict(start=14.63, end=17.61, kicker="Boleh laras", title="Pusing.", pills=[(15.47, "Ke mana-mana")]),
]
IMAGES = []   # tiada screenshot listing lagi — minta owner
CTA = dict(start=17.61, text="Beli di beg kuning")   # mula pada "agak sangat berbaloi" (dari "berminat" CTA cuma 2.0 s)
