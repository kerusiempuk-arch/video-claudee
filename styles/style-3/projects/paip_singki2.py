# Paip singki hitam fleksibel (Drive 1WmTATrorJ3gXSZZFa5DSbVbUjqKuXNWX) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1WmT/raw.mp4 styles/style-3/projects/paip_singki2.py work/v1WmT/hf

REMOVE = [
    (1.38, 1.63),    # "aa" (selepas "Paip singki" — "-ki" habis 1.35, dikekalkan)
    (3.31, 3.97),    # "okay"
    (10.42, 10.66),  # "aa"
    (13.72, 15.18),  # "okay, aa" (sebelum "ada dua jenis")
    (19.88, 20.78),  # "aa" (selepas "boleh laras")
]
SRC_END = 27.72      # selepas "…beg kuning ni"
TAIL = 0.1

# Kepala di jalur tajuk atas (y ~10–30 %), paip dipegang paras dada–pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 21.53
HEADS = [
    dict(start=0.0, end=3.06, kicker="Kat dapur", title="Paip singki.", pills=[(1.41, "Tengok · Ada dua")]),
    dict(start=3.06, end=11.86, kicker="Ada butang", title="Tukar air.",
         pills=[(6.75, "Lubang tengah"), (7.95, "Semua lubang"), (9.68, "Tekan sini")]),
    dict(start=11.86, end=14.63, kicker="Pilihan", title="Dua jenis.", pills=[(13.11, "Tiang · Dinding")]),
    dict(start=14.63, end=17.61, kicker="Boleh laras", title="Pusing.", pills=[(15.47, "Ke mana-mana")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py): 3 daripada 9, ikut apa yang disebut
    dict(src="work/v1WmT/img/p2c.jpg", start=6.75, end=8.15),    # 2/9 tanpa banner "Safe and durable…" — 2 mod air, "lubang tengah / keseluruhan"
    dict(src="work/v1WmT/img/p8c.jpg", start=13.11, end=14.51),  # 8/9 tanpa label SKU — "tiang dan dinding"
    dict(src="work/v1WmT/img/p3.jpg", start=15.93, end=17.33),   # 3/9 "360° free rotation" — "pusing ke mana-mana"
]   # tiada kad masa "tekan sini" — abang tunjuk butang sendiri dalam footage
CTA = dict(start=17.61, text="Beli di beg kuning")   # mula pada "agak sangat berbaloi" (dari "berminat" CTA cuma 2.0 s)

# --- Owner: "perkataan pertama paip… kuatkan". RNNoise menekan "Paip sing-" (0.1–0.8 s, -40..-50 dB).
# Selepas build.py, ganti 0–1.00 s voice.m4a dengan audio TANPA denoise + "Paip" (0.10–0.32) +9 dB, sambung di 1.00 (jeda):
#   W=work/v1WmT; cp $W/hf/voice.m4a $W/voice_orig.m4a
#   ffmpeg -y -i $W/raw.mp4 -vn -af "highpass=f=80,lowpass=f=12000,loudnorm=I=-14:TP=-2" -ar 48000 -ac 2 -c:a aac -b:a 192k $W/voice_nodn.m4a
#   ffmpeg -y -i $W/voice_nodn.m4a -i $W/voice_orig.m4a -filter_complex "[0:a]atrim=0:1.00,asetpts=PTS-STARTPTS,volume='if(lt(t,0.10),0.2,if(lt(t,0.32),2.8,if(lt(t,0.42),0.3,1)))':eval=frame,alimiter=limit=0.79[a];[1:a]atrim=1.00,asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[o]" -map "[o]" -ar 48000 -ac 2 -c:a aac -b:a 192k $W/hf/voice.m4a
# Cover: python3 -I tools/cover/make_cover.py work/v1WmT/raw.mp4 24.2 work/v1WmT/cover.png --style 3 --title "Paip Singki." \
#   --kicker "Boleh pusing · Ke mana-mana" --pills "Tekan tukar air,Tiang · Dinding,Sangat berbaloi" --pos bottom --y 1180   # teks bawah paip (dipegang paras dada); t 25.1 kepala paip kabur
