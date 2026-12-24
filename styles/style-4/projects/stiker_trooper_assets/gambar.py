"""Khas video stiker_trooper – jalankan SELEPAS cover.py:
  python3 -I styles/style-4/projects/stiker_trooper_assets/gambar.py <cover_dir>
Cover ditambah kad kereta.jpg / listing.jpg di ruang langit."""
import os, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__))
cov = os.path.abspath(sys.argv[1])
JS = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
      "const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.argv[1]);"
      "await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);"
      "await p.screenshot({path:process.argv[2]});await b.close()})()")
for n, img, out in ((1, "kereta.jpg", "cover.png"), (2, "listing.jpg", "cover2.png")):
    f = f"{cov}/cover{n}.html"
    s = open(f).read()
    card = (f'<img id="kad" src="file://{A}/{img}" style="position:absolute;left:56px;top:262px;width:560px;'
            'border-radius:24px;border:5px solid #fff;transform:rotate(-4deg);box-shadow:0 14px 40px rgba(0,0,0,.45)">')
    if 'id="kad"' not in s:
        s = s.replace('<div class="blk">', card + '<div class="blk">', 1)
        open(f, "w").write(s)
    subprocess.run(["node", "-e", JS, f, f"{cov}/{out}"], check=True)
