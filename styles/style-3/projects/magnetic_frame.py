# Magnetic Frame A3 (Drive 1BSi_6t3-rLUCB1GLx2mUvjwCvRzFZbaP) — Style 3 (produk sama dgn style-1 magnetic_frame*.py, style-4 magnetic_frame.py; video lain)
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/magnetic_frame.py work/v1/hf

REMOVE = [
    (1.43, 1.60),    # "aa" (blob 1.29-1.41 = hujung "Magnetic", simpan)
    (7.30, 7.84),    # "aa"
    (12.55, 13.02),  # "poster" ulangan kedua
    (13.28, 13.90),  # "semua," ulangan (simpan "apa … semua boleh")
    (14.43, 14.89),  # "aa"
    (20.76, 21.20),  # "okay, aa"
]
SRC_END = 31.00      # selepas "…beg kuning"; 31.3 dia mula turunkan frame
TAIL = 0.1

# Kepala di atas frame (y ~10–25 %), frame dipegang paras dada–pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 25.44
HEADS = [
    dict(start=0.0, end=4.68, kicker="Saiz", big=[(1.49, "A3")], sub="frame magnetic.", pills=[(2.9, "Baru dapat 10 pieces")]),
    dict(start=4.68, end=7.58, kicker="Letak gambar", title="Sangat cantik."),
    dict(start=7.58, end=11.85, kicker="Boleh letak", title="Semua boleh.",
         pills=[(7.70, "Gambar"), (8.98, "Lukisan"), (10.57, "Poster")]),
    dict(start=11.85, end=17.20, kicker="Nak tukar", title="Senang.",
         pills=[(13.08, "Buka kat dalam"), (14.64, "Tanggalkan"), (15.75, "Tukar yang lain")]),
    dict(start=17.20, end=20.10, kicker="Lekat", title="Kat dinding.", pills=[(19.05, "Sangat sesuai")]),
    dict(start=20.10, end=21.84, kicker="Yang penting", title="Harga murah."),
]
IMAGES = []   # tiada screenshot listing lagi — minta dari owner
CTA = dict(start=21.84, text="Beli di beg kuning")

# "Frame Magnetic" di awal tenggelam oleh RNNoise (~35 dB lebih perlahan; owner: "sebutan tak jelas").
# SELEPAS build.py (rebuild tulis ganti voice.m4a), sambung audio TANPA denoise untuk 0–0.81 s (masa potong):
#   W=work/v1; cp --update=none $W/hf/voice.m4a $W/voice_orig.m4a
#   ffmpeg -v error -y -i $W/raw.mp4 -vn -af "highpass=f=80,lowpass=f=12000,loudnorm=I=-14:TP=-2" -ar 48000 -ac 2 -c:a aac -b:a 192k $W/voice_nodn.m4a
#   ffmpeg -v error -y -i $W/voice_nodn.m4a -i $W/voice_orig.m4a -filter_complex \
#    "[0:a]asplit[n1][n2];[n1]atrim=0.74:1.43,asetpts=PTS-STARTPTS,volume='if(lt(t,0.05),0.2,1.5)':eval=frame[a1];[n2]atrim=1.60:1.72,asetpts=PTS-STARTPTS,volume=1.5[a2];[a1][a2]concat=n=2:v=0:a=1,alimiter=limit=0.79[a];[1:a]atrim=0.81,asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[o]" \
#    -map "[o]" -ar 48000 -ac 2 -c:a aac -b:a 192k $W/hf/voice.m4a
