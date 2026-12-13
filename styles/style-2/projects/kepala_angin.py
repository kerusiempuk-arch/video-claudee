# Kepala pengisi angin tayar + meter jarum (Drive 1TApQ2pUgoD42oSBp_SgrS4cmJeGXOYdB)
REMOVE = [
    (0.00, 1.05),   # "Helo" – owner: mula dengan "Gauge"
    (11.78, 13.70), # "kita beli online" (ulangan pertama) – ambil "kita beli online tu"
    (14.92, 15.45), # "okey"
    (16.19, 16.88), # "okey"
    (19.85, 20.66), # "okey"
    (28.59, 30.47), # "okey, aa"
]
SRC_END = 34.30       # hujung klip
AUDIO_END = 33.32     # bisukan "ni" selepas "beg kuning"
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 26.74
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
    (15.12, [("lagi,", 13.80, ""), ("heavy duty.", 14.20, "serif")]),
    (15.94, [("Bukan", 15.12, ""), ("setakat", 15.43, "")]),
    (17.29, [("isi", 15.94, ""), ("angin", 16.21, ""), ("basikal,", 16.66, "box")]),
    (18.09, [("menggunakan", 17.29, ""), ("ni,", 17.85, "")]),
    (19.22, [("angin", 18.09, ""), ("motor", 18.33, "box"), ("pun boleh,", 18.65, "")]),
    (20.32, [("angin", 19.22, ""), ("kereta", 19.52, "box"), ("boleh,", 19.90, "")]),
    (21.53, [("angin", 20.32, ""), ("lori", 20.69, "box"), ("pun boleh.", 21.05, "")]),
    (22.49, [("Semua", 21.53, ""), ("jenis", 21.82, ""), ("tayar", 22.05, "box")]),
    (22.95, [("pun boleh.", 22.49, "")]),
    (24.25, [("Sangat", 22.95, ""), ("berkualiti", 23.25, "serif"), ("barangnya.", 23.77, "")]),
    (24.95, [("Berminat,", 24.25, ""), ("klik", 24.62, "")]),
    (25.85, [("beg kuning.", 24.95, "serif")]),
]

HOOK = dict(start=0.15, end=2.6, text="review **gauge tayar**", x=350, y=860)

CARDS = [
    dict(kind="check", start=3.19, end=5.50, kicker="01 · KEPALA", title="Klip & *picu*",
         items=[("Hujung klip", 3.91), ("Ada picu", 4.82)]),
    dict(kind="check", start=5.50, end=12.21, kicker="02 · SAMBUNG", title="Terus *guna*",
         items=[("Kompresor", 6.58), ("Pengisi angin online", 9.10), ("Terus guna", 11.49)]),
    dict(kind="check", start=12.21, end=15.12, kicker="03 · METER", title="Meter *jarum*",
         items=[("Meter jarum", 12.80), ("Heavy duty", 14.20)]),
    dict(kind="check", start=15.12, end=21.53, kicker="04 · SESUAI", title="Pelbagai *tayar*",
         items=[("Basikal", 16.66), ("Motor", 18.33), ("Kereta", 19.52), ("Lori", 20.69)]),
]
RAIL = dict(start=3.19, end=21.53, steps=[(3.19, "Kepala"), (5.50, "Sambung"), (12.21, "Meter"), (15.12, "Sesuai")])
CTA = dict(start=21.53, button_at=24.54,  # video habis terus selepas "beg kuning" – CTA mula pada "Semua jenis tayar"
           button="Tekan *beg kuning*",
           items=["Hujung klip, ada picu", "Meter jarum, heavy duty", "Sangat berkualiti", "Semua jenis tayar"])
