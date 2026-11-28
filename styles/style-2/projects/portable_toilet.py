# Portable toilet / tandas mudah alih (Drive 1aEnn5_Vfxnwq7OsU-6JBNceWTU67I7NI)
REMOVE = [
    (1.06, 2.01),   # "okay, aa"
    (4.60, 8.57),   # "dia sangat kuat sampai, okay, sangat..." – take pertama tak habis
    (9.77, 10.86),  # "okay"
    (14.55, 15.30), # "okay. aa"
    (17.46, 19.80), # "okay. aa, baldi ni, aa" (ulangan)
]
SRC_END = 38.95
TAIL = 0.7
# --- overlay, masa ikut video SELEPAS dipotong
END = 28.35
CAPTION_Y = 640
# CARD_TOP default 1500 (1600 masuk kawasan UI TikTok)

CAPTIONS = [
    (1.00, [("Portable", 0.24, "box"), ("toilet,", 0.62, "")]),
    (2.49, [("tengok", 1.00, ""), ("cara", 1.46, ""), ("nak", 1.76, ""), ("guna.", 2.00, "serif")]),
    (3.60, [("Duduk", 2.49, ""), ("macam", 2.70, ""), ("ni", 3.00, ""), ("sahaja.", 3.07, "serif")]),
    (4.28, [("Portable", 3.60, "box"), ("toilet", 3.87, "")]),
    (4.80, [("dia", 4.10, ""), ("sangat", 4.28, ""), ("kuat,", 4.49, "serif")]),
    (6.52, [("ada", 4.80, ""), ("tempat", 5.06, ""), ("letak", 5.60, ""), ("tangan,", 6.08, "box")]),
    (7.65, [("ada", 6.52, ""), ("tempat", 6.79, ""), ("sandar,", 7.09, "box")]),
    (8.48, [("ada", 7.65, ""), ("tempat", 7.77, ""), ("tisu.", 8.11, "box")]),
    (9.77, [("Dalam", 8.48, ""), ("ni", 9.01, ""), ("dia", 9.17, ""), ("ada", 9.52, "")]),
    (10.32, [("baldi", 9.77, "serif"), ("dia.", 10.28, "")]),
    (11.45, [("Untuk", 10.32, ""), ("orang", 10.88, ""), ("yang", 11.17, "")]),
    (12.30, [("susah", 11.45, ""), ("nak", 11.78, ""), ("bergerak", 11.85, "box")]),
    (12.88, [("ke tandas.", 12.30, "")]),
    (14.01, [("Jadi", 12.88, ""), ("ni", 13.20, ""), ("boleh", 13.37, ""), ("guna", 13.72, "")]),
    (15.20, [("baldi", 14.01, "serif"), ("ni.", 14.35, "")]),
    (16.33, [("Guna,", 15.20, ""), ("pastikan", 15.41, ""), ("sarung", 15.76, "box")]),
    (17.32, [("plastik", 16.33, "serif"), ("dulu,", 16.89, "")]),
    (18.31, [("supaya", 17.32, ""), ("senang", 17.80, ""), ("nak", 18.20, "")]),
    (19.12, [("buang", 18.31, ""), ("kotoran.", 18.59, "box")]),
    (20.44, [("Kalau", 19.12, ""), ("tak", 19.43, ""), ("nak", 19.62, ""), ("guna,", 19.81, "")]),
    (21.40, [("ini", 20.44, ""), ("kita", 20.85, ""), ("boleh", 21.12, "")]),
    (22.11, [("letak", 21.40, ""), ("ke", 21.72, ""), ("atas", 21.89, "")]),
    (22.93, [("lubang", 22.11, ""), ("jamban", 22.49, "box")]),
    (23.72, [("rumah", 22.93, ""), ("kita", 23.25, "")]),
    (24.72, [("dan", 23.72, ""), ("terus", 23.80, ""), ("boleh", 24.15, ""), ("guna.", 24.58, "serif")]),
    (25.59, [("Berminat", 24.72, ""), ("dengan", 25.21, "")]),
    (26.45, [("portable", 25.59, "box"), ("toilet", 25.90, ""), ("ni,", 26.33, "")]),
    (27.15, [("dapatkan", 26.45, ""), ("di", 26.95, "")]),
    (28.10, [("beg kuning", 27.15, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **portable toilet**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=3.60, end=4.80, kicker="01 · KUAT", title="Sangat *kuat*", icon="shield"),
    dict(kind="check", start=4.80, end=8.48, kicker="02 · SELESA", title="Lengkap *semua*",
         items=[("Tempat letak tangan", 6.08), ("Tempat sandar", 7.09), ("Tempat tisu", 8.11)]),
    dict(kind="icon", start=8.48, end=15.20, kicker="03 · BALDI", title="Ada *baldi*", icon="heart"),
    dict(kind="icon", start=15.20, end=19.12, kicker="04 · TIPS", title="Sarung *plastik*", icon="star"),
    dict(kind="icon", start=19.12, end=24.72, kicker="05 · JAMBAN", title="Atas *jamban*", icon="bolt"),
]
RAIL = dict(start=3.60, end=24.72, steps=[(3.60, "Kuat"), (4.80, "Selesa"), (8.48, "Baldi"),
                                          (15.20, "Plastik"), (19.12, "Jamban")])
CTA = dict(start=24.72, button_at=26.45, button="Tekan *beg kuning*",
           items=["Sangat kuat", "Tempat tangan, sandar & tisu", "Ada baldi dalam",
                  "Boleh letak atas jamban"])
