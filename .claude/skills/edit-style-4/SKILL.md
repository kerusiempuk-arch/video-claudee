---
name: edit-style-4
description: Edit a vertical product video in the owner's "Style 4" (lime explainer — lime-green #8FD43A accent, Plus Jakarta Sans, translucent grey hook card top-left, mono label pills with green dot, one-line top headlines that swap as things are said (✓ list → "Semua boleh."), full-screen navy spec panel with numbered 01/02/03 list + tilted product photo + PiP footage, word-by-word captions with green keywords, CTA bottom-left with italic green kicker + 2-line name + yellow "Tekan beg kuning" button, punch-in cuts, SFX) rendered with HyperFrames via styles/style-4/build.py. Use when the user says "edit style 4", "style 4", "gaya style 4" and gives a Google Drive link.
---

# Edit Style 4 (HyperFrames)

Owner writes in Malay — reply in Malay. Design + lessons: `styles/style-4/README.md`. Approved example: `styles/style-4/projects/seluar_kargo.py`.
Cutting, voice cleaning (RNNoise, −14 LUFS) and brightness are the same as Style 1 — reuse Style 1's tools (setup, fetch, transcribe).

## Standing rules
- Cut fillers ("aa", "okay", "emm"), stutters, repeated sentences (keep the opening/complete take); pauses > 0.3 s auto. Stuttered repeated word ("pokok, pokok") → check the RMS energy first and keep the **first complete** word, cut the second (cutting the first can clip the end of the sentence: "Gantung pada pok…").
- Keep only the main voice; brighten dark footage (auto); cover number plates (`styles/style-1/tools/blur_plate.py`) before build.
- Don't invent product facts; brand names only if visible AND confirmed by the owner. A brand only *spoken* (not confirmed) → generic name chosen by the owner in hook/CTA/cover; captions keep the spoken word but not green.
- Draft frames → preview → "okay render" → final (`-q high`) + cover photos.
- Style 4 is protected on `main`; per-video tweaks only in `styles/style-4/projects/<name>.py`. After the final, ask whether to save changes into the style.

## Steps (`W=work/<name>`, `HF="node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs"`)
0. **Check for duplicates before anything else (owner's rule, all styles):** run `tools/check_dup.sh "<drive link>"` (searches the Drive ID in every style's project configs on `main` **and every remote branch** — never trust a plain local `grep`, the session branch can be behind `main`). **Same ID in any style = this video was already edited (no duplicates in any style, owner's rule) → tell the owner (in Malay) which project/style it was and cancel the edit straight away** — no download, no edit. Different ID but same product (`ls styles/*/projects/`, `grep -rliE "<product words>" styles/*/projects/`) → tell the owner which project edited that product before, then continue. Always put the Drive ID in the first line of the new project config so this check works.
```bash
styles/style-1/tools/setup.sh
styles/style-1/tools/fetch_drive.sh "<drive link>" $W/raw.mp4
ffmpeg -v error -i $W/raw.mp4 -vf "fps=1,scale=240:-1,tile=8x4" $W/sheet.jpg
.venv-style1/bin/python styles/style-1/tools/transcribe.py $W/raw.mp4
cp styles/style-4/projects/_template.py styles/style-4/projects/<name>.py      # fill REMOVE
python3 -I styles/style-4/build.py $W/raw.mp4 <project> $W/hf --plan           # → END
python3 -I styles/style-4/build.py $W/raw.mp4 <project> $W/hf --cut-audio $W/cut.wav
.venv-style1/bin/python styles/style-1/tools/transcribe.py $W/cut.wav --keep $W/cut.wav.keep.json   # cut times; repeat until clean
```
Then fill (all overlay times = CUT times):
- `HOOK` 0–~3.5 s: kicker + one-word title with period + `sub` parts appearing when said. Head on the left of the frame → put the card top-right (`x≈330`); check long titles don't run off screen. Head centred with room above → card top-centre `HOOK x≈300, y≈30` (x 560 pushes "Magnetic." off screen).
- `LABELS` per section (2 words), `HEADLINES` one line ≤ ~16 letters above the head (`HEAD_Y` 105 default; check stills — punch-in raises the head). Head at the very top of frame (no room above) → `HEAD_Y≈640` (chest), `HOOK y≈420`, `CAPTION_Y≈1640` below the held product; head at the top AND product held at chest (covers the chest) → headlines below the product `HEAD_Y≈1450`, `CAPTION_Y≈1640`, hook card bottom-left `HOOK x=40, y≈1250`; sitting close to camera with punch-ins (chin ~780), or standing with the head at the top in both wide and close-up shots → `HEAD_Y≈800`, `HOOK x=40, y≈620–640`. Sitting on the product with the head near the top → `HEAD_Y≈640`, `HOOK x=40, y≈880` (y 1150 hits the 1380 captions). Room above the head (also with a label pill on every section, e.g. head ~370 px down) → `HEAD_Y≈165` (at 80 the headline touches the pill). "Sesuai untuk" list (places/users) → one ✓ headline each ("Balik **kampung** ✓", "Pergi **travel** ✓", "Satu **family** ✓") with the label pill "sesuai untuk" held through the whole list. Problem said then solved ("kalau dah pudar, boleh polish") → question headline ("Dah **pudar?**") then the answer ("Boleh **polish.**"). ✓ lists end on the last item if "Semua boleh." isn't said. Comparing with an old/other/"biasa" product → headline naming it ("Tali **biasa**", label "tali biasa"), its weaknesses as a ✗ list ("Angin ✗", "Hanger rapat ✗", "Susah kering ✗"), then the panel answers them with the product's feature ("Ada **penyangkut.**"). Video opens "yang lama vs yang baru" → hook sub "Yang **lama** vs yang **baru**.", label "frame lama" + ✗ list ("Jatuh **rosak** ✗", "**Pecah** ✗"), panel label "frame baru" answering them. Standing, head at the top, product held to the right with punch-ins (chin ~780) → `HEAD_Y≈870`, `HOOK x=40, y≈880`. "Hujan ke, ribut ke, terjatuh ke… isi selamat" → one ✓ headline per situation closed by the spoken result ("Isi **selamat.**"). Head close to the top but a little room above → `HEAD_Y≈80` and end the label pill before the ✗/✓ list so long headlines don't touch it. Long headline under a label pill (overlap error "Pokok sayur ✓" vs "GANTUNG PADA") → a one-word label ("pokok") or show the label only during the short headlines. Problem said without a compared product ("Serangga ke, apa-apa yang mengganggu pokok…") → ✗ headlines ("**Serangga** ✗", "Ganggu **pokok** ✗"), then the panel answers it on the spoken line ("Ini **senang.**": Tanpa bahan kimia / Tanpa racun / Gam dua belah). Sitting cross-legged, head near the top with punch-ins, short headlines only (no ✓ list) → `HEAD_Y≈80` and **no label pills** at all during the headlines (they touch the headline/head).
- `PANELS`: one panel for the key features/specs (~4 s), 3 items timed to speech; captions drop to 1730 automatically. Short video with no activity list → one headline for the main benefit, then straight into the panel with the 3 benefits. Few features → open the panel on a praise line ("Sangat **menarik.**") and take the 3 items from different sentences (e.g. warna gold / pelbagai saiz / pelbagai warna). Quality talk at the end ("sangat berkualiti, susah nak rosak") → panel "Sangat **berkualiti.**" with 3 items from different sentences (Warna cerah / Zip berkualiti / Susah rosak). Features said before the uses → panel first (opening on the praise line, "Sangat **selesa.**": Pemegang selesa / Kaler menarik / Stainless steel), then the ✓ uses list ("Masak **nasi** ✓", "**Goreng** ✓", "Kacau **kuah** ✓" … "Semua **boleh.**").
- Facts from listing photos the owner sends (e.g. "Tahan 150 kg") may go in the CTA desc + cover points even if not spoken; headlines/captions stay with what is said.
- Product name = what's printed on the pack (confirm with owner), even if spoken differently; use it everywhere (captions, panel, CTA, cover). Product word in dialect pronunciation ("sodik") → standard spelling ("Sudip") in captions too. Brand printed on the product but never spoken (e.g. "SUPER TRIBE") → ask; default to the generic name the owner picks ("Kerusi Lipat") everywhere.
- CTA said several times (false starts, side remarks) → keep the LAST complete take that runs straight into "dapatkan di beg kuning"; remove the earlier takes.
- Abandoned sentence before the CTA ("Semenjak pakai ini, nak tahu…" then "Apa pun yang nak tahu dia punya potensi macam mana, cuba dapatkan…") → remove the hanging take and keep the complete one that runs into the CTA.
- `CTA` at "Berminat…"; `button_at` early enough that the button is on screen ≥ 2 s. Product photo sits chest-right (`photo_y` 680); move it with `photo_y`/`photo_right`/`photo_w`/`photo_h` if it covers the face. Short video where the button would get < 2 s → `TAIL = 1.5` and start the CTA (`at` + `button_at`) right as the last sentence before "Berminat…" ends.
- `PHOTO` = sharp frame of the whole product (crop in 1080×1920) – used in panel + CTA. Crop wide (~4:3, e.g. 660×500) so the whole product fits the 500×380 card (object-fit: cover trims a tight/portrait crop). Portrait product (A4 file) → crop the top part (flap + button + some contents) at ~4:3. Upright pair (shoes held vertically) → near-square crop (~900×1000) so both items stay visible.
- Outdoor wind noise → auto silence detection keeps the pauses: remove them by hand in `REMOVE` (check RMS / re-transcribe short pieces), and check words split by a long pause ("pakai … USB") with a short-clip transcript before cutting.
- "# BUNYI PENDEK?" suggestions can be the start of a word — check the word times in the ORIGINAL transcript before adding them to `REMOVE`, and re-listen to the last sentence of the preview. Real clatter between sentences (utensils knocking, e.g. after "tak berkarat") → when the original transcript has no word there, remove it by hand in `REMOVE`.
- Word right before a cut sounds clipped ("ban…" for "bantal") → the transcript can end a word early: check RMS (0.05 s steps) and start the `REMOVE` after the real end of the word, then re-transcribe the cut clip.
- Standing, head at the top, big bag held at the chest → `HEAD_Y≈800`, `HOOK x=40, y≈620`.
- Squatting with the head at the very top of the frame (wide + punch-in) → `HEAD_Y≈800`; the hook card can stay top-right if it doesn't cover the face.
- Words still unclear after re-transcribing a short clip → keep the voice, leave them out of `CAPTIONS` (never guess).
- `COVERS` A (looking at camera, the WHOLE product visible – check the cover image before sending) + B (other angle / uses). Product that lights up (lamp, LED, tester) → pick a B frame where the light is clearly on (check a few nearby frames). Product held on the lap (text block covers it) → raise the cover text to the chest with `y≈600` in that cover's dict (default 1090), below the chin.
- Sitting cross-legged, head at the very top of the frame, product held on the lap → `HEAD_Y≈640` (chest), `HOOK x=40, y≈420`, `CAPTION_Y≈1640` (below the product).
- No face in frame (torso + product only) → headlines stay at the top with `HEAD_Y≈165` (clear of the label pill), `PUNCH_Y 0.5`.
- A "haa" right before a word can be the start of that word ("ta-" of "tapak") → check with a short-clip transcript + RMS before adding it to `REMOVE`.
- Many short features → one headline each ("Tapak **span.**", "Kotor? **Berbau?**", "Boleh **cuci** ✓"); the panel takes one main feature with 3 items from the same sentence ("Memang **anti-slip.**": Anti-slip / Lantai basah / Lebih selamat).
- A sentence repeated straight away, both complete ("Berbanding asyik pakai slipper saja" ×2) → keep the SECOND, smoother take.
- Restart mid-sentence ("Harga, memang ber-…" → "Harga memang sangat murah") → remove the hanging take; odd transcript there → check a short-clip transcript of the ORIGINAL first.
- Comparison said in one sentence only (slipper / ordinary product) → one ✗ headline ("Asyik **slipper** ✗", label "berbanding") then straight to the panel.
- Panel with no specs → title from a praise line ("Nampak **kemas.**"), 3 items from the praise said (Nampak kemas / Lagi smart / Harga murah).
- Green shirt (same colour as the lime accent), head at the top, product held at the waist → headlines on the chest `HEAD_Y≈720` in **white only** (every part `False` in `HEADLINES`; lime words vanish on the shirt), `HOOK x=40, y≈640`, `CAPTION_Y≈1640`.
- Long list closed by "Semua boleh." (kereta / lori / kenderaan berat / basikal / motor) where ✓ headlines would cover the product → put it all in ONE panel "Semua **boleh.**" (up to 5 items fit), not one ✓ headline each.
- Close-up where the headline would cover the product (e.g. the meter face) → no headline there; label pill + caption only.
- A sentence repeated with a different ending ("Dia ada dua jenis. Dia lepe, dekatlah." / "…dia leper dan dia bunga.") → keep the complete take.
```bash
python3 -I styles/style-4/build.py $W/raw.mp4 <project> $W/hf
cd $W/hf && $HF check            # 0 errors; small-text (mono label) + contrast warnings on footage are accepted
$HF snapshot --at …              # hook, each headline, panel, CTA → send contact sheet
$HF render -q draft -o ../preview.mp4      # after "okay render": -q high -o ../final.mp4
python3 -I styles/style-4/tools/cover.py $W/raw.mp4 <project> $W/cover   # cover.png + cover2.png
```
Send final.mp4 + cover.png + cover2.png, commit the project config, push.
