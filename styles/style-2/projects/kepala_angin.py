# Kepala pengisi angin tayar + meter jarum (Drive 1TApQ2pUgoD42oSBp_SgrS4cmJeGXOYdB)
REMOVE = [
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
END = 27.49
CAPTION_Y = 655

CAPTIONS = [
    (1.19, [("Helo", 0.05, ""), ("geng,", 0.67, "")]),
    (2.30, [("ataupun", 1.19, ""), ("kepala", 1.79, "box")]),
    (3.94, [("untuk", 2.30, ""), ("nak", 2.75, ""), ("isi", 3.05, ""), ("angin,", 3.35, "serif")]),
    (5.04, [("hujung", 3.94, ""), ("pada", 4.37, ""), ("klip.", 4.66, "box")]),
    (6.25, [("Sini", 5.04, ""), ("ada", 5.33, ""), ("picu", 5.57, "serif"), ("dia,", 5.91, "")]),
    (7.33, [("kita", 6.25, ""), ("sambung", 6.62, ""), ("pada", 7.03, "")]),
    (8.41, [("kompresor", 7.33, "box")]),
    (10.32, [("ataupun", 8.41, ""), ("pengisi", 9.32, ""), ("angin", 9.85, "box")]),
    (12.00, [("yang", 10.32, ""), ("kita", 10.48, ""), ("beli", 10.65, ""), ("online", 11.15, "box")]),
    (12.96, [("tu,", 12.00, ""), ("terus", 12.24, ""), ("guna.", 12.60, "serif")]),
    (14.55, [("Sini", 12.96, ""), ("ada", 13.25, ""), ("meter", 13.55, "box"), ("jarum", 14.05, "")]),
    (15.87, [("lagi,", 14.55, ""), ("heavy duty.", 14.95, "serif")]),
    (16.69, [("Bukan", 15.87, ""), ("setakat", 16.18, "")]),
    (18.04, [("isi", 16.69, ""), ("angin", 16.96, ""), ("basikal,", 17.41, "box")]),
    (18.84, [("menggunakan", 18.04, ""), ("ni,", 18.60, "")]),
    (19.97, [("angin", 18.84, ""), ("motor", 19.08, "box"), ("pun boleh,", 19.40, "")]),
    (21.07, [("angin", 19.97, ""), ("kereta", 20.27, "box"), ("boleh,", 20.65, "")]),
    (22.28, [("angin", 21.07, ""), ("lori", 21.44, "box"), ("pun boleh.", 21.80, "")]),
    (23.24, [("Semua", 22.28, ""), ("jenis", 22.57, ""), ("tayar", 22.80, "box")]),
    (23.70, [("pun boleh.", 23.24, "")]),
    (25.00, [("Sangat", 23.70, ""), ("berkualiti", 24.00, "serif"), ("barangnya.", 24.52, "")]),
    (25.70, [("Berminat,", 25.00, ""), ("klik", 25.37, "")]),
    (26.60, [("beg kuning.", 25.70, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **kepala angin**", x=350, y=860)

CARDS = [
    dict(kind="check", start=3.94, end=6.25, kicker="01 · KEPALA", title="Klip & *picu*",
         items=[("Hujung klip", 4.66), ("Ada picu", 5.57)]),
    dict(kind="check", start=6.25, end=12.96, kicker="02 · SAMBUNG", title="Terus *guna*",
         items=[("Kompresor", 7.33), ("Pengisi angin online", 9.85), ("Terus guna", 12.24)]),
    dict(kind="check", start=12.96, end=15.87, kicker="03 · METER", title="Meter *jarum*",
         items=[("Meter jarum", 13.55), ("Heavy duty", 14.95)]),
    dict(kind="check", start=15.87, end=22.28, kicker="04 · SESUAI", title="Pelbagai *tayar*",
         items=[("Basikal", 17.41), ("Motor", 19.08), ("Kereta", 20.27), ("Lori", 21.44)]),
]
RAIL = dict(start=3.94, end=22.28, steps=[(3.94, "Kepala"), (6.25, "Sambung"), (12.96, "Meter"), (15.87, "Sesuai")])
CTA = dict(start=22.28, button_at=25.29,  # video habis terus selepas "beg kuning" – CTA mula pada "Semua jenis tayar"
           button="Tekan *beg kuning*",
           items=["Hujung klip, ada picu", "Meter jarum, heavy duty", "Sangat berkualiti", "Semua jenis tayar"])
