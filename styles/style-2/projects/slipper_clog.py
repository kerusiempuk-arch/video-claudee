# Slipper clog kelabu (Drive 1hGvygYlvqdThdm6qaq47GNvPoLBHyGXH)
REMOVE = [
    (0.0, 0.31),      # "haa" sebelum "aku pakai"
    (4.50, 4.955),    # "haa" sebelum "tengok"
    (5.42, 6.62),     # "haa", "haa" sebelum "siap ada tali"
    (8.08, 8.27),     # jeda + nafas (bunyi latar kuat, senyap tak dikesan automatik)
    (8.97, 9.245),     # "haa" sebelum "siap ada span"
    (11.03, 11.33), (13.60, 13.72),  # jeda
    (15.85, 21.20),   # "okey, bahagian body dia, cover dia…" + cakap dengan jurukamera (ulangan pertama)
    (24.04, 24.24),   # jeda + nafas
    (27.15, 30.72),   # "okey, kita tengok tapak. okey" (ulangan pertama)
    (31.33, 32.03),   # "haa" sebelum "tapak"
    (33.38, 33.70),   # "haa" sebelum "belah dalam"
    (34.50, 34.875),  # "aa" sebelum "dia bentuk"
    (38.25, 39.05),   # "okey" sebelum "tak berpeluh"
    (40.92, 41.17),   # jeda + nafas
    (42.10, 43.42),   # jeda
    (44.05, 44.76),   # "haa" sebelum "yang tengah"
]
SRC_END = 47.60
TAIL = 1.2
AUDIO_END = 47.35
END = 31.15
CAPTION_Y = 1325
CAPTION_YS = [(0, 1325), (4.10, 655), (6.80, 1325), (9.45, 470), (10.35, 655), (12.95, 1325)]  # elak slipper: kaki rendah → kapsyen atas seluar
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (0.98, [("Aku", 0.02, ""), ("pakai", 0.25, "")]),
    (1.88, [("buat", 1.02, ""), ("lompat,", 1.15, "box")]),
    (2.75, [("sangat", 1.93, ""), ("sangat", 2.25, ""), ("sangat", 2.55, "")]),
    (4.12, [("selesa", 2.78, "serif"), ("slipper", 3.40, "box"), ("ni.", 3.90, "")]),
    (5.00, [("Tengok,", 4.19, ""), ("siap", 4.65, ""), ("ada", 4.80, "")]),
    (6.20, [("tali", 5.05, "box"), ("belakang.", 5.33, "")]),
    (6.80, [("Span.", 6.28, "box")]),
    (7.95, [("Siap", 6.78, ""), ("ada", 7.00, ""), ("span", 7.15, "box"), ("lagi.", 7.54, "")]),
    (9.46, [("Tapak", 8.02, ""), ("anti-slip,", 8.79, "box")]),
    (10.33, [("tak", 9.53, ""), ("licin.", 9.70, "serif")]),
    (12.00, [("Jalan", 10.38, ""), ("permukaan", 10.96, ""), ("basah,", 11.64, "box")]),
    (12.97, [("lebih", 12.04, ""), ("yakin.", 12.35, "serif")]),
    (14.10, [("Bahagian", 13.03, ""), ("body", 13.35, "box"), ("dia", 13.60, ""), ("cover,", 13.79, "")]),
    (14.43, [("tengok,", 14.14, "")]),
    (15.89, [("siap", 14.45, ""), ("ada", 14.70, ""), ("lubang", 14.89, "box"), ("lagi.", 15.29, "")]),
    (17.82, [("Jadinya,", 15.95, ""), ("peredaran", 16.62, ""), ("udara", 17.20, "box")]),
    (18.80, [("lebih", 17.88, ""), ("lancar.", 18.09, "serif")]),
    (19.70, [("Kita", 18.84, ""), ("tengok", 19.00, ""), ("tapak,", 19.38, "box")]),
    (20.73, [("sebelah", 19.75, ""), ("tapak", 20.00, ""), ("kaki,", 20.20, "")]),
    (21.47, [("belah", 20.66, ""), ("dalam.", 20.95, "box")]),
    (23.04, [("Dia", 21.52, ""), ("bentuk", 21.64, ""), ("spiral", 21.89, "box"), ("macam ni.", 22.52, "")]),
    (24.66, [("Kaki", 23.11, ""), ("sangat", 23.49, ""), ("selesa", 23.79, "serif"), ("pakai,", 24.20, "")]),
    (25.66, [("tak", 24.70, ""), ("berpeluh,", 24.84, "box")]),
    (26.84, [("design", 25.74, ""), ("terkini.", 26.14, "serif")]),
    (28.27, [("Berminat", 26.89, ""), ("dengan", 27.34, ""), ("slipper", 27.70, "box")]),
    (29.12, [("yang", 28.31, ""), ("tengah", 28.59, ""), ("trending", 28.84, "serif")]),
    (29.77, [("sekarang ni,", 29.14, "")]),
    (31.15, [("dapatkan", 29.84, ""), ("di", 30.17, ""), ("beg kuning.", 30.24, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **slipper clog**", x=350, y=1150)   # bawah kaki, atas kapsyen

CARDS = [
    dict(kind="check", start=4.15, end=7.95, kicker="01 · SIAP ADA", title="Tali & *span*",
         items=[("Tali belakang", 5.05), ("Siap ada span lagi", 7.15)]),
    dict(kind="check", start=7.98, end=12.95, kicker="02 · TAPAK", title="Tapak *anti-slip*",
         items=[("Tak licin", 9.70), ("Jalan permukaan basah", 10.96), ("Lebih yakin", 12.04)]),
    dict(kind="check", start=13.01, end=18.79, kicker="03 · BERLUBANG", title="Udara lebih *lancar*",
         items=[("Siap ada lubang", 14.45), ("Peredaran udara lancar", 16.62)]),
    dict(kind="check", start=18.84, end=26.84, kicker="04 · BELAH DALAM", title="Kaki *selesa*",
         items=[("Tapak bentuk spiral", 21.64), ("Selesa dipakai", 23.49), ("Tak berpeluh", 24.70)]),
]
RAIL = dict(start=4.15, end=26.84, steps=[(4.15, "Siap ada"), (7.98, "Anti-slip"), (13.01, "Berlubang"), (18.84, "Selesa")])
CTA = dict(start=26.86, button_at=28.29, button="Tekan *beg kuning*",
           items=["Ada tali & span", "Tapak anti-slip", "Udara lebih lancar", "Selesa, tak berpeluh"])
# Plat motosikal di latar dikaburkan dulu (RAW = raw_blur.mp4, build + cover):
#   python3 -I styles/style-2/scripts/track-plate.py $W/raw.mp4 $W/raw_blur.mp4 --ref 8.5 --at 160,415 --box 84,56 --auto 0,5.5,427,559 --auto 6.5,8.5 --keys "26.93,25,40;26.97,45,111;27.0,65,197;27.033,85,284;27.1,132,447;27.17,168,590" \
#   --keys "9.2,166,490;9.3,168,504;9.4,178,518;9.6,176,524;9.7,178,526;9.8,178,534;10.2,178,545" \
#   --keys "12.8,85,455;12.9,117,472;13.0,125,474;13.1,123,486;13.2,142,490;13.3,132,494;13.4,131,500;13.5,99,494;13.6,67,494;13.7,36,496;13.8,14,494;13.87,0,494" \
#   --keys "30.84,225,585;30.9,243,619;31.0,277,683;31.1,289,734;31.2,301,782;31.3,309,817;31.4,317,852" \
#   --keys "32.25,334,862;32.3,338,860;32.4,346,856;32.5,342,829;32.6,338,813;32.7,328,793;32.8,303,757;32.9,303,728;33.0,301,706;33.13,303,692" \
#   --keys "33.36,314,640;33.4,316,629;33.5,320,613;33.6,322,591;33.7,312,575;33.8,299,563;33.9,283,540;34.0,265,520;34.1,255,505;34.5,240,470" --keys "39.72,350,515;39.87,360,525;39.9,369,522;39.97,377,518;40.05,390,512"
# Cover: python3 -I tools/cover/make_cover.py $W/raw_blur.mp4 41.9 $W/cover.png --style 2 --kicker "Tengah trending" \
#   --title "Slipper *clog*" --pills "Anti-slip,Ada tali,Tak berpeluh" --y 1400
