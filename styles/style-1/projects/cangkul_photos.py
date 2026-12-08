# Per-video (sekop/cangkul): suntik kad gambar produk (PHOTOS dalam cangkul.py) ke projek HyperFrames yang dibina build.py.
# Guna: python3 -I styles/style-1/build.py <raw> styles/style-1/projects/cangkul.py <hf> && python3 -I styles/style-1/projects/cangkul_photos.py <hf>
import os, re, runpy, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
hf = sys.argv[1]
C = runpy.run_path(os.path.join(HERE, "cangkul.py"))
os.makedirs(os.path.join(hf, "assets/photos"), exist_ok=True)
body, js = [], ""
for i, (a0, a1, f, x, y, w, ang) in enumerate(C["PHOTOS"]):
    shutil.copy(os.path.join(HERE, "cangkul_assets", f), os.path.join(hf, "assets/photos", f))
    body.append(f'    <div id="ph{i}" class="clip" data-start="{a0:.3f}" data-duration="{a1 - a0:.3f}">'
                f'<div class="ph" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({ang}deg)">'
                f'<div class="ph-in" id="ph{i}-in"><img src="assets/photos/{f}" /></div></div></div>')
    js += (f'    tl.fromTo("#ph{i}-in", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.18, ease: "back.out(1.6)" }}, {a0:.3f});\n'
           f'    tl.to("#ph{i}-in", {{ opacity: 0, scale: 0.92, duration: 0.15, ease: "power2.in" }}, {a1 - 0.15:.3f});\n')
html = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; }}
    .ph {{ position: absolute; transform-origin: 50% 50%; }}
    .ph-in {{ background: #fff; padding: 12px; border-radius: 16px; box-shadow: 0 10px 30px rgba(0,0,0,.45); }}
    .ph-in img {{ display: block; width: 100%; border-radius: 8px; }}
  </style>
  <div id="root" data-composition-id="photos" data-width="1080" data-height="1920">
{chr(10).join(body)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}    window.__timelines["photos"] = tl;
  </script>
</template>
"""
open(os.path.join(hf, "compositions/photos.html"), "w").write(html)
idx = os.path.join(hf, "index.html")
s = open(idx).read()
s = re.sub(r'\n      <div id="photos".*?</div>', "", s)
m = re.search(r'      <div id="captions" data-composition-id="captions"[^>]*data-duration="([\d.]+)"', s)
host = (f'      <div id="photos" data-composition-id="photos" data-composition-src="compositions/photos.html" data-start="0" '
        f'data-duration="{m.group(1)}" data-track-index="12" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:13"></div>\n')
s = s.replace(m.group(0), host + m.group(0))
open(idx, "w").write(s)
print(f"-> {len(C['PHOTOS'])} gambar disuntik ke {hf}")
