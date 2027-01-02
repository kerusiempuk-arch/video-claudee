# Kerusi lipat Super Tribe coklat – picnic / memancing / camping (Drive 1wAed1_C2ix7n3savRTblrtPWDX-EbREY)
# Bina: python3 -I styles/style-2/build.py work/v1wAed1/raw.mp4 styles/style-2/projects/kerusi_lipat_supertribe.py work/v1wAed1/hf
# Cover: make_cover.py <raw> 5.0 cover.png --style 2 --kicker "picnic · camping · memancing" --title "Kerusi *lipat*" --pills "Ringan tapi kuat,Boleh laras,Ada poket" --y 1400
REMOVE = [
    (8.03, 9.32),    # "okey, aa" sebelum "senang dilipat"
    (13.95, 15.70),  # "aa" + jeda sebelum "dia kuat"
    (16.36, 17.03),  # "okey" sebelum "bahagian kaki"
    (20.53, 20.88),  # "aa" sebelum "ikut tahap"
    (23.55, 23.97),  # "aa" sebelum "tapi dia ada poket"
    (29.68, 30.45),  # "okey" sebelum "keseluruhan"
]
SRC_END = 34.08
AUDIO_END = 33.60    # bunyi kecil selepas "beg kuning"
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 28.67
CAPTION_Y = 880          # tengah kerusi, bawah logo & muka
CAPTION_YS = [(0, 1070), (2.37, 880), (19.02, 1325)]   # mula: kamera tinggi; poket: bawah poket
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.15, [("Untuk", 0.20, ""), ("picnic,", 0.60, "box")]),
    (2.34, [("untuk", 1.22, ""), ("memancing,", 1.58, "box")]),
    (3.42, [("untuk", 2.36, ""), ("camping,", 2.72, "box")]),
    (4.25, [("semua", 3.44, ""), ("boleh.", 3.80, "serif")]),
    (5.10, [("Ataupun", 4.27, ""), ("untuk", 4.72, ""), ("nak", 4.96, "")]),
    (6.05, [("santai-santai,", 5.12, "serif")]),
    (7.22, [("lepak", 6.07, ""), ("kat", 6.32, ""), ("tepi", 6.52, ""), ("rumah,", 6.81, "box")]),
    (7.98, [("kat", 7.24, ""), ("belakang", 7.38, ""), ("rumah.", 7.70, "box")]),
    (8.80, [("Senang", 8.00, ""), ("dilipat,", 8.38, "serif")]),
    (9.62, [("disimpan,", 8.82, "box")]),
    (10.88, [("dah", 9.64, ""), ("senang", 9.88, ""), ("dibuka,", 10.22, "serif")]),
    (12.05, [("dia", 10.92, ""), ("ringan", 11.16, "box"), ("saja.", 11.58, "")]),
    (13.16, [("Tapi", 12.10, ""), ("dia", 12.62, ""), ("kuat.", 12.92, "serif")]),
    (14.28, [("Bahagian", 13.20, ""), ("kaki", 13.66, "box"), ("ni,", 14.00, "")]),
    (15.65, [("kanan", 14.30, "box"), ("dan", 14.68, ""), ("kiri,", 14.88, "box")]),
    (16.70, [("dia", 15.70, ""), ("boleh", 15.90, ""), ("laras.", 16.20, "serif")]),
    (17.95, [("Ikut", 16.72, ""), ("tahap", 16.94, ""), ("ketinggian,", 17.22, "box")]),
    (19.00, [("ikut", 17.98, ""), ("kesesuaian", 18.14, "serif"), ("kita.", 18.72, "")]),
    (20.66, [("Tapi", 19.05, ""), ("dia ada", 19.98, ""), ("poket", 20.14, "serif"), ("lagi,", 20.40, "")]),
    (21.82, [("nak", 20.68, ""), ("letak", 20.92, ""), ("telefon", 21.14, "box"), ("kan,", 21.56, "")]),
    (22.76, [("nak", 21.84, ""), ("letak", 22.04, ""), ("air", 22.34, "box"), ("kan,", 22.60, "")]),
    (24.10, [("nak", 22.78, ""), ("letak", 23.00, ""), ("makanan,", 23.38, "box")]),
    (25.05, [("semua", 24.14, ""), ("boleh.", 24.52, "serif")]),
    (26.95, [("Keseluruhan", 25.07, ""), ("ada", 25.92, ""), ("span.", 26.20, "serif")]),
    (27.42, [("Berminat,", 26.97, "box")]),
    (28.67, [("dapatkan", 27.44, ""), ("di", 27.84, ""), ("beg kuning.", 27.98, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **kerusi lipat**", x=130, y=330)  # langit kosong, kiri kepala

CARDS = [
    dict(kind="check", start=0.20, end=4.27, kicker="01 · KEGUNAAN", title="Semua *boleh*",
         items=[("Picnic", 0.60), ("Memancing", 1.58), ("Camping", 2.72)]),
    dict(kind="check", start=4.27, end=8.00, kicker="02 · LEPAK", title="Santai kat *rumah*",
         items=[("Tepi rumah", 6.81), ("Belakang rumah", 7.38)]),
    dict(kind="check", start=8.00, end=10.90, kicker="03 · LIPAT", title="Senang *disimpan*",
         items=[("Senang dilipat", 8.38), ("Senang dibuka", 10.10)]),
    dict(kind="check", start=10.90, end=13.20, kicker="04 · TAHAN", title="Ringan tapi *kuat*",
         items=[("Ringan saja", 11.16), ("Dia kuat", 12.62)]),
    dict(kind="check", start=13.20, end=19.02, kicker="05 · KAKI", title="Boleh *laras*",
         items=[("Kanan dan kiri", 14.88), ("Ikut ketinggian", 17.22), ("Ikut kesesuaian", 18.14)]),
    dict(kind="check", start=19.02, end=25.05, kicker="06 · POKET", title="Ada *poket* lagi",
         items=[("Telefon", 21.14), ("Air", 22.34), ("Makanan", 23.38)]),
]
RAIL = dict(hide=[(16.3, 19.02)], start=3.05, end=25.05, steps=[(3.05, "Kegunaan"), (4.27, "Lepak"), (8.00, "Lipat"), (10.90, "Kuat"), (13.20, "Laras"), (19.02, "Poket")])
CTA = dict(start=25.05, button_at=26.95, button="Tekan *beg kuning*",
           items=["Keseluruhan ada span", "Senang dilipat & disimpan", "Kaki boleh laras", "Ada poket"])
