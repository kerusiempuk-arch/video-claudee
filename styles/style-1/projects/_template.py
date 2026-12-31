# <Nama produk> (Drive <ID>) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
# Kamera terjunam ke lantai masa ayat pembuka -> ganti gambar segmen itu sahaja (suara kekal), arahan ffmpeg dalam sink_double_bowl_v2.py
REMOVE = [
    # (mula, tamat),  # "aaa" / "okay" / "nah" / ulangan pertama / ayat tak habis — jangan makan bunyi AWAL perkataan selepasnya ("Pe-" dalam "Penutupnya") atau hujung perkataan sebelumnya ("-ti" dalam "kapasiti" sebelum "okay", botol_tyeso_v2); "anti-grip" -> buang, simpan "anti-slip" sahaja
]
SRC_END = 99.0        # hujung SUARA perkataan terakhir CTA ("… beg kuning") + ~0.5 s — kurang daripada itu "-ning" dipudarkan/terputus (gris_pintu, soldering_iron_v2); jangan lebih, owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh); bunyi klik sejurus selepas "kuning" -> senyapkan dalam raw dulu (balang, lihat SKILL.md)
TAIL = 0.45           # kekalkan ~0.45 s terakhir itu: build.py pudarkan suara 0.4 s terakhir (kalau 0, build.py potong semula senyap dan "kuning" terputus); orang berpusing / bunyi lain sebaik lepas "kuning" -> bekukan frame akhir + senyapkan (raw_e.mp4, slipper_fashion)
# angin kuat -> jeda tak dipotong auto: cari jeda/"aa" pada suara yang ditapis, masukkan manual dalam REMOVE (guard_lutut_v4, SKILL.md)
# tiada suara yang boleh guna (bunyi penggera / sembang tak jelas) -> demo senyap: raw_mute.mp4 + SILENCE_DB = -200, CAPTIONS = [], TAIL = 0, label "langkah" (gris_rantai, SKILL.md)
# SILENCE_DB = -200   # video demo (potong/ketuk) yang aksinya senyap: matikan potongan auto, semua potongan manual dalam REMOVE + EXTRA_SFX = [(t, "whoosh", 0.5)] setiap hayunan (sabit.py); footage tamat rapat dgn "kuning" -> tpad/apad 0.5 s dulu (SKILL.md)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5; kepala rapat tepi atas frame → 0.05 (balang)

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 0.0             # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 680       # produk PUTIH lebar di dada (stiker/kertas) -> 1200 + kapsyen kuning, CTA title_y=780, card_y=1460, gambar listing atas kertas x 560 y 770 lebar 460, cover text_up=-380 (stiker_hilux); berdiri di luar + langit kosong atas kepala + produk di pinggang -> 800 + HOOK y=100 & CTA title_y=200, card_y=1520 (guard_lutut_v4); jaring/kain dibentang di paras pinggang + muka tinggi -> 680 + HOOK y=1000, PUNCH_Y 0.05, CTA title_y=900, card_y=1460 (jaring_tingkap_v2); mencangkung, muka kanan + produk di bawah -> 940 + HOOK y=60 & CARD_Y 1450 (drain_sink_kembar); berdiri, muka rendah (dagu ~950) + bumbung kosong di atas -> 1040 + CARD_Y 1450, CTA title_y=200 (tali_ampaian_lubang_v2); berdiri + muka tinggi + baju gelap kosong -> 900 + HOOK y=660 & CTA title_y=660, dua-dua title_color putih (sink_double_bowl_v2); muka tepi kanan + kereta/produk di kiri -> 800 (glass_polish); duduk, muka rendah + paket di dua tangan -> 1280 & CARD_Y 1450, gambar produk y 1410 (pewangi_poket_v3); muka 2 s pertama sahaja, lepas tu close-up tangan + produk -> 760 + HOOK y=1235 tajuk putih & CARD_Y 1450 (drum_housing); muka tinggi semasa hook + baju cerah -> 780 + HOOK y=865 (balang); produk lebar dipegang di dada -> 1160 + CTA title_y=1310 putih, card_y=1460, sticker y 225/295/365, cover text_up=-480 (pelekat_lipas); muka rendah di awal (dagu ~1080) + kemudian dekat kamera -> 1120 (jaring_tingkap); baju bercorak di dada tapi kosong di perut -> 900 (+ CTA title_y=740); atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760; berdiri + kerap tunduk lihat produk: 740; berdiri rapat ke kamera: 890); muka rendah dalam frame / duduk atas produk (kerusi) -> 900; duduk bersila di lantai jauh dari kamera (tikar) -> 800 + PUNCH_Y 0.12; mencangkung, muka kanan atas -> 760 + HOOK y=1185 & CARD_Y 1450 (pelekat_tikus)
# CAPTION_Y_RANGES = [(20.6, 25.4, 1290)]   # (mula, tamat, y) masa cut: close-up produk yang kapsyen biasa akan tutup -> kapsyen turun/naik dalam julat ni sahaja (drain_sink_kembar)
# muka rendah masa hook (dagu ~y 940) kemudian naik ke tepi atas -> CAPTION_Y 980, PUNCH_Y 0.15, CARD_Y 1450; CTA atas dinding kelabu -> title_y=1250 putih, card_y=1480 (scaffolding_v2)
# muka turun rendah di hujung sahaja (dagu ~930) -> CAPTION_Y 900 + CAPTION_Y_RANGES = [(mula, END, 1010)]; close-up muka besar di tengah -> sticker x 750–780; sticker sebelah muka -> tamat ~0.15 s sebelum potongan kalau muka beralih sisi (soldering_iron_v3)
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup; produk kecil di tangan (y 330–1100) hampir sepanjang video -> CAPTION_Y=1160, CARD_Y=1450, HOOK y=50, CTA title_y=960 (testpen_v2)
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # baju biru-hijau (turquoise) -> paksa kuning; paksa warna; default auto: baju/latar biru, baju ungu/merah → kuning; latar KELABU (pintu kereta, logam) tak dikesan auto → paksa kuning; kapsyen atas produk hitam -> paksa kuning ni; kain/produk hijau → guna baris ni; produk ungu/biru di tangan / baju kelabu-biru / kelabu + latar hijau -> paksa kuning ; produk ada zip/pam biru -> paksa kuning; produk jernih (balang/kaca) + tangan di belakang kapsyen -> paksa kuning (balang_3_beradik)
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # muka gelap depan dinding cerah (auto kata ok) -> {"exposure": 0.3, "shadows": 0.25, "blacks": 0.05}
#                     # bilik dinding kuning (auto pudar) -> {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}
#                     # dinding kuning + muka gelap walaupun YAVG okay -> {"exposure": 0.2, "shadows": 0.25, "blacks": 0.05}
#                     # langit terang + muka agak gelap (YAVG ~120) -> {"exposure": 0.1, "shadows": 0.3, "blacks": 0.05}
#                     # bilik malap + tangan gelap, tiada muka (YAVG ~112, auto kata ok) -> {"exposure": 0.2, "shadows": 0.25, "blacks": 0.05}
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
#                     # dinding terang + baju & muka gelap (auto kata "ok") -> {"exposure": 0.25, "shadows": 0.35, "blacks": 0.05}
#                     # lawan cahaya (langit terang, muka + baju gelap) -> {"exposure": 0.2, "shadows": 0.5, "blacks": 0.1}
#                     # muka gelap depan dinding cerah + baju kelabu gelap (auto kata ok) -> {"exposure": 0.2, "shadows": 0.3, "blacks": 0.05}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)]) — 1–3 perkataan; [] = tiada kapsyen
    # (1.36, [("Zaman", 0.00, False), ("sekarang", 0.64, False)]),
]
HOOK = dict(end=3.0, y=100,  # muka tinggi + baju cerah -> y=640 + title_color putih + CAPTION_Y 940 (magnetic_frame_v3); produk di lantai + kepala tinggi -> y=1190 & CARD_Y=1480 (tikar_kemping); tajuk atas baju gelap -> title_color=(255, 255, 255); muka tinggi (tajuk tutup mata) -> y=540 + tajuk pendek (dagu lebih rendah / title_color putih -> y=660) + CAPTION_Y 900; tajuk tutup mata -> y=1185 + CARD_Y=1450 (kena kepala sahaja -> y=70; hampir kena cermin mata -> y=50); end = hujung ayat pembuka (boleh ~8s supaya 2 pilihan sempat disebut); select_at = bila setiap pilihan DISEBUT; produk serbaguna -> 3 tempat guna (Kemping/Memancing/Rumah); produk outdoor 'sesuai untuk kaki kamping/memancing' -> kicker nama produk, title 'sesuai', pilihan Kaki kamping/Kaki memancing; senarai tempat letak produk -> 3 pilihan = 3 tempat (pelekat_tikus); 3 saiz disebut di awal -> 3 pilihan = 3 saiz (balang_3_beradik)
            kicker="<produk> paling", title="<katakunci>",
            options=[("<pilihan A>", "01"), ("<pilihan B>", "02")], select_at=[1.0, 2.0])  # boleh 3 pilihan ("03")
SECTIONS = [  # 4 isi jelas -> "1 / 4" … "4 / 4"; (mula, tamat, "kelebihan", "tip" atau "langkah" (demo cara guna: produk → ambil → sapu, gris_rantai), "1 / 3", subtajuk)
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut) — x 50/80/110, y 250/320/390; senarai 3 benda -> y 260/340/420, sudut 2/-1.5/1.5 bertindan; kamera bergerak + muka tukar sisi -> tamatkan sticker, yang seterusnya di sisi lain (jaring_tingkap_v2); 4 benda + tiada muka -> y 260/340/420/500 (balang_3_beradik)
    # masalah produk biasa disebut dulu? 3 sticker "… ✗" sebelum SECTIONS, kemudian "… ✓" dalam seksyen kelebihan
]
CIRCLES = []  # (mula, tamat, cx, cy, r, label, label_x, label_y)
COVERS = [  # close-up produk + baju kosong di atasnya -> text_up=600 (guard_lutut_v4); cover photo (tools/cover.py) – at = masa video ASAL; 2 pilihan (produk+muka, close-up/hasil; tiada muka → A produk penuh frame paling tajam, B close-up sudut lain; 3 point setiap satu)
    # duduk + produk nipis di tangan -> text_up=-560; close-up kotak atas meja tanpa muka -> text_up=300 (soldering_iron_v3)
    # dict(at=4.2, name="<Nama Produk>", points=["<point 1>", "<point 2>", "<point 3>"]),   # nama di tengah + 2–3 point kotak putih mendatar (lalai owner); produk di paras perut tertutup teks -> text_up=150; produk di paras perut + baju kosong di atasnya -> text_up=110 (balang); teks kena dagu + produk besar di belakang (jaring/kain) -> text_up=-240; produk dada/perut + muka di atas -> text_up negatif (-380 berdiri, -420 produk nipis di dada, -540 close-up lantai, -480 produk di lantai + tangan tunjuk bahagian, -480 berdiri pegang produk kecil di paras perut, -560 duduk pegang produk di dada/perut; close-up produk di tangan tanpa muka -> +570 atas produk) = teks di bawah produk; mencangkung pegang produk -> text_up=-560; close-up slipper di tangan -> text_up=-600 (slipper_fashion)
]
PHOTOS = []  # (produk dipegang rendah + langit kosong -> kanan atas bawah sticker: x 680, y 440, lebar 345, guard_lutut_v4) (produk dipegang di paras dada -> x 600, y 1230, lebar 400, selepas hook) gambar produk dari owner (listing): (mula, tamat, "<nama>_assets/x.jpg", x, y, lebar, sudut) – fail relatif kepada folder ni;
#              kad putih senget di kanan bawah kapsyen (y≈770; CAPTION_Y 740 -> y≈830; CAPTION_Y 900 (duduk) -> y≈990, potret lebar 260, landskap 420, x 520–680, lebar 340–520, sudut ±2.5–3), pop bila ayat sepadan disebut
#              kad hook tutup produk dipegang rendah -> gambar produk semasa hook y 850; close-up tangan tanpa muka / muka kiri atas -> gambar atas kanan y≈285 (contoh: kiub_rubik_v2.py)
BIG_WORDS = []  # (mula, tamat, perkataan, titik_merah) – perkataan besar sekejap di tengah video, cth. (11.1, 12.4, "berbuih", True); "lebih menjimatkan kos" -> "jimat"; "sangat kuat" sebelum CTA -> (t, cta_title_at, "kuat", True)
CTA = dict(title="<katakunci>",  # tajuk atas baju gelap -> title_color=(255, 255, 255); utamakan perkataan yang disebut di hujung (cth. "murah"), kalau tiada ulang tajuk hook; produk/seluar gelap di belakang tajuk -> title_y=1270 putih, card_y=1460 (pelekat_tikus)
           title_at=0.0, title_y=230, card_at=0.0, card_y=1180,  # duduk + set besar di riba -> title_y=840, card_y=1520; orang duduk / produk di riba-dada -> card_y=1460; muka tinggi dalam frame (tajuk tutup muka) -> title_y=840 (880 bila CAPTION_Y=740); berdiri + muka tinggi + produk dipegang rendah -> title_y=840, card_y=1460; berdiri + produk dipegang di paras dada (840 tutup produk) -> title_y=200, card_y=1460; baju gelap (tajuk hitam tenggelam) + ruang atas kepala -> title_y=195, card_y=1460; baju biru muda + slipper di paras perut -> title_y=850, card_y=1480 (slipper_fashion)
          
           # title_color=(255, 255, 255),  # latar tajuk gelap -> putih + bayang; muka tinggi + produk di dada -> title_y=1290, card_y=1460 (bawah tangan, atas kad)
           card_label="<Produk>", name="<Produk>", tags="a · b · c",  # maks 3 tag pendek (1–2 perkataan)
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
