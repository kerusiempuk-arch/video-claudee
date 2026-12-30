# Style 3 — Tajuk atas / product talking head (TikTok, 9:16)

Cara guna: beri Claude **link Google Drive** video mentah dan cakap **"edit style 3"** (hantar sekali gambar produk jika mahu kad gambar).
Claude ikut `.claude/skills/edit-style-3/SKILL.md`. Dirender dengan **HyperFrames** melalui `build.py`:
video mentah + config projek (`projects/<nama>.py`) → projek HyperFrames → `hyperframes render`.

Rujukan: video boxer (Drive `1hHKM5lkYPdj2YYQVw6qiHSPtgzrcHYP5`), dibina semula dalam `projects/boxer.py`. Templat: `projects/_template.py`.

## Rupa
| Elemen | Gaya |
|---|---|
| Format | Menegak 1080×1920, 30 fps, font **Plus Jakarta Sans** (`fonts/`) |
| Gradien | Gelap lembut di atas (0–820 px) sepanjang video supaya tajuk putih jelas |
| Tajuk (`HEADS`) | Tengah atas, atas kepala: **label kecil** huruf besar berjarak (`S E T I A P  H A R I`, 28 px) + **tajuk besar bertitik** (800, 96 px, "Lain warna."). Tukar setiap ayat/idea. Masuk blur→tajam, keluar tajam→blur |
| Pil | Pil putih teks hitam di bawah tajuk, muncul satu-satu bila disebut ("Ahad · Hijau", "Tak tulis brand") |
| Nombor besar | Ganti tajuk dengan nilai besar (210 px) yang bertukar ikut suara: "3XL → 5XL", "2× → 3×", atau kiraan "2 → 4 → 6 → 10" (satu nilai setiap nombor disebut, `projects/pelekat_tikus.py`) + ayat kecil + (pilihan) garis hijau Julat yang disebut ("kosong sampai sembilan") → `big=[(t,"0"),(t,"9")]` (contoh puzzle). |
| Kad gambar produk (`IMAGES`) | Gambar listing produk bucu bulat di tengah (lebar 1000 px), footage di belakang blur + digelapkan. Screenshot telefon dipotong dulu dengan `scripts/crop-listing.py` (buang bar hitam / status bar / butang). Bila `POSITION = "bottom"` kad naik ke y 190 supaya tak tindih tajuk (contoh `projects/seluar.py`). Jangan guna gambar listing yang ada jenama/bendera negara lain (contoh "Singapore Dream", `projects/trashbag.py`). **Padankan gambar dengan apa yang ditunjuk/disebut ketika itu** (bukti: "Bilas air" di hujung demo bilas, pek produk pada "Hasilnya.", "Banyak guna" masa sebut pinggan/mangkuk/dapur); jangan tutup footage bukti (kad terakhir tamat sebelum hasil demo nampak — contoh `projects/lighter.py`: kad "sliding switch" tamat sebelum api keluar); gambar yang dakwaannya tak disebut tak dipakai (contoh `projects/kainlap.py`). **Kad kaburkan footage — guna hanya bila footage TIDAK tunjuk bukti itu** (owner): jangan letak kad masa orang sedang demo ciri tu (angkat baldi, tunjuk tempat tisu, tunjuk tapak anti-slip); maksimum ~3 kad (contoh `projects/potty.py`). Kad yang sama dengan demo yang sedang ditunjuk (buka pelekat) muncul lewat — pada perkataan terakhir yang sepadan, ≥ 1.4 s — supaya demo sebenar nampak dulu. Screenshot yang ada tab halaman web di atas ("Description · Specifications") — potong jalur tu dulu (`projects/pelekat_tikus.py`) Langkau gambar listing yang ada lencana harga/promo/penghantaran yang tak disebut ("80% OFF") (contoh puzzle). Banner dakwaan di atas / label SKU di bawah gambar yang tak disebut → potong, guna gambarnya sahaja (contoh `projects/paip_singki2.py`). |
| Produk gelap + baju gelap | (contoh `projects/seluar_trek_sekolah.py`, owner: simpan) Seluar hitam depan baju hitam susah nampak → kad listing **dibenarkan walaupun orang sedang tunjuk ciri itu** (poket zip, poket tepi), satu kad setiap idea ~1.4 s, tak berturut-turut. "Pelbagai saiz" → gambar listing seluar besar + kecil; potong jalur "Available color" kalau warna tak disebut. Cover: cerahkan frame dulu, teks di bawah tag seluar (`--y 1540`). Gambar siap: `assets/products/seluar_trek_sekolah/` |
| CTA | Pil kuning **"Beli di beg kuning"** di atas + anak panah ⌄⌄ kuning melantun, hingga tamat |
| Kedudukan bawah | `POSITION = "bottom"` bila kepala **atau produk** di bahagian atas frame (contoh kipas atas dashboard, `projects/kipas.py`): tajuk (y 1240), butang kuning (y 1300) dan gradien gelap dialih ke **bawah** (paras riba). Contoh `projects/extension.py`. Kepala di atas + produk di bawah (kuali dipegang paras pinggang) → tetap `bottom` (`projects/kuali.py`). **Syot tompok cahaya / pancaran lampu di bahagian atas frame** (lampu suluh, lampu kepala) → juga `bottom` supaya tajuk tak tutup cahaya (`projects/headlamp.py`). **Tiada muka, produk di tengah frame** (lighter dipegang dalam kereta, cermin depan di atas) → kekal `top` (contoh `projects/lighter2.py`) |
| Teks di dada | Muka di atas + produk lebar dipegang di pinggang → `POSITION = "chest"`: tajuk y 740, butang y 780, bayang gelap di belakang teks sahaja (muka & langit kekal terang), kad gambar **melintang** y 190 di atas tajuk (tinggi ≤ ~530 px). Cover: `--pos bottom --y 700` (contoh `projects/sticker_jimny.py`) |
| Tajuk ikut babak | `y=` dalam satu `HEADS` alih tajuk itu sahaja (contoh `y=740` = dada) bila ciri utama produk ada di tempat tajuk biasa; syot dekat ciri itu dibiar tanpa tajuk ~1–1.5 s (contoh `projects/payung3.py`) |
| Pudar suara hujung | `FADE_OUT` 0.05 s (dulu 0.4) supaya "beg kuning" tak terputus |
| Cover | Kepala di atas → teks cover di **tengah** (`--pos bottom --y 760`, atas dada) — walaupun produk dipegang paras dada (contoh kuali, sudip), **kecuali bila tajuk jatuh betul-betul atas produk (barang kecil dipegang paras dada, contoh lighter) → teks di bawah tangan `--y 1180`**. Tajuk cover cecah tepi → pendekkan ~2 perkataan ("Beg Sampah.") dan pindah ciri ke label kecil (contoh trashbag). **Pilih frame paling tajam**: `python3 -I scripts/sharpest.py <raw.mp4> <dari> <hingga>` → ambil masa skor tertinggi di mana produk + muka jelas (contoh headlamp → t 22.0, bukan 20.0 yang kabur). Syot lebar, kepala di atas + produk di riba → teks di **bawah produk** atas lantai (`--pos bottom --y 1330`, contoh puzzle → t 31.2). Tiada muka + produk di tengah → `--pos top` (contoh lighter2 → t 22.9). Produk panjang dipegang paras pinggang → teks di bawah produk `--y 1330` (contoh drain_double3 → t 39.7). **Video perbandingan** (produk vs barang biasa) → pilih frame produk yang dijual besar & jelas, barang pembanding kecil di tepi; teks jangan kena barang pembanding (lighter2: t 22.9, bukan 1.9). **Skor `sharpest.py` tinggi tak semestinya produk tajam** — semak bahagian utama produk tak kabur (paip_singki2: t 24.2, bukan 25.1 yang kepala paipnya kabur; teks `--y 1180` bawah paip paras dada) **Seluar dipegang paras pinggang, kepala di atas** → teks di bawah atas kaki seluar, `--y 1380` (contoh seluar_trek → t 7.1). Produk besar dipegang condong di pinggang, ruang kosong di bawah → teks **bawah produk** (`--pos bottom --y 1450`, contoh tandas2 → t 35.2) |
| Cover: produk di kiri & kanan | Dua produk dipegang di kiri dan kanan badan → pilih frame kedua-duanya nampak penuh, teks di **bawah produk** (contoh guard_lutut → t 30.7, `--pos bottom --y 1240`) |
| Semak bunyi | "…beg kuning ni" mesti sama kuat dengan ayat lain dalam preview (`energy.py`); "'kay" pendek (~0.1 s) yang melekat di depan ayat pun dibuang (contoh `projects/guard_lutut.py`) |
| Hujung video | `SRC_END` dipotong sebelum orang mula berjalan keluar frame (semak frame 0.2 s sekali di hujung) — CTA tetap ≥ 2 s (contoh seluar). Kalau CTA jadi terlalu singkat, mula CTA pada ayat penutup sebelumnya ("jadinya lagi memudahkan…") supaya ≥ 4 s (contoh trashbag). Kalau tiada ayat penutup dan footage dah habis (`line_unread` pada CTA), tamatkan tajuk terakhir lebih awal dan **gabung dua pil terakhir jadi satu** ("Tunduk · dongak", tajuk "Atas · bawah.") supaya CTA ≥ 2 s (contoh headlamp), atau mula CTA semasa ayat terakhir sebelum "beg kuning" bila footage habis terus selepasnya (contoh ubatnyamuk; potty: CTA mula pada "boleh bawa ke mana-mana", sebelum "berminat… beg kuning"). **Tamat terus selepas perkataan CTA terakhir** ("…beg kuning ni"), tiada babak selepas itu (owner): `SRC_END` ≈ 0.1–0.3 s selepas perkataan itu, `TAIL = 0.1` (contoh umpan). Supaya fade-out audio tak makan "beg kuning ni": `SRC_END` ≈ 0.14 s selepas perkataan terakhir + `TAIL = 0.14` bila footage cukup (contoh drain_double3). Ayat penutup pendek sebelum "berminat… beg kuning" ("design sangat menarik") → CTA mula pada perkataan terakhirnya ("menarik"), tajuk itu dipendekkan (≥ 1.3 s) supaya CTA ≥ 2 s (contoh lighter2). Ciri terakhir disebut sekejap ("kain tebal", 1.1 s) → kekalkan tajuknya sampai habis "berminat dengan <produk>", CTA mula pada frasa berikutnya asalkan ≥ 2.5 s (contoh seluar_trek). Tamat terus selepas "harga… berbaloi, berminat… beg kuning" → CTA mula pada ayat harga, tiada tajuk harga berasingan (contoh tandas2) |
| Demo tanpa suara | Demo panjang yang tak bercakap (cth. bilas bawah air paip ~27 s — bunyi air buat ia tak dipotong automatik): simpan **permulaan demo (~4 s) + hasil (~3 s)** sahaja, potong tengah dengan `REMOVE` (contoh `projects/kainlap.py`) |
| Ulangan sambil menunjuk | Perkataan sama disebut sambil tunjuk tempat berlainan ("ada valve" ×3) bukan gagap → kekalkan (contoh `projects/drain_double3.py`) |
| Awal video | Buang bual dengan jurukamera sebelum pitch ("dari mana?", "okay", "boleh") — video terus mula dengan ayat pertama tentang produk (contoh sudip) |
| Transkrip | `find-fillers.sh` transkrip salinan audio yang dikuatkan (`a16k_loud.wav`, highpass + loudnorm) supaya suara perlahan pun dapat ditangkap. Ejaan whisper: "lepetah" = "nya getah", "berzik" = "berzip", "seluat reak" = "seluar trek". Bahagian kurang jelas / ulangan → semak dengan model besar `large-v3-turbo` (lebih tepat, lebih perlahan; contoh tandas2) |
| Fakta produk | Jangan reka fakta. Boleh guna apa yang disebut, yang owner sahkan, **atau yang tertulis dalam screenshot listing owner** (contoh "20 coils" → label "Satu pek" + nombor besar 20, `projects/ubatnyamuk.py`) |
| Subtitle | **Tiada subtitle bawah** (arahan owner) |
| Warna | Putih, kuning `#FFD21F`, hijau `#22C55E`, gelap `#12141A` |

## Pelajaran `projects/pelekat_tikus2.py` (owner: simpan)
- **Kedudukan tajuk ikut babak** (`y=` pada tajuk): berdiri (muka atas, produk tengah) → bawah 1240, atau 1330 kalau kena produk. Duduk, produk/demo di bawah → paras dada `y=640`, CTA `y=960` (bawah dagu, atas produk).
- **Produk tikus**: guna gambar getah, bukan gambar tikus sebenar (`assets/products/pelekat_tikus/crop/getah.jpg`).
- **Potongan gambar listing**: semak tepi bawah, buang garis kelabu nipis dari screenshot sebelum tampal/pad putih.
- **"Okey" sebelum perkataan lain**: hujung "-key" boleh tertinggal; transkrip preview dua kali, tanpa prompt dan dengan `--prompt "Aaa, okey, emm."`.
- **Cover**: duduk, produk dipegang dekat dada → teks di bawah, `--pos bottom --y 1300`.

## Pelajaran `projects/stokin.py` (owner: simpan)
- **Produk putih/cerah di paras pinggang** + `POSITION = "bottom"`: turunkan teks — `HEAD_Y = 1390`, CTA `y=1420` — supaya tajuk putih tak tenggelam atas produk.
- **Plat beberapa kereta, kerap terlindung tangan/produk**: `scripts/blur-plate-multi.py` (arahan penuh di kepala projek); lihat semua helaian semakan.
- **Cover**: produk di kedua-dua tangan paras pinggang → teks bawah produk, `--pos bottom --y 1480`.

## Pelajaran `projects/clog_remover.py` (owner: simpan)
- **Hujung "beg kuning ni"** tak boleh terkena pudaran suara (`FADE_OUT`): semak perkataan terakhir sekuat perkataan lain. Perlu ruang → `SRC_END` = perkataan terakhir + 0.4, `TAIL = 0.5`; kamera jatuh selepas itu → tahan frame akhir (`blur-plate-track.py --hold`).
- **Plat kereta parkir, kamera banyak bergerak**: `scripts/blur-plate-track.py` (jejak belakang kereta, baju/kulit di depan plat tak kabur); lihat semua helaian semakan.
- **"okay" selepas "tukang"** mungkin hujung "tu-kang": transkrip dulu sebelum potong.
- **Cover**: spring/hos merentang dada–pinggang → teks bawah produk, `--pos bottom --y 1430`.

## Struktur biasa
Hook (masalah/situasi + pil) → masalah → **Penyelesaian** (nama produk + kad gambar) → kelebihan (satu tajuk setiap satu, pil untuk butiran) → saiz (nombor besar) → combo/jimat (nombor besar) → CTA.

## Automatik dalam `build.py`
- **Potong senyap** > 0.3 s; bahagian dalam `REMOVE` (aaa / emm / okay / ulangan / gagap) dibuang.
- **Punch-in** 1.07 pada setiap jump cut (selang-seli, kepala tak terpotong).
- **Suara utama sahaja** (highpass + RNNoise + lowpass), −14 LUFS.
- **`NO_VOICE = True`** (video tanpa suara pitch): tiada potong-senyap, audio video dibuang, SFX sahaja; lagu ditambah di TikTok (Commercial Music Library). Contoh `projects/kasut.py`.
- **Video gelap dicerahkan** (purata luma < 105 → `hyperframes media-treatment`).
- **Sound effect**: whoosh (tajuk baru), pop (pil), click (nombor bertukar), sparkle (kad gambar), ping (CTA).

## Aliran kerja
Gambar frame draf → preview video draf → render akhir selepas diluluskan.

## Fail
- `build.py` — enjin Style 3.
- `projects/` — config setiap video (`boxer.py` contoh, `_template.py` templat).
- `fonts/` — Plus Jakarta Sans (OFL). `sfx/` — sound effect.
- `scripts/crop-listing.py` — potong screenshot listing jadi gambar segi empat (beri semua screenshot sekali gus).
- `scripts/blur-plate-car.py` — kaburkan plat kereta kecil di latar sebelum bina (contoh `projects/payung3.py`).
- `scripts/blur-plate-multi.py` — sama, untuk beberapa plat yang kerap terlindung / separuh di tepi kiri (contoh `projects/stokin.py`).
- `scripts/boost-start.sh` — kuatkan perkataan pertama yang lembut bila RNNoise menenggelamkannya (jalan selepas `build.py`; contoh `projects/paip_singki2.py`).
- `scripts/download-drive.sh`, `scripts/find-fillers.sh`, `scripts/energy.py` — muat turun, cari "aaa/okay", jeda dan titik potong.
