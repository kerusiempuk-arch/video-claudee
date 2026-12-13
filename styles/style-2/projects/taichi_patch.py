# Tai Chi Wellness Patch (Drive 1IRgmfr6rCeNjoQ8iI92D3UFPMAjqMJ5S)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (5.60, 6.36),   # "okey" selepas "Patch"
    (12.55, 13.62), # "okey, aa" selepas "baru buka"
    (15.77, 16.69), # "okey" + blob selepas "lemah-lemah tu"
]
SRC_END = 23.2
TAIL = 1.2
AUDIO_END = 22.66

# --- overlay, masa ikut video SELEPAS dipotong
END = 20.04
CAPTION_Y = 460   # muka rendah (~600–900) & produk paras dada (~940–1200) – kapsyen atas kepala supaya tak tutup muka/produk
# CARD_TOP = 1500

CAPTIONS = [
    (1.31, [("Kepada", 0.02, ""), ("kawan", 0.46, ""), ("lelaki", 0.85, "box")]),
    (3.15, [("yang", 1.31, ""), ("rasa", 1.62, ""), ("lemah", 1.98, "serif"), ("tu,", 2.57, "")]),
    (4.00, [("cuba", 3.20, ""), ("ini,", 3.54, "box")]),
    (5.57, [("Tai Chi", 4.01, ""), ("Wellness", 4.55, "serif"), ("Patch.", 5.25, "box")]),
    (7.00, [("Cara", 5.62, ""), ("penggunaannya,", 5.92, "box")]),
    (8.45, [("tampal", 7.00, ""), ("kat", 7.48, ""), ("bahagian", 7.80, "")]),
    (9.15, [("pinggang", 8.45, "serif"), ("ni.", 8.80, "")]),
    (10.36, [("Sebelum", 9.15, ""), ("tidur", 9.58, ""), ("malam,", 9.93, "serif")]),
    (11.76, [("bangun", 10.36, ""), ("tidur,", 10.76, ""), ("baru", 11.21, ""), ("buka.", 11.41, "box")]),
    (12.51, [("Sebelum", 11.79, ""), ("ni,", 12.20, "")]),
    (13.93, [("dah", 12.51, ""), ("rasa", 12.66, ""), ("lemah-lemah", 13.11, "serif"), ("tu,", 13.74, "")]),
    (16.00, [("nak", 13.93, ""), ("bersama", 14.42, "box"), ("apa,", 15.17, "")]),
    (17.93, [("malah", 16.82, ""), ("tak", 17.09, ""), ("boleh", 17.29, ""), ("buat", 17.59, "")]),
    (18.74, [("kerja", 17.93, "box"), ("meh.", 18.29, "")]),
    (20.04, [("Mulalah", 18.74, ""), ("balik", 19.04, "serif"), ("ni.", 19.29, "")]),
]

HOOK = dict(start=0.15, end=3.10, text="review **Tai Chi patch**", x=350, y=1300)  # muka/produk rendah – hook atas kaki

CARDS = [
    dict(kind="icon", start=3.15, end=5.60, kicker="CUBA INI", title="Tai Chi *Wellness*", icon="star"),
    dict(kind="check", start=5.62, end=11.76, kicker="01 · CARA GUNA", title="Tampal *pinggang*",
         items=[("Tampal di pinggang", 7.00), ("Sebelum tidur malam", 9.15), ("Bangun tidur, buka", 10.36)]),
    dict(kind="icon", start=11.79, end=16.70, kicker="02 · SEBELUM NI", title="Rasa *lemah*", icon="bolt"),
]
RAIL = dict(start=5.62, end=16.70, steps=[(5.62, "Cara guna"), (11.79, "Sebelum ni")])
CTA = dict(start=16.75, button_at=17.84,  # klip habis terus selepas ayat terakhir – CTA mula awal supaya senarai >= 2 s
           button="Tekan *beg kuning*", items=["Tampal di pinggang", "Pakai sebelum tidur", "Buka bila bangun"])
