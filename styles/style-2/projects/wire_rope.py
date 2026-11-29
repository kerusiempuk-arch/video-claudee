# Stainless steel wire rope 15 meter (Drive 1j6lkMvhUW-tOUiVaeuRITSDvsUjiEuvW)
REMOVE = [
    (1.55, 2.05),   # "aa"
    (7.93, 8.40),   # "okay"
    (11.63, 12.47), # "okay"
    (16.06, 16.46), # "aa"
    (18.85, 19.36), # "okay"
    (23.87, 26.17), # "berminat dengan" (ulangan pertama)
]
SRC_END = 31.21
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 23.15
CAPTION_Y = 655

CAPTIONS = [
    (1.37, [("Stainless steel", 0.02, ""), ("wire rope,", 0.60, "box")]),
    (2.52, [("dia", 1.37, ""), ("tak", 1.60, ""), ("berkarat.", 1.83, "serif")]),
    (3.72, [("Tengok,", 2.52, ""), ("dia", 2.88, ""), ("disalut", 3.10, "box")]),
    (4.63, [("belah", 3.72, ""), ("luar", 4.03, ""), ("dia,", 4.28, "")]),
    (5.89, [("ada", 4.63, ""), ("salutan", 4.83, ""), ("plastik", 5.33, "box")]),
    (6.59, [("lut sinar.", 5.89, "serif")]),
    (7.71, [("Di", 6.59, ""), ("hujung", 6.74, ""), ("dia", 7.43, ""), ("ada", 7.49, "")]),
    (8.93, [("cangkuk", 7.71, "box"), ("dia", 8.13, ""), ("macam ni,", 8.33, "")]),
    (9.64, [("karabiner.", 8.93, "serif")]),
    (10.47, [("Sangat", 9.64, ""), ("sesuai,", 10.08, "serif")]),
    (11.08, [("nak", 10.47, ""), ("buat", 10.68, "")]),
    (12.33, [("tali", 11.08, ""), ("ampaian,", 11.52, "box")]),
    (13.10, [("sangat", 12.33, ""), ("kuat.", 12.73, "serif")]),
    (14.25, [("Tengok,", 13.10, ""), ("memang", 13.56, ""), ("susah", 13.94, "")]),
    (14.94, [("nak", 14.25, ""), ("putus.", 14.44, "box")]),
    (16.21, [("Ada", 14.94, ""), ("pelbagai", 15.19, ""), ("size,", 15.71, "serif")]),
    (17.13, [("yang", 16.21, ""), ("aku", 16.44, ""), ("ni,", 16.64, "")]),
    (17.92, [("panjang", 17.13, ""), ("dia,", 17.65, "")]),
    (19.12, [("15 meter.", 17.92, "box")]),
    (20.01, [("Berminat", 19.12, ""), ("dengan", 19.55, "")]),
    (20.68, [("wire rope", 20.01, "box"), ("ni,", 20.42, "")]),
    (21.27, [("dapatkan", 20.68, ""), ("di", 21.15, "")]),
    (23.15, [("beg kuning", 21.27, "serif"), ("ni.", 21.83, "")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **wire rope**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.37, end=6.59, kicker="01 · TAHAN", title="Tak *berkarat*",
         items=[("Tak berkarat", 1.83), ("Salutan plastik", 4.83), ("Lut sinar", 5.89)]),
    dict(kind="icon", start=6.59, end=9.64, kicker="02 · CANGKUK", title="Ada *karabiner*", icon="shield"),
    dict(kind="icon", start=9.64, end=12.33, kicker="03 · SESUAI", title="Tali *ampaian*", icon="heart"),
    dict(kind="icon", start=12.33, end=14.94, kicker="04 · KUAT", title="Susah *putus*", icon="bolt"),
    dict(kind="check", start=14.94, end=19.12, kicker="05 · SAIZ", title="Pelbagai *size*",
         items=[("Pelbagai size", 15.19), ("Panjang 15 meter", 17.92)]),
]
RAIL = dict(start=1.37, end=19.12, steps=[(1.37, "Tahan"), (6.59, "Cangkuk"), (9.64, "Sesuai"), (12.33, "Kuat"), (14.94, "Saiz")])
CTA = dict(start=19.12, button_at=20.68, button="Tekan *beg kuning*",
           items=["Tak berkarat, salutan plastik", "Cangkuk karabiner", "Sangat kuat, susah putus", "Panjang 15 meter"])

# NOTA video ini: "sangat kuat" (sumber 15.22–16.06) disebut perlahan — selepas build.py, kuatkan dalam hf/voice.m4a:
#   ffmpeg -i voice_orig.m4a -af "volume=10dB:enable='between(t,15.22,16.06)',alimiter=limit=0.8" -c:a aac -b:a 192k hf/voice.m4a
# COVER: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 29.0 work/v1/cover.png --style 2 --kicker "tak berkarat · 15 meter" --title "Wire *rope*" --pills "Salutan plastik,Karabiner,Susah putus" --y 1250
