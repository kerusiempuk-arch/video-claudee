# video-claudee

Video editing for TikTok — all styles render with HyperFrames (HTML → MP4). The owner writes in Malay — reply in Malay.

## Saved styles

| Trigger | What to do |
|---|---|
| "edit style 1" + Google Drive link | Follow `.claude/skills/edit-style-1/SKILL.md` (product explainer, HyperFrames via `styles/style-1/build.py`: big title with red dot, dark macOS-style option card, monospace "kelebihan 1 / 3" + blue progress bar, tilted white stickers, top (chest-level) captions, dark CTA card with yellow "Tekan beg kuning" button, punch-in cuts, SFX). Reference: `styles/style-1/` (approved example `projects/boxer.py`). |
| "edit style 2" + Google Drive link | Follow `.claude/skills/edit-style-2/SKILL.md` (talking-head / product review, HyperFrames via `styles/style-2/build.py`: chest karaoke captions, blue rail, bottom feature cards, yellow "beg kuning" CTA, punch-in cuts, SFX). Reference: `styles/style-2/` (approved example `projects/boxer.py`). |
| "edit style 3" + Google Drive link | Follow `.claude/skills/edit-style-3/SKILL.md` (top headlines, HyperFrames via `styles/style-3/build.py`: small spaced label + big bold title with period above the head, white pills, big animated numbers (3XL→5XL, 2×→3×), product-photo cards over blurred footage, yellow "Beli di beg kuning" pill + bouncing arrows, **no bottom subtitles**, punch-in cuts, SFX). Reference: `styles/style-3/` (example `projects/boxer.py`). |
| "edit style 4" + Google Drive link | Follow `.claude/skills/edit-style-4/SKILL.md` (lime explainer, HyperFrames via `styles/style-4/build.py`: lime-green #8FD43A accent, grey hook card top-left, mono label pills, one-line top headlines (✓ list → "Semua boleh."), full-screen navy panel with 01/02/03 list + tilted product photo + PiP, green-keyword captions, CTA bottom-left + yellow "Tekan beg kuning", punch-in cuts, SFX; cover `styles/style-4/tools/cover.py`). Reference: `styles/style-4/` (approved example `projects/seluar_kargo.py`). |

General style notes from the first reference video: `STYLE_GUIDE.md`.

## Owner's editing rules (all styles)
- **Check for duplicates first** (before downloading): run `tools/check_dup.sh "<drive link>"` — it fetches and searches the Drive ID in the project configs of **every style on `main` and on every remote branch** (other sessions), not just this checkout (a session branch can be behind `main`). **Same ID in any style = video already edited → tell the owner which project/style it was and cancel straight away** (no download, no edit, no new config — owner wants no duplicate videos in any style). If two project configs on `main` share the same Drive ID, delete the later one — **only exception: `boxer.py` in Style 1 and Style 2 (approved reference examples, keep both)**. Different ID but same product (e.g. `taichi_patch.py` exists) → tell the owner the product was edited before (name the project) before starting. Always put the Drive ID in the first line of each project config so this check works.
- Remove every filler ("aaa", "emm", "okay"), repeated phrases and stutters; shorten pauses > 0.3 s.
- **Keep only the main voice**: remove background noise / unwanted sounds (RNNoise denoise, −14 LUFS).
- **Brighten dark footage** (mean luma < 100, Style 4 < 110 → `hyperframes media-treatment` exposure/shadows).
- **Cover vehicle number plates** (Style 1: `styles/style-1/tools/blur_plate.py`; big plate of the car being filmed: `styles/style-1/tools/blur_plate_shape.py`; Style 2 / tiny background plates: `styles/style-2/scripts/blur-plate.py`; Style 3 / moving or blue cars: `styles/style-3/scripts/blur-plate-car.py` — before build).
- Add fitting sound effects.
- Send draft frames → draft preview video → final render after approval.
- **Send the final video as a light file** (owner could not save a 70 MB render on the phone; ~25 MB for ~27 s worked). After the `-q high` render, re-encode and send only this version, named after the product, with `display: attach`: `ffmpeg -i final.mp4 -c:v libx264 -preset medium -crf 20 -maxrate 7M -bufsize 14M -profile:v high -level 4.1 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart <nama_produk>.mp4` (still 1080×1920; check that it decodes and its duration matches).
- **Every time the final video is sent, send a cover photo with it** (frame showing the product + product name), **text in that style's own font and look** (`tools/cover/make_cover.py --style N`; Style 4: `styles/style-4/tools/cover.py`) — see each style's skill.
- Commit and push work as you go.

## Saved styles are protected (owner's rule)
- **Never change a saved style on `main`** (`styles/style-N/`, `.claude/skills/edit-style-N/`, its README/build/tools) unless the owner explicitly says so ("simpan dalam style 1", "update style 1 di main", …).
- Tweaks for one video go **only** in that video's project config (e.g. `styles/style-1/projects/<nama>.py`) on the session branch.
- **At the end of every edit** (after the final render is sent), ask in Malay whether any change made for this video should be saved into the style for future videos — list the candidate changes briefly. Only on a yes: apply them to the style files, commit, and push to `main`.
