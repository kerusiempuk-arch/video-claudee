# Kepala pengisi angin tayar + meter jarum (Drive 1TApQ2pUgoD42oSBp_SgrS4cmJeGXOYdB)
# Cover: make_cover.py raw.mp4 3.0 --style 2 --kicker "GAUGE · ISI ANGIN TAYAR" --title "Gauge *tayar*" --pills "Meter jarum,Heavy duty" --y 560
REMOVE = [
    (0.00, 1.05),   # "Helo" – owner: mula dengan "Gauge"
    (11.78, 13.70), # "kita beli online" (ulangan pertama) – ambil "kita beli online tu"
    (14.92, 15.45), # "okey"
    (16.19, 16.88), # "okey"
    (20.22, 20.66), # "okey" (20.00–20.20 = hujung "duty", kekal – owner: heavy duty sebut tak habis)
    (28.59, 30.47), # "okey, aa"
]
SRC_END = 34.30       # hujung klip
AUDIO_END = 33.32     # bisukan "ni" selepas "beg kuning"
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 27.11
CAPTION_Y = 655

CAPTIONS = [
    (0.44, [("Gauge,", 0.05, "box")]),
    (1.55, [("ataupun", 0.44, ""), ("kepala", 1.04, "serif")]),
    (3.19, [("untuk", 1.55, ""), ("nak", 2.00, ""), ("isi", 2.30, ""), ("angin,", 2.60, "serif")]),
    (4.29, [("hujung", 3.19, ""), ("pada", 3.62, ""), ("klip.", 3.91, "box")]),
    (5.50, [("Sini", 4.29, ""), ("ada", 4.58, ""), ("picu", 4.82, "serif"), ("dia,", 5.16, "")]),
    (6.58, [("kita", 5.50, ""), ("sambung", 5.87, ""), ("pada", 6.28, "")]),
    (7.66, [("kompresor", 6.58, "box")]),
    (9.57, [("ataupun", 7.66, ""), ("pengisi", 8.57, ""), ("angin", 9.10, "box")]),
    (11.25, [("yang", 9.57, ""), ("kita", 9.73, ""), ("beli", 9.90, ""), ("online", 10.40, "box")]),
    (12.21, [("tu,", 11.25, ""), ("terus", 11.49, ""), ("guna.", 11.85, "serif")]),
    (13.80, [("Sini", 12.21, ""), ("ada", 12.50, ""), ("meter", 12.80, "box"), ("jarum", 13.30, "")]),
    (15.49, [("lagi,", 13.80, ""), ("heavy duty.", 14.20, "serif")]),
    (16.31, [("Bukan", 15.49, ""), ("setakat", 15.80, "")]),
    (17.66, [("isi", 16.31, ""), ("angin", 16.58, ""), ("basikal,", 17.03, "box")]),
    (18.46, [("menggunakan", 17.66, ""), ("ni,", 18.22, "")]),
    (19.59, [("angin", 18.46, ""), ("motor", 18.70, "box"), ("pun boleh,", 19.02, "")]),
    (20.69, [("angin", 19.59, ""), ("kereta", 19.89, "box"), ("boleh,", 20.27, "")]),
    (21.90, [("angin", 20.69, ""), ("lori", 21.06, "box"), ("pun boleh.", 21.42, "")]),
    (22.86, [("Semua", 21.90, ""), ("jenis", 22.19, ""), ("tayar", 22.42, "box")]),
    (23.32, [("pun boleh.", 22.86, "")]),
    (24.62, [("Sangat", 23.32, ""), ("berkualiti", 23.62, "serif"), ("barangnya.", 24.14, "")]),
    (25.32, [("Berminat,", 24.62, ""), ("klik", 24.99, "")]),
    (26.22, [("beg kuning.", 25.32, "serif")]),
]

HOOK = dict(start=0.15, end=2.6, text="review **gauge tayar**", x=350, y=860)

CARDS = [
    dict(kind="check", start=3.19, end=5.50, kicker="01 · KEPALA", title="Klip & *picu*",
         items=[("Hujung klip", 3.91), ("Ada picu", 4.82)]),
    dict(kind="check", start=5.50, end=12.21, kicker="02 · SAMBUNG", title="Terus *guna*",
         items=[("Kompresor", 6.58), ("Pengisi angin online", 9.10), ("Terus guna", 11.49)]),
    dict(kind="check", start=12.21, end=15.49, kicker="03 · METER", title="Meter *jarum*",
         items=[("Meter jarum", 12.80), ("Heavy duty", 14.20)]),
    dict(kind="check", start=15.49, end=21.90, kicker="04 · SESUAI", title="Pelbagai *tayar*",
         items=[("Basikal", 17.03), ("Motor", 18.70), ("Kereta", 19.89), ("Lori", 21.06)]),
]
RAIL = dict(start=3.19, end=21.90, steps=[(3.19, "Kepala"), (5.50, "Sambung"), (12.21, "Meter"), (15.49, "Sesuai")])
CTA = dict(start=21.90, button_at=24.91,  # video habis terus selepas "beg kuning" – CTA mula pada "Semua jenis tayar"
           button="Tekan *beg kuning*",
           items=["Hujung klip, ada picu", "Meter jarum, heavy duty", "Sangat berkualiti", "Semua jenis tayar"])
