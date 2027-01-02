# Slipper clog kelabu (Drive 1hGvygYlvqdThdm6qaq47GNvPoLBHyGXH)
REMOVE = [
    (0.0, 0.31),      # "haa" sebelum "aku pakai"
    (4.50, 4.955),    # "haa" sebelum "tengok"
    (5.42, 6.62),     # "haa", "haa" sebelum "siap ada tali"
    (8.08, 8.27),     # jeda + nafas (bunyi latar kuat, senyap tak dikesan automatik)
    (8.97, 9.19),     # "haa" sebelum "siap ada span"
    (11.03, 11.33), (13.60, 13.72),  # jeda
    (15.85, 21.20),   # "okey, bahagian body dia, cover dia…" + cakap dengan jurukamera (ulangan pertama)
    (24.04, 24.24),   # jeda + nafas
    (27.15, 30.72),   # "okey, kita tengok tapak. okey" (ulangan pertama)
    (31.33, 32.03),   # "haa" sebelum "tapak"
    (33.38, 33.60),   # "haa" sebelum "belah dalam"
    (34.50, 34.875),  # "aa" sebelum "dia bentuk"
    (38.25, 39.05),   # "okey" sebelum "tak berpeluh"
    (40.92, 41.17),   # jeda + nafas
    (42.10, 43.42),   # jeda
    (44.05, 44.76),   # "haa" sebelum "yang tengah"
]
SRC_END = 47.60
TAIL = 1.2
AUDIO_END = 47.35
END = 31.31
CAPTION_Y = 1325
CAPTION_YS = [(0, 1325), (4.10, 655), (6.80, 1325), (9.50, 470), (10.40, 655), (13.00, 1325)]  # elak slipper: kaki rendah → kapsyen atas seluar
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (0.98, [("Aku", 0.02, ""), ("pakai", 0.25, "")]),
    (1.88, [("buat", 1.02, ""), ("lompat,", 1.15, "box")]),
    (2.75, [("sangat", 1.93, ""), ("sangat", 2.25, ""), ("sangat", 2.55, "")]),
    (4.12, [("selesa", 2.78, "serif"), ("slipper", 3.40, "box"), ("ni.", 3.90, "")]),
    (5.00, [("Tengok,", 4.19, ""), ("siap", 4.65, ""), ("ada", 4.80, "")]),
    (6.20, [("tali", 5.05, "box"), ("belakang.", 5.33, "")]),
    (6.80, [("Span.", 6.28, "box")]),
    (8.00, [("Siap", 6.83, ""), ("ada", 7.05, ""), ("span", 7.20, "box"), ("lagi.", 7.60, "")]),
    (9.52, [("Tapak", 8.07, ""), ("anti-slip,", 8.85, "box")]),
    (10.38, [("tak", 9.58, ""), ("licin.", 9.75, "serif")]),
    (12.05, [("Jalan", 10.43, ""), ("permukaan", 11.02, ""), ("basah,", 11.70, "box")]),
    (13.03, [("lebih", 12.10, ""), ("yakin.", 12.40, "serif")]),
    (14.15, [("Bahagian", 13.08, ""), ("body", 13.40, "box"), ("dia", 13.65, ""), ("cover,", 13.85, "")]),
    (14.48, [("tengok,", 14.20, "")]),
    (15.95, [("siap", 14.50, ""), ("ada", 14.75, ""), ("lubang", 14.95, "box"), ("lagi.", 15.35, "")]),
    (17.88, [("Jadinya,", 16.00, ""), ("peredaran", 16.68, ""), ("udara", 17.25, "box")]),
    (18.85, [("lebih", 17.93, ""), ("lancar.", 18.15, "serif")]),
    (19.75, [("Kita", 18.90, ""), ("tengok", 19.05, ""), ("tapak,", 19.43, "box")]),
    (20.78, [("sebelah", 19.80, ""), ("tapak", 20.05, ""), ("kaki,", 20.25, "")]),
    (21.63, [("belah", 20.82, ""), ("dalam.", 21.10, "box")]),
    (23.20, [("Dia", 21.68, ""), ("bentuk", 21.80, ""), ("spiral", 22.05, "box"), ("macam ni.", 22.68, "")]),
    (24.82, [("Kaki", 23.27, ""), ("sangat", 23.65, ""), ("selesa", 23.95, "serif"), ("pakai,", 24.35, "")]),
    (25.82, [("tak", 24.85, ""), ("berpeluh,", 25.00, "box")]),
    (27.00, [("design", 25.90, ""), ("terkini.", 26.30, "serif")]),
    (28.42, [("Berminat", 27.05, ""), ("dengan", 27.50, ""), ("slipper", 27.85, "box")]),
    (29.28, [("yang", 28.47, ""), ("tengah", 28.75, ""), ("trending", 29.00, "serif")]),
    (29.92, [("sekarang ni,", 29.30, "")]),
    (31.31, [("dapatkan", 30.00, ""), ("di", 30.33, ""), ("beg kuning.", 30.40, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **slipper clog**", x=350, y=1150)   # bawah kaki, atas kapsyen

CARDS = [
    dict(kind="check", start=4.15, end=8.00, kicker="01 · SIAP ADA", title="Tali & *span*",
         items=[("Tali belakang", 5.05), ("Siap ada span lagi", 7.20)]),
    dict(kind="check", start=8.04, end=13.00, kicker="02 · TAPAK", title="Tapak *anti-slip*",
         items=[("Tak licin", 9.75), ("Jalan permukaan basah", 11.02), ("Lebih yakin", 12.10)]),
    dict(kind="check", start=13.06, end=18.84, kicker="03 · BERLUBANG", title="Udara lebih *lancar*",
         items=[("Siap ada lubang", 14.50), ("Peredaran udara lancar", 16.68)]),
    dict(kind="check", start=18.90, end=27.00, kicker="04 · BELAH DALAM", title="Kaki *selesa*",
         items=[("Tapak bentuk spiral", 21.80), ("Selesa dipakai", 23.65), ("Tak berpeluh", 24.85)]),
]
RAIL = dict(start=4.15, end=27.00, steps=[(4.15, "Siap ada"), (8.04, "Anti-slip"), (13.06, "Berlubang"), (18.90, "Selesa")])
CTA = dict(start=27.02, button_at=28.45, button="Tekan *beg kuning*",
           items=["Ada tali & span", "Tapak anti-slip", "Udara lebih lancar", "Selesa, tak berpeluh"])
# Plat motosikal di latar dikaburkan dulu (RAW = raw_blur.mp4, build + cover):
#   python3 -I styles/style-2/scripts/track-plate.py $W/raw.mp4 $W/raw_blur.mp4 --ref 8.5 --at 160,415 --box 84,56 --auto 0,5.5,427,559 --auto 6.5,8.5 --keys "26.93,25,40;26.97,45,111;27.0,65,197;27.033,85,284;27.1,132,447;27.17,168,590" \
#   --keys "9.2,166,490;9.3,168,504;9.4,178,518;9.6,176,524;9.7,178,526;9.8,178,534;10.2,178,545" \
#   --keys "12.8,85,455;12.9,117,472;13.0,125,474;13.1,123,486;13.2,142,490;13.3,132,494;13.4,131,500;13.5,99,494;13.6,67,494;13.7,36,496;13.8,14,494;13.87,0,494" \
#   --keys "30.84,225,585;30.9,243,619;31.0,277,683;31.1,289,734;31.2,301,782;31.3,309,817;31.4,317,852" \
#   --keys "32.25,334,862;32.3,338,860;32.4,346,856;32.5,342,829;32.6,338,813;32.7,328,793;32.8,303,757;32.9,303,728;33.0,301,706;33.13,303,692" \
#   --keys "33.36,314,640;33.4,316,629;33.5,320,613;33.6,322,591;33.7,312,575;33.8,299,563;33.9,283,540;34.0,265,520;34.1,255,505;34.5,240,470" --keys "39.72,350,515;39.87,360,525;39.9,369,522;39.97,377,518;40.05,390,512"
