# Kuali + penutup, versi 4 (Drive 12hINdY93ifwlfGyScz9xT-jSES07YGWx) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/kuali4.py work/v1/hf

REMOVE = [
    (3.40, 3.79),    # "haa" sebelum "pemegang dia panjang"
    (8.05, 9.76),    # "haa, kita tutup" — ulangan, simpan "kita tutup" kedua
    (27.30, 30.06),  # "Berminat dengan kuali, tak…" — ambil pertama gagal, simpan ulangan penuh
]
SRC_END = 34.55
TAIL = 0.1

# Kepala di bahagian atas frame (y ~0–25 %), kuali di bawah → tajuk, CTA & gradien di BAWAH (macam kuali.py).
POSITION = "bottom"

END = 26.35
HEADS = [
    dict(start=0.0, end=2.56, kicker="Tengok ni", title="Ada penutup.", pills=[(1.0, "Siap sekali")]),
    dict(start=2.56, end=7.08, kicker="Pemegang", title="Panjang.",
         pills=[(2.7, "Kuali"), (4.1, "Penutup pun"), (5.6, "Selesa")]),
    dict(start=7.08, end=11.84, kicker="Bila tutup", title="Wap keluar.",
         pills=[(8.3, "Ada ruangan"), (10.2, "Gas · wap panas")]),
    dict(start=11.84, end=16.58, kicker="Pemegang", title="Kiri kanan.",
         pills=[(12.3, "Kuali lama"), (15.3, "Silap angkat")]),
    dict(start=16.58, end=20.84, kicker="Hati-hati", title="Minyak merecik.",
         pills=[(17.6, "Terkena kita"), (19.4, "Tiada penutup")]),
    dict(start=20.84, end=22.92, kicker="Kuali ni", title="Tak melekat.", pills=[(21.4, "Dia tebal")]),
]
IMAGES = []  # tiada screenshot listing lagi — minta owner
CTA = dict(start=22.92, text="Beli di beg kuning")   # mula pada "Berminat dengan kuali…"
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 33.2 work/v1/cover.png --style 3 --title "Non-Stick." \
#   --kicker "Kuali · Ada penutup" --pills "Pemegang panjang,Ada ruangan wap,Kuali tebal" --pos bottom --y 1200
