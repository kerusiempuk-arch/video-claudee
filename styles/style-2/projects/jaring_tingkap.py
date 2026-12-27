# Jaring tingkap / jaring nyamuk (Drive 1uDfl8lsGbtryQD4dGIk-cmhsNcDFZW2k) — produk sama: styles/style-1/projects/jaring_tingkap.py
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>

# --- potongan, masa ikut video ASAL. Tiada pengisi/ulangan; senyap dipotong automatik.
REMOVE = [(0.0, 0.36)]   # senyap sebelum "Jaring"
SRC_END = 26.70
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 25.16

CAPTIONS = [
    (1.23, [("Jaring", 0.10, ""), ("tingkap", 0.42, "box"), ("ataupun", 0.74, "")]),
    (2.24, [("jaring", 1.23, ""), ("nyamuk,", 1.60, "box")]),
    (3.36, [("dia", 2.26, ""), ("tak", 2.43, ""), ("berkarat,", 2.63, "serif")]),
    (4.32, [("dia", 3.38, ""), ("sangat", 3.55, ""), ("kuat", 3.97, "serif")]),
    (5.28, [("tapi", 4.34, ""), ("dia", 4.60, ""), ("lembut,", 4.76, "serif")]),
    (6.31, [("jadinya", 5.34, ""), ("kita", 5.87, ""), ("nak", 6.10, "")]),
    (7.92, [("pasang", 6.33, ""), ("senang.", 7.08, "serif")]),
    (8.58, [("Nak", 7.98, ""), ("potong,", 8.18, "box")]),
    (10.00, [("pakai", 8.60, ""), ("gunting", 8.95, "box"), ("saja.", 9.45, "")]),
    (11.09, [("Mana-mana", 10.06, ""), ("rumah", 10.72, "")]),
    (12.23, [("dia", 11.11, ""), ("ada", 11.38, ""), ("lubang", 11.87, "box")]),
    (13.41, [("atau", 12.25, ""), ("peruangan", 12.50, "")]),
    (14.08, [("yang", 13.43, ""), ("membolehkan", 13.60, "")]),
    (15.68, [("serangga", 14.10, "box"), ("ataupun", 14.86, ""), ("nyamuk", 15.20, "box")]),
    (16.85, [("masuk", 15.72, ""), ("ke dalam", 15.89, ""), ("rumah tu.", 16.28, "")]),
    (17.95, [("Pasang", 16.90, ""), ("benda", 17.30, ""), ("ini", 17.70, "")]),
    (18.92, [("lagi", 18.00, ""), ("selamat.", 18.30, "serif")]),
    (20.18, [("Harga", 19.00, ""), ("sangat", 19.30, ""), ("murah,", 19.70, "serif")]),
    (21.30, [("nak buat", 20.22, ""), ("pun", 20.58, ""), ("senang.", 20.75, "box")]),
    (22.18, [("Berminat", 21.38, ""), ("dengan", 21.90, "")]),
    (23.14, [("jaring", 22.20, ""), ("tingkap", 22.60, "box"), ("ni,", 22.95, "")]),
    (25.16, [("dapatkan", 23.16, ""), ("di", 23.66, ""), ("beg kuning.", 23.78, "serif")]),
]
# Muka rendah dalam bingkai (dagu sampai ~840 px) → caption 870 di atas jaring lutsinar;
# masa CTA orang berdiri → 655 supaya tak bertindih senarai CTA (top 760).
_CTA_CAPS = ", ".join(f"#cp{i}" for i, (_, w) in enumerate(CAPTIONS) if w[0][1] >= 21.33)
CAPTION_Y = f"870px; }} {_CTA_CAPS} {{ top: 655px !important; }} .cap {{ min-height: 110"

HOOK = dict(start=0.15, end=3.0, text="review **jaring tingkap**", x=330, y=1250)

CARDS = [
    dict(kind="check", start=2.26, end=5.32, kicker="01 · KUALITI", title="Kuat tapi *lembut*",
         items=[("Tak berkarat", 2.63), ("Sangat kuat", 3.55), ("Lembut", 4.76)]),
    dict(kind="check", start=5.32, end=10.02, kicker="02 · PASANG", title="Senang *pasang*",
         items=[("Pasang senang", 6.33), ("Potong pakai gunting saja", 8.18)]),
    dict(kind="check", start=10.02, end=16.87, kicker="03 · MASALAH", title="Nyamuk *masuk rumah*",
         items=[("Ada lubang di rumah", 11.38), ("Serangga masuk", 14.10), ("Nyamuk masuk", 15.20)]),
    dict(kind="icon", start=16.87, end=18.94, kicker="04 · SELAMAT", title="Lagi *selamat*", icon="shield"),
    dict(kind="icon", start=18.94, end=21.33, kicker="05 · HARGA", title="Sangat *murah*", icon="tag"),
]
RAIL = dict(start=2.26, end=21.33, steps=[(2.26, "Kuat"), (5.32, "Pasang"), (10.02, "Nyamuk"), (16.87, "Selamat"), (18.94, "Murah")])
CTA = dict(start=21.33, button_at=22.96, button="Tekan *beg kuning*",
           items=["Kuat, tak berkarat", "Senang pasang", "Harga sangat murah"])
# Cover: tools/cover/make_cover.py <raw> 6.6 cover.png --style 2 --kicker "kuat · lembut" --title "Jaring *tingkap*" --pills "tak berkarat,senang pasang,harga murah"
