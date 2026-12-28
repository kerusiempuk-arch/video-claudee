# Backpack LVQUE (Drive 1Y37iEk94pJE6hOQAjdHBT_raycktUccG)
# Bina: python3 -I styles/style-2/build.py work/new/raw.mp4 styles/style-2/projects/beg_backpack.py work/new/hf
# Cover: make_cover.py <raw> 3.4 cover.png --style 2 --kicker "kerja · sekolah" --title "Backpack *LVQUE*" --pills "Poket banyak,Tali boleh laras,Naik motor" --y 1450
REMOVE = [
    (0.80, 1.23),    # "ah" selepas "backpack"
    (7.32, 7.81),    # "haa" sebelum "backpack poket"
    (13.98, 15.69),  # "okey, aa" sebelum "zip dia"
    (16.28, 16.69),  # "haa" sebelum "tengok"
    (17.58, 18.44),  # "ataupun le.." – perkataan tak jelas ("dia ada tali | macam ni")
    (19.00, 19.57),  # "okey" sebelum "design"
]
SRC_END = 29.45
AUDIO_END = 28.75    # bunyi kecil selepas "beg kuning"
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 22.64
CAPTION_Y = 655

CAPTIONS = [
    (0.84, [("Backpack,", 0.24, "box")]),
    (2.85, [("pakai", 0.84, ""), ("untuk", 1.35, ""), ("naik", 1.86, ""), ("motor,", 2.24, "serif")]),
    (3.78, [("pergi", 2.85, ""), ("kerja,", 3.12, "box")]),
    (4.72, [("balik", 3.78, ""), ("kerja", 3.98, ""), ("pun", 4.18, ""), ("boleh.", 4.32, "")]),
    (5.94, [("Bagi", 4.77, ""), ("untuk", 5.00, ""), ("anak", 5.30, ""), ("ke", 5.60, "")]),
    (6.78, [("sekolah", 5.73, "box"), ("pun", 6.20, ""), ("boleh.", 6.38, "")]),
    (8.28, [("Beg", 6.84, ""), ("poket", 7.18, "box"), ("sangat", 7.50, ""), ("banyak,", 7.87, "serif")]),
    (9.40, [("daripada", 8.28, ""), ("atas,", 8.85, "box")]),
    (10.36, [("sampai", 9.42, ""), ("ke", 9.75, ""), ("bawah.", 9.88, "box")]),
    (11.46, [("Kanan", 10.41, "box"), ("dan", 10.80, ""), ("kiri", 11.01, "box")]),
    (12.40, [("ada", 11.46, ""), ("poket", 11.64, "serif"), ("dia.", 12.04, "")]),
    (12.96, [("Zip", 12.42, "box"), ("dia,", 12.65, "")]),
    (13.88, [("tengok,", 12.97, ""), ("dia ada", 13.30, ""), ("tali", 13.52, "serif")]),
    (14.42, [("macam", 13.90, ""), ("ni.", 14.10, "")]),
    (15.74, [("Design", 14.46, ""), ("sangat", 14.86, ""), ("menarik.", 15.18, "serif")]),
    (16.72, [("Bahagian", 15.80, ""), ("belakang,", 16.10, "box")]),
    (17.42, [("tali", 16.40, ""), ("boleh", 16.72, ""), ("laras,", 17.00, "serif")]),
    (18.10, [("nak", 17.42, ""), ("panjang,", 17.62, "box")]),
    (18.95, [("nak", 18.12, ""), ("pendek.", 18.32, "box")]),
    (20.08, [("Berminat", 19.00, ""), ("dengan", 19.45, "")]),
    (20.90, [("backpack", 20.10, "box"), ("ni,", 20.58, "")]),
    (21.45, [("dapatkan", 20.92, ""), ("di", 21.35, "")]),
    (22.64, [("beg kuning.", 21.45, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **backpack**", x=600, y=440)  # dinding kosong kanan kepala (beg penuh paras pinggang)

CARDS = [
    dict(kind="check", start=0.84, end=6.80, kicker="01 · KEGUNAAN", title="Kerja & *sekolah*",
         items=[("Naik motor", 2.24), ("Pergi balik kerja", 3.12), ("Anak ke sekolah", 5.73)]),
    dict(kind="check", start=6.80, end=12.40, kicker="02 · POKET", title="Sangat *banyak*",
         items=[("Atas sampai bawah", 9.88), ("Kanan dan kiri", 11.01)]),
    dict(kind="check", start=12.40, end=15.74, kicker="03 · ZIP", title="Design *menarik*",
         items=[("Zip ada tali", 13.52), ("Design sangat menarik", 15.18)]),
    dict(kind="check", start=15.74, end=18.95, kicker="04 · TALI", title="Boleh *laras*",
         items=[("Nak panjang", 17.62), ("Nak pendek", 18.32)]),
]
RAIL = dict(side="right", start=0.84, end=18.95, steps=[(0.84, "Kegunaan"), (6.80, "Poket"), (12.40, "Zip"), (15.74, "Laras")])
CTA = dict(start=18.95, button_at=20.40, button="Tekan *beg kuning*",
           items=["Kerja & sekolah pun boleh", "Poket sangat banyak", "Tali boleh laras"])
