"""Cover Style 4 (1080×1920) – frame produk + nama produk dalam rupa CTA Style 4.

Guna: python3 -I styles/style-4/tools/cover.py <raw.mp4> <projects/nama.py> <out_dir>
COVERS = [dict(at=<masa ASAL>, kicker="…", name=[[("Seluar", False)], [("Kargo", True)]], points=[…], label="…"), …]
Rupa: footage + gradien gelap bawah, pil mono "● LABEL", kicker italik hijau, nama besar 2 baris (putih + hijau),
2–3 titik ringkas (titik hijau). Blok di kiri bawah dalam zon 3:4 (y 240–1680).
"""
import html, os, runpy, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "fonts")
RAW, PROJ, OUT = sys.argv[1:4]
C = runpy.run_path(PROJ)
os.makedirs(OUT, exist_ok=True)
e = html.escape


def rich(parts):
    if isinstance(parts, str):
        return e(parts)
    return "".join(f"<em>{e(t)}</em>" if g else e(t) for t, g in parts)


def page(img, cv):
    name = "".join(f"<div>{rich(p)}</div>" for p in cv["name"])
    pts = "".join(f'<div class="pt"><i></i><span>{rich(p)}</span></div>' for p in cv["points"])
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:J;font-weight:200 800;src:url(file://{FONTS}/PlusJakartaSans-VF.ttf)}}
@font-face{{font-family:M;font-weight:500;src:url(file://{FONTS}/JetBrainsMono-Medium.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;background:#000;position:relative}}
img.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:brightness(1.04) saturate(1.05)}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,0) 50%,rgba(0,0,0,.55) 68%,rgba(0,0,0,.82) 100%)}}
em{{font-style:normal;color:#8FD43A}}
.blk{{position:absolute;left:66px;top:{cv.get('y', 1090)}px;width:950px}}
.lab{{display:inline-flex;align-items:center;gap:14px;height:52px;padding:0 22px 0 18px;border-radius:26px;background:rgba(20,24,30,.85);
 font:500 28px M;letter-spacing:4px;color:#fff}}
.lab i{{width:12px;height:12px;border-radius:6px;background:#8FD43A}}
.k{{margin-top:22px;font:italic 800 50px J;color:#8FD43A;letter-spacing:1px}}
.n{{font:800 160px/0.95 J;letter-spacing:-5px;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.5)}}
.pts{{margin-top:26px;display:flex;flex-direction:column;gap:12px}}
.pt{{display:flex;align-items:center;gap:18px;font:700 46px J;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.6)}}
.pt i{{width:16px;height:16px;border-radius:8px;background:#8FD43A;flex:none}}
</style></head><body><img class="bg" src="file://{img}"><div class="sh"></div>
<div class="blk"><div class="lab"><i></i>{e(cv.get('label', '').upper())}</div><div class="k">{e(cv['kicker'])}</div>
<div class="n">{name}</div><div class="pts">{pts}</div></div></body></html>"""


JS = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
      "const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.argv[1]);"
      "await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);"
      "await p.screenshot({path:process.argv[2]});await b.close()})()")


def main():
    for i, cv in enumerate(C["COVERS"]):
        img = os.path.abspath(os.path.join(OUT, f"frame{i + 1}.png"))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(cv["at"]), "-i", RAW, "-frames:v", "1",
                        "-vf", "scale=1080:1920", img], check=True)
        htm = os.path.abspath(os.path.join(OUT, f"cover{i + 1}.html"))
        open(htm, "w").write(page(img, cv))
        out = os.path.abspath(os.path.join(OUT, "cover.png" if i == 0 else f"cover{i + 1}.png"))
        subprocess.run(["node", "-e", JS, htm, out], check=True)
        print("->", out)


main()
