"""Cover khas video Puzzle Matematik (permintaan owner, video ini sahaja – Style 1 tak diubah):
nama produk guna fon tajuk atas (InterDisplay Bold), di TENGAH gambar, lebih kecil; tiada sticker putih.
Guna: python3 -I styles/style-1/projects/puzzle_matematik_cover.py <raw.mp4> <out_dir>
"""
import os, re, shutil, subprocess, sys, tempfile, html

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "fonts")
RAW, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
NAME = ["Puzzle", "Matematik"]
COVERS = [dict(at=5.6, pill="kelebihan 1-3 · puzzle matematik"),
          dict(at=31.5, pill="kelebihan 1-3 · puzzle matematik")]
CSS = """
@font-face{font-family:D;font-weight:700;src:url(InterDisplay-Bold.otf)}
@font-face{font-family:M;font-weight:500;src:url(JetBrainsMono-Medium.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#000}
#bg{position:absolute;inset:0;background:url(bg.jpg) center/cover}
#shade{position:absolute;left:0;top:640px;width:1080px;height:640px;background:radial-gradient(ellipse at center,rgba(0,0,0,.45) 0%,rgba(0,0,0,0) 70%)}
.big{position:absolute;top:0;height:1920px;width:1080px;display:flex;flex-direction:column;justify-content:center;align-items:center}
.big span{position:relative;font:700 150px/1.02 D;letter-spacing:-3px;color:#fff;white-space:nowrap;text-shadow:0 4px 18px rgba(0,0,0,.55),0 2px 4px rgba(0,0,0,.5)}
.big b{position:absolute;right:-36px;bottom:.13em;width:28px;height:28px;background:#e5484d}
.pill{position:absolute;left:60px;top:1600px;height:62px;padding:0 18px;border-radius:9px;background:rgba(24,24,28,.92);font:500 36px/62px M;color:#fff;white-space:pre}
.pill em{font-style:normal;color:#6e7bff}
"""
for n, cv in enumerate(COVERS, 1):
    tmp = tempfile.mkdtemp()
    for f in os.listdir(FONTS):
        shutil.copyfile(os.path.join(FONTS, f), os.path.join(tmp, f))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(cv["at"]), "-i", RAW, "-frames:v", "1",
                    "-vf", "scale=1080:1920,eq=brightness=0.06:gamma=1.25:saturation=1.1", "-q:v", "2",
                    os.path.join(tmp, "bg.jpg")], check=True)
    lines = "".join(f'<span>{html.escape(w)}{"<b></b>" if i == len(NAME) - 1 else ""}</span>' for i, w in enumerate(NAME))
    pill = re.sub(r"(\d+)", r"<em>\1</em>", html.escape(cv["pill"]))
    page = os.path.join(tmp, "c.html")
    open(page, "w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
                          f'<div id="bg"></div><div id="shade"></div><div class="big">{lines}</div><div class="pill">{pill}</div></body></html>')
    out = os.path.join(os.path.abspath(OUT), "cover.png" if n == 1 else f"cover{n}.png")
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
          "const p=await b.newPage({viewport:{width:1080,height:1920}});"
          f"await p.goto('file://{page}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);"
          f"await p.screenshot({{path:'{out}'}});await b.close()}})()")
    subprocess.run(["node", "-e", js], check=True, cwd=tmp)
    shutil.rmtree(tmp, ignore_errors=True)
    print("->", out)
