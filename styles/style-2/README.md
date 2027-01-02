# Style 2 — Talking head / review produk (TikTok, 9:16)

Cara guna: beri Claude **link Google Drive** video dan cakap **"edit style 2"**.
Claude ikut `.claude/skills/edit-style-2/SKILL.md`. Dirender dengan **HyperFrames** melalui `build.py`:
video mentah + config projek (`projects/<nama>.py`) → projek HyperFrames → `hyperframes render`.

Contoh yang diluluskan: `projects/boxer.py` (review boxer lelaki). Templat: `projects/_template.py`.

## Rupa
| Elemen | Gaya |
|---|---|
| Format | Menegak 1080×1920, 30 fps |
| Caption | Satu baris di **dada** (bawah dagu), Inter 700 56 px putih atas jalur gelap lut sinar; perkataan muncul satu-satu ikut suara (karaoke). Kata kunci: **kotak putih** (`box`) atau *serif italik* (`serif`, Playfair Display) |
| Hook | Pil putih "✳ review **topik**" dalam 3 saat pertama (y 860; produk dipegang paras dada → y 1250 di bawah produk, contoh `projects/kain_lap_buluh.py`) |
| Kad | Kad putih bucu bulat di bahagian **bawah** (atas kaki, tak tutup muka/produk): `vs` (lama ~~dipangkah~~ → baru ✓; kicker `ZAMAN SEKARANG`, atau `SEBELUM NI` bila dibuka dengan "sebelum ni pakai X" – contoh `projects/kain_lap_buluh.py`), `icon` (tajuk + ikon), `check` (senarai ✓ ditanda ikut percakapan), `chips` (saiz & bulatan warna). Label kecil biru monospace (`01 · SELESA`), tajuk tebal + satu perkataan serif italik biru. Tiada perbandingan / barang dapat / warna-saiz / "tanpa" → terus buka dengan kelebihan `01`. Ringkasan umum sebelum CTA (cth. "lasak, heavy duty") → kad `icon` penutup **tanpa nombor** (`LASAK` · Heavy *duty*) selepas rail tamat (contoh `projects/beg_kanvas.py`); kelebihan penting diulang sebelum CTA (cth. "tak berkarat") → kad penutup `TAHAN` · Tak *berkarat* (contoh `projects/gergaji.py`). Bunyi selepas perkataan terakhir ("aduh", "ni") → `AUDIO_END` (masa asal) bisukan suara, video & CTA kekal Buka dengan situasi + apa yang dibawa → `check` `01 · BALIK KAMPUNG` · Bawa *banyak*; kegunaan lain disebut selepas kad penutup → kad `check` `LAGI` · Kemas *rumah* tanpa nombor sebelum CTA (contoh `projects/beg_guni.py`) |
| Kad gambar produk (`IMAGES`) | Screenshot listing owner (potong dulu: `scripts/crop-listing.py`, simpan dalam `assets/products/<produk>/`) jadi kad bucu bulat di tengah (lebar 680 px, y 750 — antara caption dada dan kad bawah), footage di belakang di-blur + digelapkan, SFX sparkle. Padankan gambar dengan apa yang disebut ketika itu; maksimum ~3 kad, setiap satu ~1.4 s, tidak berturut-turut; langkau gambar yang dakwaannya tak disebut (cth. "50 ml untuk 10 liter", hadiah, collage jenama). Contoh `projects/fuel_cleaner.py`: "mana-mana motor" → semua jenis motor, "prestasi merosot" → restore lost power, "ke dalam tangki minyak" → tuang ke tangki |
| Garis progress | Garis biru menegak di kiri + label pil biru (`01 Selesa`, `02 Udara`…) turun setiap langkah; `RAIL hide=[(mula, tamat)]` sorok label bila kena muka |
| CTA | Footage digelapkan biru tua, ringkasan ✓ semua kelebihan, butang kuning **"Tekan *beg kuning*"**. Video asal habis terus selepas "beg kuning" (tiada senyap untuk `SRC_END`) → mulakan CTA lebih awal (pada ayat sebelum "berminat", kad terakhir dipendekkan) supaya senarai CTA ≥ 2 s (contoh `projects/detergent_diy.py`) |
| Warna | Biru `#2F6BFF`, kuning `#FFC93C`, oren `#D97757`, putih, biru tua `rgba(14,22,52,.62)` |

## Automatik dalam `build.py`
- **Potong senyap** > 0.3 s (PAD 0.15, jeda tinggal ~0.3 s supaya sambungan tak terputus); bahagian dalam `REMOVE` (aaa / emm / okay / ulangan / gagap) dibuang.
- **Punch-in** 1.07 pada setiap jump cut (selang-seli, kepala tak terpotong).
- **Suara utama sahaja**: bunyi latar dibuang (highpass + RNNoise + lowpass), suara −14 LUFS.
- **Video gelap dicerahkan** (purata luma bahagian yang tinggal selepas potong < 105 → `hyperframes media-treatment`).
- **Sound effect**: pop (pil/ikon/chip), whoosh (kad masuk), click (✓, pangkah), sparkle (nama produk), ping (butang CTA).

## Aliran kerja
Gambar frame draf → preview video draf → render akhir selepas diluluskan.

## Fail
- `build.py` — enjin Style 2.
- `projects/` — config setiap video (`boxer.py` contoh, `_template.py` templat).
- `sfx/` — sound effect (pustaka terbina HyperFrames).
- `scripts/download-drive.sh` — muat turun dari Google Drive.
- `scripts/find-fillers.sh`, `scripts/energy.py` — cari "aaa/okay", jeda dan titik potong.
- `scripts/transcribe-clips.sh` — transkripsi banyak klip pendek sekali gus (model dimuat sekali; 8 klip ~10 s), untuk semak setiap sambungan dengan cepat.
- `scripts/aa-split.py` — cari titik "aa" yang melekat bertukar jadi perkataan ("aa walaupun").
- `scripts/blur-plate.py` — kaburkan plate nombor kenderaan (kecil, di latar) ikut gerakan kamera, sebelum `build.py`; guna output sebagai RAW untuk build & cover (contoh `projects/detergent_diy.py`).
- `scripts/track-plate.py` — kaburkan plat kecil bila kamera banyak bergerak / orang lalu di depan: jejak templat (`--auto`), kedudukan manual (`--keys`), kotak tetap (`--fixed`); semak helaian crop tiap julat (contoh `projects/toilet_portable.py`).
- `assets/products/toyo_4t_fuel_cleaner/` — 8 gambar listing TOYO-G 4T Fuel System Cleaner untuk `IMAGES` (contoh `projects/fuel_cleaner2.py`).
- `assets/products/tikar_camping/` — 9 gambar listing tikar camping untuk `IMAGES` (contoh `projects/tikar_camping_sungai.py`).
- `scripts/blur-banner.py` — kaburkan tulisan banner/poster berwarna di latar (orang via MODNet & produk gelap kekal tajam), sebelum `build.py`; guna output sebagai RAW (contoh `projects/paip_singki.py`).

- **Perkataan disebut perlahan** → `VOICE_BOOST = [(mula, tamat, dB)]` (masa asal) dalam projek; suara dikuatkan selepas loudnorm + limiter (contoh `projects/wire_rope.py`).
- **Cover**: produk dipegang di paras dada (gulungan kecil, cth. wire rope) → alih kotak cover ke paras kaki dengan `--y 1250` supaya tak tutup produk Sama untuk botol kecil dipegang di tangan dengan muka pandang kamera (cth. Pet Chews).
- **Kad masalah → tanda**: penutur sebut masalah lepas tu tanda-tandanya sebelum kenalkan produk → `01 · ATASI` + `02 · TANDA` (kad check), contoh `projects/pet_chews.py`.
- **Mainan belajar / puzzle nombor**: `01 · SESUAI` → `02 · NOMBOR` → `03 · OPERASI` → `04 · WARNA` → `ANAK BELAJAR` (tanpa nombor) → CTA, contoh `projects/puzzle_matematik.py`.
- **Perkataan pendek terputus** (cth "Nampak," antara dua jeda): PAD 0.15 (default) + `VOICE_BOOST` pada suku kata yang perlahan ("-pak", contoh `projects/kain_lap_buluh.py`).
- **Demo tanpa suara** (bilas bawah paip, bunyi air sahaja): kekalkan ~2.5 s sebagai b-roll, buang selebihnya dalam `REMOVE` (contoh `projects/kain_lap_buluh.py`).
- **Sebutan tak jelas**: kelantangan sama dengan ayat lain tapi sebutan kabur → buang seluruh ayat (semua take), jangan `VOICE_BOOST`.
- **Arahan kepada jurukamera** (cth. "fokus ke ni lah") dibuang terus dalam `REMOVE` (contoh `projects/beg_waterproof.py`).
- **Cover beg besar tergantung di sisi badan** (dada → lutut, muka pandang kamera) → kotak cover ke bawah dengan `--y 1450` supaya tak tutup beg (contoh `projects/beg_waterproof.py`).
- **Stand / pelapik beroda** (peti sejuk, mesin basuh): kad Sesuai → Laras → Tapak (berkaki & beroda) → Kuat → Cuci → Gerak (contoh `projects/stand_roller.py`).
- **Cover duduk bersila di lantai, produk panjang di paras pinggang** → kotak cover di lantai bawah produk dengan `--y 1340` (contoh `projects/stand_roller.py`).
- **"aa" melekat pada perkataan seterusnya** ("aa nak letak") → buang "aa" sahaja, "nak" kekal penuh; uji sambungan dengan transkripsi (contoh `projects/stand_roller.py`).
- **Patch / koyok, duduk di meja, produk dipegang bawah dagu**: kapsyen `CAPTION_Y = 1330`, hook y=1470, kapsyen CTA di bawah butang; kad Dapat 1 pack → Cara pakai → Buka → Waktu → Jimat → Sesuai; cover `--y 1340` atas meja, bawah pek (contoh `projects/taichi_patch_5pack.py`).
- **Balang / bekas simpanan, duduk bersila, balang dipegang bawah dagu**: kapsyen `CAPTION_Y = 1330`, hook y=1470, kapsyen CTA di bawah butang, `RAIL side="right"`; kad Simpan → Kedap udara → Kerepik → Jernih; cover `--y 640` di dada, tiga balang nampak (contoh `projects/balang_3_beradik.py`).
- **Frame / bingkai gambar, produk lebar di dada–pinggang, muka di kiri**: kapsyen `CAPTION_Y = 1325`, hook y=1225, rel `side="right"`; kad Letak → Senang dilihat → Magnet → Buka & tutup → Tukar isi → Harga; cover `--y 1350` di kaki (contoh `projects/magnetic_frame.py`).
- **Boxer / seluar bercorak, duduk bersila & bentang produk**: kad Getah pinggang (*steady*) → Selesa (tak ketat, tak longgar) → Corak (`vs`: Boxer biasa → Corak lain) → Kain (*lembut*); `CAPTION_YS` ikut dagu, hook y=1500 bawah produk, rel `side="right"`, kapsyen CTA `"below"`; cover `--y 1450`, 3 pil (contoh `projects/boxer_corak.py`).
- **Boxer kain lembut, berdiri, boxer paras pinggang** (contoh `projects/boxer_corak2.py`): kad Zaman sekarang (`vs`: Spender → Boxer) → Kain → Udara → Selesa; CTA mula pada "elastik"; kapsyen 745 → 655, hook y=1500 bawah boxer, `label_x=[124, 690, 96]` ikut muka, kapsyen CTA `"below"`; cover t=1.1 `--y 1480`, 3 pil. "Lelaki, okey": potong selepas "-ki", bukan pada lekuk sebelum "-ki".
- **"Ui" sebelum sapaan** ("Ui geng") → buang "ui" sahaja, "geng" kekal dan disatukan dengan kapsyen ayat pertama (contoh `projects/boxer_corak.py`).
- **Patch herba, berdiri di padang** (contoh `projects/taichi_patch_padang.py`): kad tambahan `HERBA` · Pelekat *herba* dan `LELAKI` · Rasa *lemah*? (hanya bila disebut); kapsyen turun sementara dengan `CAPTION_YS` bila badan membongkok tunjuk pinggang; kapsyen panjang dipecahkan bila sama paras dengan label rel; cover `--y 560` di dada, atas pek.
- **Patch herba untuk lelaki penat, berdiri di dalam rumah** (contoh `projects/taichi_patch_hijau.py`): kad Lelaki → Sesuai → Cara guna → Jimat → Herba; kapsyen ~720 ikut dagu, `HOOK y=1430`, label "Cara guna" ke kanan (`label_x`) bila muka di kiri; bunyi hidu dibuang; cover `--y 1390`.
- **Rakaman berangin**: tapis rumble dahulu (highpass + RNNoise + highpass 180 Hz) sebelum cari titik potong, dan transkripsi setiap bunyi pendek berasingan – "okey" pendek mudah terlepas (contoh `projects/taichi_patch_padang.py`).
- **Pewangi poket 6 perisa, berdiri, kamera naik turun** (contoh `projects/perfume_poket.py`): kad Letak → Ketahanan → Perisa (3) → Lagi perisa (3, "Ada *6 semua*") → Senang dibawa; `CAPTION_YS` ~80 px bawah dagu, `RAIL side="right"` + `hide`, hook y=1310; cover `--y 1340`, 3 pil.
- **"aa" kedua sebelum perkataan** ("okey, aa, *aa* pelbagai"): transkripsi panjang nampak bersih – kira juga bunyi vs suku kata, dan transkripsi perkataan itu sahaja (contoh `projects/perfume_poket.py`).
- **Teko / jag banding dengan yang lama** (contoh `projects/teko_tyeso.py`): kad Tukar teko → Warna → Terbalik → banding "TEKO LAMA · TYESO" (Tumpah → Tak tumpah) → Picu → Desain; produk dekat tanpa muka → kapsyen 1325 di badan bawah produk, CTA di bawah butang; cover `--y 640`.
- **Teko lama lawan teko baru sepanjang video** (contoh `projects/teko_tyeso2.py`): kad Tukar teko → Jenama → Bila terbalik (Tumpah → Tak tumpah) → Picu → Teko lama · Tyeso (Tiada picu → Ada picu) → Design & warna → Pemegang; kapsyen ikut syot (dada bila muka nampak, 1325 bila produk dekat), label rail disorok bila muka lalu di kiri; cover `--y 1480`.
- **"haa" melekat di depan "Ini" / "Sebab"** → banding jalur frekuensi vokal, buang "haa" sahaja, perkataan kekal penuh (contoh `projects/teko_tyeso.py`).
- **Minyak gris / pelincir, demo sapu dekat kamera**: kad Bunyi → Cara guna → Penyelesaian (`vs` Ada bunyi → Minyak gris) → Tahan lama → Jimat; CTA mula pada "beli ni", baris terakhir "Sekali dengan berus"; kapsyen `CAPTION_Y = 1325`, hook y=1225, `CAPTION_YS` naik ke 655 masa gambar produk; cover `--y 720` di dada, atas balang + berus (contoh `projects/minyak_gris_brush.py`).
- **Drain sink satu bowl, duduk, produk di sisi dada** (contoh `projects/drain_sink_single.py`): kad Material → Laras → Penutup → Dari luar; CTA mula pada "nak pasang pun senang"; label rel pendek ("Laras") + `label_x` 96 bila kepala rapat dengan label; cover `--y 1470`, 2 pil.
- **Lampu meja lipat** (contoh `projects/lampu_meja_lipat.py`): kad Belajar → Laras → Simpan → Sentuh → Cahaya → "Dia padam" → Sesuai; caption naik ke 592 masa lampu menyala; hook di dinding kosong kiri kepala (x=44, y=330); cover t=38.2 `--y 560`, 2 pil.
- **Beg telefon kalis air, berdiri, tergantung di leher, kamera naik turun** (contoh `projects/beg_telefon.py`): kad Tali → Hujan → Lock → Kerja → Jernih (*touchscreen*); `CAPTION_YS` ikut dagu, hook x=655 y=440 di dinding kanan kepala, rel `side="right"`, kapsyen CTA `"below"`; gambar `assets/products/beg_telefon_waterproof/crop/p4_hujan_motor_crop.jpg` bila sebut "naik motor"; cover `--y 1450` bawah produk.
- **Set sudu / bekal dalam bekas, duduk, kamera naik turun** (contoh `projects/set_sudu.py`): kad Bekal anak → Dapat sekali (garfu, sudu, chopstick) → Simpan → Harga → Warna; CTA mula hujung "warna biru"; `CAPTION_YS` ikut dagu, ~460 atas produk masa close-up, hook y=1010 di dada, kapsyen CTA `"below"`; cover t=2.6 `--y 850`, 2 pil. Ejaan: sudut→sudu, garpu→garfu, warna jauh→hijau, warna bush→putih.
- **Paip singki fleksibel, berdiri, kamera naik turun** (contoh `projects/paip_singki_fleksibel.py`): kad Pusing → Batang solid → Aliran air → Pemegang krom; CTA mula pada "bersinar"; `CAPTION_YS` dada 760 → bawah kepala paip 1325 → 760 → 1000, hook x=560 y=960, kapsyen CTA `"below"`; potong "aa" depan "warna" dan "-key" depan "berminat" ikut spektrogram; cover t=20.88 `--y 585 --bright 0.12`, 2 pil. Ejaan: bahagia→bahagian, bersina→bersinar.
- **Gam pakaian, duduk di meja, produk di dua tangan** (contoh `projects/gam_pakaian.py`): kad Buka sekolah → Gam → Sesuai → Cara guna → Lepas guna; CTA mula pada "Berminat"; kapsyen 1330, hook x=390 y=1000 antara dua produk, rel kanan label 1 perkataan + `hide`, kapsyen CTA `"below"`; cover `--y 1370`.
- **Koyok / pelekat halia, berdiri, pek paras pinggang, kamera bergerak** (contoh `projects/koyok_halia.py`): kad Sesuai (*lenguh*?) → Tampal saja → Herba → Rasa *berangin* (ikon wind) → Angin; CTA mula pada "Sangat selesa"; `CAPTION_YS` ikut dagu, `label_x` 600 bila muka di kiri → 124 bila di kanan, kapsyen CTA di bawah butang; cover `--y 640` di dada, 2 label.
- **"Okey" sangat pendek (~0.1 s) antara ayat**: transkripsi biasa terlepas – transkripsi bunyi itu berasingan, kalau "Okey?" buang sekali dengan "aa" selepasnya (contoh `projects/koyok_halia.py`).
- **Sandal / clog berlubang, berdiri, produk beralih dada → paha → close-up** (contoh `projects/sandal_lubang.py`): kad Design → Udara → Tapak (tebal & *grip*) → Jalan basah → Tapak dalam; kapsyen 1380 bawah tangan masa sandal di dada, 655 + kad `top=790` masa tapak ditunjuk di paha, 440 masa close-up; hook x=305 y=1510, kapsyen CTA `"below"`; muka gelap bawah matahari → `BRIGHTEN` exposure 0.12; "aa" melekat pada "tengok" → buang kedua-duanya; cover t=11.3 `--y 1370`, 3 pil. Ejaan: gerit→grip, licing/leceng→licin, spira→spiral.
- **Slipper / clog, dipakai di kaki, muka hanya masa CTA** (contoh `projects/slipper_clog.py`): kad Siap ada (tali & *span*) → Tapak *anti-slip* → Berlubang (udara *lancar*) → Belah dalam (*selesa*); CTA mula pada "Berminat"; kapsyen 1325 bawah kaki, naik ke 655 atas seluar bila kaki rendah, 470 bila tapak diangkat, hook x=350 y=1150, kapsyen CTA `"below"`; cover `--y 1400`, 3 pil, slipper dekat kamera.
- **Bunyi latar kuat di luar rumah** (senyap langsung tak dikesan): cari jeda pada audio bersih (`speech-islands.sh`) dan masukkan ke `REMOVE` sendiri; "haa" melekat depan "siap" / "belah" → potong di hujung vokal, lepas tu transkripsi audio preview (contoh `projects/slipper_clog.py`).
- **Plat motosikal di latar, kamera bergerak laju** → `track-plate.py` dengan `--keys` setiap bingkai masa kamera menyapu + `--box 84,56` (arahan penuh di hujung `projects/slipper_clog.py`).
