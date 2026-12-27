# Jag air Tyeso 2,500 ml (Drive 1jNw4Mqq0sxNTkBDkKkTeIg2hQblJyEiH)
REMOVE = [
    (0.0, 0.30),    # sebelum jag mula tumbang
    (1.05, 1.55),   # jag dah jatuh, senyap sebelum "Terbalik"
]
VOICE_BOOST = [(0.0, 1.60, -80), (1.62, 1.80, 8)]  # bisukan "ah" (0.53) + bunyi jag jatuh; aksi jag tumbang kekal (hook); "ter-" perlahan
SRC_END = 22.30
TAIL = 1.2
AUDIO_END = 21.40   # bunyi lain selepas "kuning" (21.69)
# --- overlay, masa ikut video SELEPAS dipotong
END = 19.35
CAPTION_Y = 660   # bawah mulut; tak rapat dengan senarai CTA (top 760)

CAPTIONS = [
    (1.75, [("Terbalik,", 0.80, "box")]),
    (3.05, [("air", 1.79, ""), ("tak", 2.14, ""), ("keluar.", 2.32, "serif")]),
    (4.24, [("Kalau", 3.07, ""), ("air", 3.32, ""), ("nak", 3.51, ""), ("keluar,", 3.70, "")]),
    (5.15, [("kita", 4.24, ""), ("nak", 4.50, ""), ("tuang,", 4.68, "serif")]),
    (6.22, [("kita", 5.17, ""), ("tekan", 5.48, "box"), ("picu,", 5.85, "box")]),
    (7.35, [("baru", 6.24, ""), ("air", 6.47, ""), ("keluar.", 6.66, "serif")]),
    (8.46, [("Jag", 7.38, "box"), ("air", 7.65, "box"), ("ataupun", 7.80, "")]),
    (10.45, [("teko", 8.48, ""), ("daripada", 8.87, ""), ("Tyeso.", 9.72, "serif")]),
    (11.17, [("Desain", 10.48, "serif"), ("itu", 11.05, "")]),
    (12.05, [("sangat", 11.19, ""), ("menarik.", 11.42, "box")]),
    (13.02, [("Saiz", 12.09, ""), ("besar,", 12.48, "serif")]),
    (14.65, [("2,500 ml.", 13.04, "box")]),
    (15.78, [("Berminat", 14.70, ""), ("dengan", 15.17, "")]),
    (17.58, [("jag air", 15.80, "box"), ("daripada", 16.48, ""), ("Tyeso", 16.80, "serif"), ("ini,", 17.22, "")]),
    (19.35, [("klik", 17.62, ""), ("beg kuning.", 17.78, "box")]),
]

HOOK = dict(start=0.15, end=2.4, text="review **jag air Tyeso**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.15, end=3.07, kicker="01 · TERBALIK", title="Air *tak keluar*",
         items=[("Jag terbalik", 0.80), ("Air tak keluar", 2.32)]),
    dict(kind="check", start=3.07, end=7.35, kicker="02 · PICU", title="Tekan, *baru keluar*",
         items=[("Nak tuang", 4.68), ("Tekan picu", 5.48), ("Air keluar", 6.66)]),
    dict(kind="icon", start=7.35, end=12.05, kicker="03 · DESAIN", title="Sangat *menarik*", icon="star"),
    dict(kind="icon", start=12.05, end=14.65, kicker="04 · SAIZ BESAR", title="2,500 *ml*", icon="tag"),
]
RAIL = dict(start=0.15, end=14.65, steps=[(0.15, "Terbalik"), (3.07, "Tekan picu"), (7.35, "Desain"), (12.05, "Saiz")])
CTA = dict(start=14.65, button_at=17.15, button="Tekan *beg kuning*",
           items=["Terbalik, air tak keluar", "Tekan picu, baru keluar", "Saiz besar 2,500 ml"])
EXTRA_SFX = [(0.45, "pop", 0.5)]   # jag jatuh ke meja
# Cover: python3 -I tools/cover/make_cover.py work/jag_tyeso/raw.mp4 15.6 work/jag_tyeso/cover.png --style 2 --kicker "2,500 ml · saiz besar" --title "Jag air *Tyeso*" --pills "Terbalik tak keluar,Tekan picu,Desain menarik" --y 1400
